import csv
import rows_b
from rows_a import R
ids=[r['Id'] for r in csv.DictReader(open('in_0.csv'))]
names={r['Id']:r['Name'] for r in csv.DictReader(open('in_0.csv'))}
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(',')
w=csv.writer(open('out_0.csv','w',newline='')); w.writerow(cols)
cnt={'H':0,'M':0,'L':0}; miss=[]
for i in ids:
    d=R.get(i)
    if d is None: miss.append(i); d={'note':'not researched'}
    rc=d.get('rc','')
    if 'rev' in d: cnt[rc]+=1
    w.writerow([i,names[i],'Y',d.get('parent',''),d.get('pc',''),d.get('pu',''),d.get('rev',''),d.get('fy',''),rc,d.get('ru',''),'','','','','','','',d['note']])
print(len(ids),cnt,miss)
