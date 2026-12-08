"""Merge unit best-estimate research files into plan step 'unitest' + rollback + review list."""
import csv, json, glob, os
S = '/tmp/claude-0/s/669807506238/scratchpad'
cur = json.load(open(S + '/current_state.json'))
rows = {}
for f in sorted(glob.glob(S + '/r3/units_out_[0-9].csv')) + [S + '/r3/units_out_retry.csv', S + '/r3/units_out_retry2.csv']:
    if not os.path.exists(f): continue
    for r in csv.DictReader(open(f)):
        if r.get('estimate_usd') and r.get('method') not in ('none', ''):
            rows[r['Id']] = r          # retry file overrides first pass
plan = {}; review = []
EXCLUDE = {'liberty steel': 'pre-collapse 2020 company claim; current figure far lower', 'mac': 'upper bound (Estee Lauder makeup category)', 'pepperidge': 'upper bound (Campbell snacks segment)', 'case ih': 'upper bound (CNH agriculture segment)', 'uniphar clinical': 'upper bound', 'quadrant': 'CRM website is a different company', 'asr group': 'lower bound below current value'}
for i, r in rows.items():
    c = cur.get(i)
    if not c: continue
    ex = [v for k, v in EXCLUDE.items() if (r['Name'].lower() == k or r['Name'].lower().startswith(k + ' ') or (len(k) > 4 and k in r['Name'].lower()))]
    if ex: review.append((i, r['Name'], ex[0])); continue
    try: est = float(r['estimate_usd'])
    except: review.append((i, r['Name'], 'unparseable estimate')); continue
    if est < 1e5: review.append((i, r['Name'], 'estimate below 100k')); continue
    par = cur.get(c['ParentId'] or '', {})
    pr = float(par.get('AnnualRevenue') or 0)
    if pr and est >= 0.85 * pr:
        review.append((i, r['Name'], f'estimate {est/1e9:.2f}bn is >=85% of parent {par.get("Name")} {pr/1e9:.2f}bn')); continue
    old = float(c['AnnualRevenue'] or 0)
    if old and abs(est - old) / old <= 0.10: continue
    src = 'Reported' if (r['method'] == '1' and r['conf'] in ('H', 'M')) else 'Estimate'
    plan[i] = {'AnnualRevenue': f'{est:.0f}', 'Revenue_Data_Source__c': src,
               '_basis': f"method {r['method']} {r['conf']}: {r['method_note'][:200]} | {r['source_url']}"}
p = json.load(open('phase3/direct/plan.json')); p['unitest'] = plan
json.dump(p, open('phase3/direct/plan.json', 'w'), indent=0)
with open('phase3/direct/rollback_unitest_20261208.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['step', 'object', 'Id', 'Field', 'Restore_value', 'Written_value'])
    for i, u in plan.items():
        for k in ('AnnualRevenue', 'Revenue_Data_Source__c'): w.writerow(['unitest', 'Account', i, k, cur[i][k], u[k]])
json.dump(review, open('phase3/direct/unitest_review.json', 'w'), indent=0)
print(len(rows), 'estimates;', len(plan), 'to write;', len(review), 'for review')
