import csv,json,re,collections
D='/home/user/account-cleanup-segmentation/phase8/'
acc=json.load(open('/home/user/account-cleanup-segmentation/phase7/tam_app/data/accounts.json')); by={a['id']:a for a in acc}
opp=set(open(D+'open_opp_accounts_20261209.txt').read().split())
ALLOWED={'AnnualRevenue','Revenue_Data_Source__c','BillingCountry','Website','Lyric_Industry__c','Lyric_Sub_Industry__c','ParentId','Account_Ownership_Type__c'}
plan=collections.defaultdict(dict); src={}; held=[]
def num(v):
    v=v.replace(',','').replace('$','').strip()
    return float(v)
def add(i,f,v,conf,url,batch):
    plan[i][f]=v; src[(i,f)]=(conf,url,batch)
# A: three records (ExxonMobil approved by name despite open opps)
for r in csv.DictReader(open(D+'three_records_out.csv')):
    if r['field'] not in ALLOWED or r['proposed_value']==r['current_value']: continue
    v=r['proposed_value']
    if r['field']=='AnnualRevenue': v=num(v)
    add(r['id'],r['field'],v,r['confidence'],r['source_url'],'A three records')
# B: gaps
for fn in ['gaps_out_1.csv','gaps_out_2.csv']:
    for r in csv.DictReader(open(D+fn)):
        f=r['field']; v=(r['proposed_value'] or '').strip()
        if f not in ALLOWED or not v or v.lower().startswith('needs research'): continue
        i=r['id']
        if by[i]['name'].startswith('TCCC'): continue
        if i in opp: held.append((i,by[i]['name'],f,v,'open opportunity')); continue
        if f=='AnnualRevenue':
            try: v=num(v)
            except: held.append((i,by[i]['name'],f,v,'not a number')); continue
            if v<=0: continue
        if f=='Website' and by[i]['web']: continue
        add(i,f,v,r['confidence'],r['source_url'],'B gaps')
# drop revenue source where no revenue is being set and none exists
for i,p in plan.items():
    if 'Revenue_Data_Source__c' in p and 'AnnualRevenue' not in p and not (by[i]['rev'] or 0)>0: p.pop('Revenue_Data_Source__c')
# C: ownership top-level
PUBLIC_RULE={'Imperial','Imperial Oil, Canada','SABIC','Siemens Healthineers',"Pilgrim's",'Vedanta','Sharp','Maruti Suzuki India','Ternium','Southern Copper','Iveco Group'}
own_new={}
for r in csv.DictReader(open(D+'ownership_proposals_20261209.csv')):
    if r['status']!='Proposed': continue
    i=r['id']; v=r['proposed_value']
    if r['name'] in PUBLIC_RULE and v=='Subsidiary': v='Public'
    if i in plan and 'Account_Ownership_Type__c' in plan[i]: own_new[i]=plan[i]['Account_Ownership_Type__c']; continue
    if i in opp: held.append((i,r['name'],'Account_Ownership_Type__c',v,'open opportunity')); continue
    add(i,'Account_Ownership_Type__c',v,r['confidence'],r['source_url'],'C ownership'); own_new[i]=v
# D: children inherit parent ownership
BAD={None,'','To be enriched','Needs research'}
for a in acc:
    if a['own']!='To be enriched' or not a['pid'] or a['pid'] not in by: continue
    p=own_new.get(a['pid'], by[a['pid']]['own'])
    if p in BAD: continue
    if a['id'] in opp: held.append((a['id'],a['name'],'Account_Ownership_Type__c',p,'open opportunity')); continue
    if 'Account_Ownership_Type__c' in plan.get(a['id'],{}): continue
    add(a['id'],'Account_Ownership_Type__c',p,'High','parent account '+a['pid'],'D inherit parent')
json.dump({k:v for k,v in plan.items()},open(D+'apply_plan_20261209.json','w'),indent=0)
with open(D+'apply_plan_20261209.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['batch','id','name','field','new_value','confidence','source'])
    for i,p in plan.items():
        for k,v in p.items():
            c,u,b=src[(i,k)]; w.writerow([b,i,by[i]['name'],k,v,c,u])
with open(D+'held_back_20261209.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','name','field','proposed_value','reason']); w.writerows(held)
c=collections.Counter(src[(i,k)][2] for i,p in plan.items() for k in p)
print('accounts',len(plan),'field changes',sum(len(p) for p in plan.values()),dict(c))
print('held',len(held),collections.Counter(h[4] for h in held))
print('fields',collections.Counter(k for p in plan.values() for k in p))
print('own values',collections.Counter(p['Account_Ownership_Type__c'] for p in plan.values() if 'Account_Ownership_Type__c' in p))
