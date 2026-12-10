"""Weekend account check: rule pass over all Salesforce accounts. Proposals only, never writes.
Usage: python3 check.py --accounts f1.json f2.json ... --opps opps.json --history hist.json --out outdir
Each input is a saved soqlQuery result ({"records":[...]}). Queries are in RUNBOOK.md.
"""
import json, re, csv, argparse, collections, os, hashlib, datetime
from urllib.parse import urlparse

LEAVERS = {'Gunther Martin', 'Richie Estrella', 'Patrick Searles'}
RG_TYPES = {'Prospect', 'Customer', 'Former Customer'}
TIER_RANK = {'Whale': 4, 'Orca': 3, 'Swordfish': 2, 'Plankton': 1, 'Unclassified': 0, None: 0}
PLACEHOLDERS = {1e8, 5e8, 1e9, 2e9, 5e9, 1e10, 2e10, 5e10, 1e11}
STD_COUNTRIES_BAD = {'US': 'United States', 'USA': 'United States', 'U.S.': 'United States', 'UK': 'United Kingdom',
                     'U.K.': 'United Kingdom', 'UAE': 'United Arab Emirates', 'Deutschland': 'Germany', 'Holland': 'Netherlands'}
TLD_COUNTRY = {'de': 'Germany', 'fr': 'France', 'nl': 'Netherlands', 'jp': 'Japan', 'ca': 'Canada', 'uk': 'United Kingdom',
               'it': 'Italy', 'es': 'Spain', 'se': 'Sweden', 'dk': 'Denmark', 'no': 'Norway', 'fi': 'Finland', 'ch': 'Switzerland',
               'at': 'Austria', 'be': 'Belgium', 'au': 'Australia', 'in': 'India', 'br': 'Brazil', 'mx': 'Mexico', 'kr': 'South Korea',
               'cn': 'China', 'pl': 'Poland', 'pt': 'Portugal', 'ie': 'Ireland', 'nz': 'New Zealand', 'za': 'South Africa', 'tr': 'Turkey'}
LEGAL = r'\b(the|inc|incorporated|corp|corporation|co|company|companies|ltd|limited|llc|lp|llp|plc|sa|s\.a|ag|gmbh|kg|nv|bv|se|spa|s\.p\.a|ab|asa|as|oyj|holding|holdings|group|international|intl|global|usa|us|na)\b'
OUT_OF_ICP_NAME = [(r'\b(university|college|school|institute of technology)\b', 'education'),
                   (r'\b(llp|law firm|attorneys)\b', 'law firm'),
                   (r'^(city|county|state|department|ministry) of\b', 'government'),
                   (r'\b(hospital|health system|medical center)\b', 'healthcare provider')]
UNIT_HINT = r'\b(usa|u\.s\.a|us|north america|na|canada|uk|europe|emea|apac|asia|germany|france|japan|india|mexico|brazil|division|unit|segment|business services)\b'
JUNK = r'(\.(com|net|org|io|co)\b|\bsample\b|\btest\b|^[a-z0-9.-]+$)'
VALID_SUB = {
 'Consumer Products': {'Consumer Electronics','Home & Personal Care & Beauty','Food & Beverages','Consumer Health','Home & Furnishings'},
 'Retail & Distribution': {'Food Distribution','Hardlines & Home Improvement','Restaurants/QSR','Grocery & Food Retail','Fashion, Apparel & Footwear','E-commerce & Marketplace','Distributors'},
 'Process Manufacturing': {'Packaging & Paper','Chemicals & Materials','Cement & Building Materials','Metals & Mining','Food & Ingredients'},
 'Telecommunications': {'Wireline/Cable & Broadband','ISP / Internet Services','Wireless/Mobile Network'},
 'Pharma & Life Sciences': {'Vaccines','Pharmaceutical & Biotech','Medical Devices & Supply'},
 'Logistics & 3PL': {'Asset-Based Carriers','Parcel & Post','Freight Forwarding & 3PL'},
 'Discrete Manufacturing': {'Professional & Industrial Tools','Contract & Outsourced Manufacturing','Industrial & Heavy Equipment','Aerospace & Defense','Auto & Auto Suppliers'},
 'High-tech & Electronics': {'Data Center & AI Infrastructure','Technology & IT','Electronics Manufacturing','Semiconductors'},
 'Energy & Utilities': {'Conventional Power & Utilities','Oil & Gas','Renewables'},
 'Out of ICP': {'Out of ICP'}}

def load(paths):
    recs = []
    for p in paths:
        recs += json.load(open(p))['records']
    return recs

def norm_name(n):
    n = (n or '').lower().replace('&', ' and ')
    n = re.sub(r'\(.*?\)', ' ', n)
    n = re.sub(r"[^\w\s]", ' ', n)
    n = re.sub(LEGAL, ' ', n)
    return re.sub(r'\s+', ' ', n).strip()

def domain(w):
    if not w: return None
    w = w.strip().lower()
    if '://' not in w: w = 'http://' + w
    h = (urlparse(w).hostname or '').removeprefix('www.')
    return h or None

def root(h):
    if not h: return None
    p = h.split('.')
    if len(p) >= 3 and p[-2] in ('co', 'com', 'or', 'ne', 'ac', 'gov') and len(p[-1]) == 2: return p[-3]
    return p[-2] if len(p) >= 2 else p[0]

def squash(n):
    return re.sub(r'[^a-z0-9]', '', (n or '').lower().replace('&', 't'))

def subseq(a, b):
    it = iter(b)
    return all(ch in it for ch in a)

def money(v):
    if v is None: return 'blank'
    return '$%.2fB' % (v / 1e9) if v >= 1e9 else '$%.0fM' % (v / 1e6)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--accounts', nargs='+', required=True)
    ap.add_argument('--opps', required=True)
    ap.add_argument('--history', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--week', type=int, default=datetime.date.today().isocalendar()[1])
    a = ap.parse_args()
    accs = load(a.accounts); opps = load([a.opps]); hist = load([a.history])
    by = {r['Id']: r for r in accs}
    assert len(by) == len(accs), 'duplicate ids across pages'
    won = collections.defaultdict(set); open_opp = collections.defaultdict(list)
    for o in opps:
        rt = (o.get('RecordType') or {}).get('Name') or 'Unknown'
        if o.get('IsWon'): won[o['AccountId']].add(rt)
        if not o.get('IsClosed'): open_opp[o['AccountId']].append(((o.get('Owner') or {}).get('Name'), o.get('Name'), o.get('StageName')))
    flags = []
    def flag(r, rule, detail, research=False, proposal=''):
        if (r.get('Owner') or {}).get('Name') in LEAVERS and 'owner' not in rule.lower(): pass
        flags.append({'rule': rule, 'id': r['Id'], 'name': r['Name'], 'type': r.get('Type'), 'tier': r.get('Account_Tier__c'),
                      'owner': (r.get('Owner') or {}).get('Name'), 'open_opp': 'Y' if open_opp.get(r['Id']) else '',
                      'revenue': money(r.get('AnnualRevenue')), 'detail': detail, 'proposal': proposal,
                      'research': 'Y' if research else ''})
    # indexes
    plain = collections.defaultdict(list)
    def plain_key(n): return norm_name(re.sub(UNIT_HINT, ' ', (n or '').lower()))
    for r in accs: plain[norm_name(r['Name'])].append(r)
    names = collections.defaultdict(list); doms = collections.defaultdict(list); revs = collections.defaultdict(list)
    children = collections.defaultdict(list)
    for r in accs:
        k = norm_name(r['Name'])
        if k: names[k].append(r)
        d = domain(r.get('Website'))
        if d: doms[d].append(r)
        if r.get('AnnualRevenue') and r['AnnualRevenue'] >= 1e8: revs[r['AnnualRevenue']].append(r)
        if r.get('ParentId'): children[r['ParentId']].append(r)
    def family(r):
        f = {r['Id']}; p = r.get('ParentId'); seen = 0
        while p and seen < 6: f.add(p); p = (by.get(p) or {}).get('ParentId'); seen += 1
        return f
    for r in accs:
        t = r.get('Type'); rg = t in RG_TYPES; rev = r.get('AnnualRevenue'); par = by.get(r.get('ParentId')) if r.get('ParentId') else None
        prev = (r.get('Parent') or {}).get('AnnualRevenue') if r.get('Parent') else None
        # A. revenue
        if rg and rev in PLACEHOLDERS and r.get('Revenue_Data_Source__c') != 'Reported':
            flag(r, 'A1 Placeholder revenue', 'Revenue is exactly %s with no Reported source' % money(rev), True)
        if rg and rev and prev and rev >= prev and r.get('ParentId'):
            flag(r, 'A2 Revenue >= parent', '%s vs parent %s %s' % (money(rev), r['Parent'].get('Name') if r.get('Parent') else '', money(prev)), True)
        if rg and not rev:
            flag(r, 'A4 Revenue blank', 'No revenue on a %s' % t, True)
        if rg and rev and not r.get('Revenue_Data_Source__c') and TIER_RANK.get(r.get('Account_Tier__c')) >= 3:
            flag(r, 'A5 No revenue source (Whale/Orca)', 'Revenue %s has no Reported/Estimate source' % money(rev), True)
        # rotating revenue verification: 1/8 of Whales+Orcas each week
        if rg and TIER_RANK.get(r.get('Account_Tier__c')) >= 3 and int(hashlib.md5(r['Id'].encode()).hexdigest(), 16) % 8 == a.week % 8:
            flag(r, 'A6 Revenue re-verification (rotation)', 'Whale/Orca due for its 8-weekly revenue check', True)
        # B. identity and structure
        d = domain(r.get('Website')); rt_ = root(d)
        nn = norm_name(r['Name'])
        if rg and d:
            toks = [w for w in nn.split() if len(w) >= 3]
            pn = norm_name((r.get('Parent') or {}).get('Name'))
            ptoks = [w for w in pn.split() if len(w) >= 3]
            sub = d.split('.')[0] if d.count('.') >= 2 else ''
            labels = d.split('.')
            if re.search(r'(career|jobs|investor)', d) or (len(labels) >= 3 and labels[0] not in ('www', 'corporate', 'global', 'about', 'us', 'en', 'home', 'group', 'company') and not (len(labels) == 3 and labels[1] in ('co', 'com', 'or', 'ne'))):
                flag(r, 'B1 Website looks like a subsite', d, True)
            elif rt_ and not subseq(re.sub(r'(inc|corp|group|global|worldwide|online|usa|hq|holdings|company|intl)$', '', rt_) or rt_, squash(r['Name'])) and not subseq(rt_, squash((r.get('Parent') or {}).get('Name'))) \
                    and not any(w[:4] in d.replace('-', '') for w in toks + ptoks):
                flag(r, 'B1 Website does not match name', '%s on "%s"' % (d, r['Name']), True)
        if rg and re.search(JUNK, r['Name'].strip().lower()) and ' ' not in r['Name'].strip():
            if '.' in r['Name'] or re.search(r'sample|test', r['Name'].lower()):
                flag(r, 'B3 Junk name', r['Name'], False, 'Merge into the real company or delete')
        if par and par.get('ParentId') == r['Id']:
            flag(r, 'B8 Parent loop', 'Parent %s points back to this account' % par['Name'], False, 'Remove one of the two links')
        if par and par.get('Type') not in RG_TYPES | {None} and par.get('Type') in ('Partner', 'Competitor', 'Investor') and rg:
            flag(r, 'B9 Parent is a %s' % par.get('Type'), 'Parent %s' % par['Name'], False)
        if par and rg and par.get('Owner', {}).get('Name') != (r.get('Owner') or {}).get('Name') and (par.get('Owner') or {}).get('Name') not in ('Floris Bakker',) :
            flag(r, 'B7 Parent owned by another rep', 'Parent %s owned by %s' % (par['Name'], (par.get('Owner') or {}).get('Name')), False)
        # C. location and classification
        c = r.get('BillingCountry')
        if c in STD_COUNTRIES_BAD or (c and len(c) <= 3 and c.isupper()):
            flag(r, 'C2 Non-standard country', c, False, STD_COUNTRIES_BAD.get(c, 'full country name'))
        tld = d.split('.')[-1] if d else None
        if rg and c and len(c) > 3 and tld in TLD_COUNTRY and TLD_COUNTRY[tld] != c and not par:
            flag(r, 'C1 Country vs website', '%s but website %s' % (c, d), True, TLD_COUNTRY[tld] + ' (check HQ)')
        if rg and r.get('Account_Region__c') in (None, '', 'Unclassified'):
            flag(r, 'C3 Region blank', 'Country %s' % c, True)
        ind, sub_ = r.get('Lyric_Industry__c'), r.get('Lyric_Sub_Industry__c')
        if rg and (not ind or sub_ not in VALID_SUB.get(ind, set())):
            flag(r, 'C4 Industry blank or invalid pair', '%s / %s' % (ind, sub_), True)
        if rg and ind != 'Out of ICP':
            for pat, what in OUT_OF_ICP_NAME:
                if re.search(pat, r['Name'].lower()):
                    flag(r, 'C6 Out-of-scope type', 'Looks like %s' % what, False, 'Lyric Industry Out of ICP'); break
        # D. records and ownership
        if not (r.get('Owner') or {}).get('IsActive', True):
            flag(r, 'D1 Inactive owner', (r.get('Owner') or {}).get('Name'), False, 'RevOps to assign')
        oo = open_opp.get(r['Id'])
        if oo and (r.get('Owner') or {}).get('Name') == 'Floris Bakker':
            others = sorted({x[0] for x in oo if x[0] and x[0] != 'Floris Bakker'})
            if others: flag(r, 'D2 Open opp owned by another rep', '; '.join(others), False, 'Owner to ' + others[0])
        if not t:
            flag(r, 'D3 Type blank', '', True)
        w = won.get(r['Id'], set()); saas = w - {'Professional Services'}
        if t == 'Customer' and not saas:
            if w: flag(r, 'D3 Customer with professional services only', 'Closed-won: Professional Services only, no SaaS', False, 'Type Prospect (professional services alone is not a customer)')
            else: flag(r, 'D3 Customer without any closed-won deal', 'No closed-won opportunity on this account', False, 'Check: parent holds the contract, or Type Prospect')
        if t == 'Prospect' and saas:
            flag(r, 'D3 Prospect with closed-won SaaS', 'Closed-won: %s' % ', '.join(sorted(saas)), False, 'Check: Customer?')
        if rg and r.get('Account_Ownership_Type__c') in (None, '', 'To be enriched'):
            flag(r, 'D4 Ownership type to enrich', r.get('Account_Ownership_Type__c') or 'blank', TIER_RANK.get(r.get('Account_Tier__c')) >= 2)
        if rg and not r.get('Linkedn_URL__c') and TIER_RANK.get(r.get('Account_Tier__c')) >= 2:
            flag(r, 'D5 LinkedIn missing', '', True)
        cd = (r.get('CreatedDate') or '')[:10]
        if cd and cd >= (datetime.date.today() - datetime.timedelta(days=8)).isoformat():
            flag(r, 'D6 New this week', 'Created %s by %s' % (cd, (r.get('CreatedBy') or {}).get('Name')), True)
    # group rules
    for k, grp in names.items():
        grp = [g for g in grp if g.get('Type') in RG_TYPES | {None}]
        if len(grp) > 1:
            ids = {g['Id'] for g in grp}
            related = all(family(g) & (ids - {g['Id']}) for g in grp)
            if related: continue
            for g in grp:
                flag(g, 'B2 Same base name (duplicate, or unit without parent link)', 'Same base name as: ' + '; '.join('%s (%s, %s)' % (o['Name'], o['Id'], (o.get('Owner') or {}).get('Name')) for o in grp if o is not g)
                    , False, 'Merge if same company; else set the group as parent')
    for dmn, grp in doms.items():
        grp = [g for g in grp if g.get('Type') in RG_TYPES | {None}]
        if len(grp) > 1 and len({norm_name(g['Name']) for g in grp}) > 1:
            fam = [family(g) for g in grp]
            for i, g in enumerate(grp):
                others = [o for j, o in enumerate(grp) if j != i and not (fam[i] & {o['Id']} or family(o) & {g['Id']})]
                if others:
                    flag(g, 'B2 Same website, not linked', '%s shared with: %s' % (dmn, '; '.join('%s (%s)' % (o['Name'], o['Id']) for o in others)), False, 'Merge, or set parent-child')
    for v, grp in revs.items():
        if v in PLACEHOLDERS or v < 1e9 or v % 1e7 == 0 or len(grp) > 3: continue
        fams = {frozenset(family(g)) for g in grp}
        if len(grp) > 1 and len({min(f) for f in fams}) > 1:
            for g in grp:
                flag(g, 'A3 Same revenue as unrelated account', '%s also on: %s' % (money(v), '; '.join(o['Name'] for o in grp if o is not g)[:300]), True)
    for pid, kids in children.items():
        p = by.get(pid)
        if not p: continue
        inds = collections.Counter(k.get('Lyric_Industry__c') for k in kids if k.get('Lyric_Industry__c') not in (None, 'Out of ICP'))
        if len(inds) > 1 and p.get('Lyric_Industry__c'):
            for k in kids:
                if k.get('Lyric_Industry__c') not in (p.get('Lyric_Industry__c'), 'Out of ICP', None) and k.get('Type') in RG_TYPES:
                    flag(k, 'C5 Industry differs from parent', '%s vs parent %s (%s)' % (k.get('Lyric_Industry__c'), p['Name'], p.get('Lyric_Industry__c')), True)
    for h in hist:
        try: o, n = float(h.get('OldValue') or 0), float(h.get('NewValue') or 0)
        except (TypeError, ValueError): continue
        who = (h.get('CreatedBy') or {}).get('Name')
        if who == 'Floris Bakker' or not o or not n: continue
        if max(o, n) / min(o, n) >= 1.5 and h.get('AccountId') in by:
            flag(by[h['AccountId']], 'A7 Revenue changed >50% this week', '%s -> %s by %s on %s' % (money(o), money(n), who, h['CreatedDate'][:10]), True)
    # priority: tier, open opp separated, research rules first
    for f in flags:
        f['priority'] = TIER_RANK.get(f['tier'], 0) * 10 + (5 if f['rule'][:2] in ('A1', 'A2', 'A3', 'B2', 'D3', 'D1') else 0) - (100 if f['open_opp'] else 0)
    flags.sort(key=lambda f: (-f['priority'], f['rule'], f['name']))
    os.makedirs(a.out, exist_ok=True)
    cols = ['priority', 'rule', 'name', 'id', 'type', 'tier', 'owner', 'open_opp', 'revenue', 'detail', 'proposal', 'research']
    with open(os.path.join(a.out, 'flags.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(flags)
    cnt = collections.Counter(f['rule'] for f in flags)
    summary = {'accounts': len(accs), 'flags': len(flags), 'accounts_flagged': len({f['id'] for f in flags}),
               'research_queue': sum(1 for f in flags if f['research'] and not f['open_opp']),
               'by_rule': dict(sorted(cnt.items())), 'open_opp_flags': sum(1 for f in flags if f['open_opp'])}
    json.dump(summary, open(os.path.join(a.out, 'summary.json'), 'w'), indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == '__main__':
    main()
