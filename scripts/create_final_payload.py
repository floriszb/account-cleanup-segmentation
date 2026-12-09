"""Print a composite create payload for phase5/create_plan_final.csv.
Usage: create_final_payload.py pass(1|2) lo hi   (pass 2 needs phase5/created_final_ids.json mapping key->Id)"""
import csv, json, sys, os
P = list(csv.DictReader(open('phase5/create_plan_final.csv')))
ps, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ids = json.load(open('phase5/created_final_ids.json')) if os.path.exists('phase5/created_final_ids.json') else {}
rows = [r for r in P if (not r['parent_create_key']) == (ps == '1')][lo:hi]
recs = []
for r in rows:
    d = {"attributes": {"type": "Account"}, "Name": r['Name']}
    for f in ('Website', 'BillingCountry', 'Lyric_Industry__c', 'Lyric_Sub_Industry__c'):
        if r[f]: d[f] = r[f]
    if r['AnnualRevenue']:
        d['AnnualRevenue'] = int(r['AnnualRevenue']); d['Revenue_Data_Source__c'] = r['Revenue_Data_Source__c']
    par = r['parent_sf_id'] or ids.get(r['parent_create_key'], '')
    if r['parent_create_key'] and not par: sys.exit('unresolved parent ' + r['key'])
    if par: d['ParentId'] = par
    recs.append(d)
print(json.dumps({"allOrNone": False, "records": recs}, ensure_ascii=False, separators=(',', ':')))
print('KEYS', json.dumps([r['key'] for r in rows]), file=sys.stderr)
