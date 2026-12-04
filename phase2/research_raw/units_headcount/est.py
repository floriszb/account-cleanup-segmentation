import csv,glob,re,json,sys
S='/tmp/claude-0/s/669807506238/scratchpad'; R='/home/user/account-cleanup-segmentation/'
units={r['Id']:r for r in csv.DictReader(open(S+'/units/hc/in.csv'))}
bk={r['Id']:r for r in csv.DictReader(open(R+'phase0/backup_20261204.csv'))}
prop_par={};prop_rev={}
for f in ('phase2/wave1_proposals.csv','phase2/waveD9_proposals.csv'):
    for r in csv.DictReader(open(R+f)):
        if r['Field'].startswith('ParentId') and r['Action'] in('Apply','Review') and r['Proposed value'][:3]=='001':
            prop_par[r['Id']]=r['Proposed value'].split()[0]
        if r['Field']=='AnnualRevenue' and r['Action'] in('Apply','Review') and r['Proposed value'] and r['Source link']:
            prop_rev[r['Id']]=(float(r['Proposed value']),r['Source link'],r['Confidence'])
# unit clay
uc={}
for f in ('out_units_a.csv','out_units_b.csv'):
    for r in csv.DictReader(open(S+'/units/hc/'+f)): uc[r['Id']]=r
cl={r['Id']:r for r in csv.DictReader(open(S+'/clay_out.csv'))}
# parent clay
pc={}
for f in ('out_parents_a.csv','out_parents_b.csv'):
    for r in csv.DictReader(open(S+'/units/hc/'+f)): pc[r['Parent_name']]=r
# raw research group revenue (latest with url)
raw={}
for f in sorted(glob.glob(S+'/research*/**/*.csv',recursive=True))+sorted(glob.glob(S+'/units/r*/out_*.csv')):
    try:
        for r in csv.DictReader(open(f)):
            if r.get('Id') in units and r.get('revenue_usd_bn') and r.get('revenue_url'):
                try: raw[r['Id']]=(float(r['revenue_usd_bn'])*1e9,r['revenue_url'],r.get('revenue_fy',''),r.get('note','')[:200])
                except: pass
    except Exception: pass
BAD=re.compile(r'not usable|do not use|HQ-only|clearly wrong',re.I)
out=[];why={}
from collections import Counter
for i,u in units.items():
    def miss(k): why[i]=k
    ue=None;usrc=''
    c=uc.get(i)
    if c and c['unit_employees'] and c['match_quality'] in('H','M'): ue=float(c['unit_employees']);usrc='Clay ('+c['match_quality']+') '+c['employee_source']
    elif cl.get(i,{}).get('employee_count'):
        try: ue=float(cl[i]['employee_count']);usrc='Clay (D11 run)'
        except: pass
    if not ue: miss('no unit headcount'); continue
    p=pc.get(u['Parent_name'])
    if not p or not p['group_employees'] or p['match_quality'] not in('H','M') or BAD.search(p['note']): miss('group headcount not usable'); continue
    ge=float(p['group_employees'])
    if ge < 2*ue: miss('group headcount not > 2x unit'); continue
    # group revenue
    par=bk.get(i,{}).get('ParentId') or prop_par.get(i)
    grev=None;gsrc=''
    if par and par in prop_rev: grev,gsrc,_=prop_rev[par]; gsrc='parent account (proposed, sourced) '+gsrc
    elif par and par in bk and bk[par]['AnnualRevenue'] and bk[par]['Revenue_Data_Source__c']=='Reported':
        grev=float(bk[par]['AnnualRevenue']); gsrc='parent account in Salesforce '+par+' (Reported)'
    elif i in raw: grev,url,fy,_=raw[i]; gsrc=f'group revenue FY{fy} {url}'
    if not grev: miss('no sourced group revenue'); continue
    est=grev*ue/ge
    out.append(dict(Id=i,Name=u['Name'],Parent=u['Parent_name'],unit_emp=int(ue),group_emp=int(ge),group_rev=grev,estimate=round(est,-5),
        cur=float(bk.get(i,{}).get('AnnualRevenue') or 0),unit_src=usrc,group_emp_src='Clay '+p['clay_name']+' ('+p['match_quality']+')',group_rev_src=gsrc))
print(len(out),Counter(why.values()))
json.dump(out,open(S+'/units/hc/est.json','w'),indent=0)
def tier(x): return 'Whale/Orca >=5B' if x>=5e9 else '1-5B' if x>=1e9 else '<1B'
print(Counter((tier(o['cur']),tier(o['estimate'])) for o in out))
for o in sorted(out,key=lambda o:-o['cur'])[:25]: print(f"{o['Name'][:28]:28} {o['Parent'][:22]:22} {o['unit_emp']:>7} / {o['group_emp']:>7}  grp {o['group_rev']/1e9:7.1f}  est {o['estimate']/1e9:6.2f}  cur {o['cur']/1e9:6.1f}")
