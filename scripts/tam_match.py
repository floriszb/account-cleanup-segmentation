"""Match candidate companies against the Salesforce account index.
Usage: python3 scripts/tam_match.py <candidates.csv> <out.csv>
candidates.csv needs columns: name, domain (domain may be blank); other columns are passed through.
Output adds: match (domain|name|fuzzy|none), sf_id, sf_name, sf_type, sf_tier."""
import csv, re, sys, difflib, unicodedata
STOP = {'companies','inc','incorporated','corp','corporation','co','company','ltd','limited','llc','plc','sa','ag','nv','se','spa','s.a.','gmbh','group','holdings','holding','the','international','intl','brands','foods','food','&','and'}
def norm(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower().replace('&', ' and ')
    n = re.sub(r'[^a-z0-9 ]', ' ', n)
    return ' '.join(t for t in n.split() if t not in STOP)
def dom(d):
    d = (d or '').lower().strip(); d = re.sub(r'^https?://', '', d); d = re.sub(r'^www\.', '', d)
    return d.split('/')[0]
def root(d):
    p = d.split('.')
    return p[-3] if len(p) > 2 and p[-2] in ('co','com','com.br','co.uk') else (p[-2] if len(p) > 1 else d)
idx = list(csv.DictReader(open('phase5/accounts_index.csv')))
by_dom = {}; by_root = {}; by_name = {}
for r in idx:
    if r['Domain']:
        by_dom.setdefault(r['Domain'], r); by_root.setdefault(root(r['Domain']), r)
    k = norm(r['Name'])
    if k: by_name.setdefault(k, r)
names = list(by_name)
cand = list(csv.DictReader(open(sys.argv[1])))
out = []
for c in cand:
    d = dom(c.get('domain')); n = norm(c.get('name', ''))
    m, how = None, 'none'
    if d and d in by_dom: m, how = by_dom[d], 'domain'
    elif d and root(d) in by_root and len(root(d)) > 3: m, how = by_root[root(d)], 'domain_root'
    elif n in by_name: m, how = by_name[n], 'name'
    else:
        g = difflib.get_close_matches(n, names, n=1, cutoff=0.88) if n else []
        if g: m, how = by_name[g[0]], 'fuzzy'
    row = dict(c); row.update(match=how, sf_id=m['Id'] if m else '', sf_name=m['Name'] if m else '', sf_type=m['Type'] if m else '', sf_tier=m['Tier'] if m else '')
    out.append(row)
w = csv.DictWriter(open(sys.argv[2], 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
from collections import Counter; print(Counter(r['match'] for r in out))
