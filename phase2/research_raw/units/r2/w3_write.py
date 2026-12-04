import csv, importlib
from w3_data import R
for m in ("w3_a","w3_b","w3_c","w3_d"): importlib.import_module(m)
rows=list(csv.DictReader(open("in_3.csv")))
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(",")
miss=[r["Name"] for r in rows if r["Id"] not in R]
print("missing",miss)
cnt={"H":0,"M":0,"L":0}
with open("out_3.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for r in rows:
        d=R[r["Id"]]
        o={c:"" for c in cols}
        o.update(Id=r["Id"],Name=r["Name"],is_unit="Y",parent_name=d["parent"],parent_conf=d["pconf"] if d["parent"] else "",parent_url=d["purl"] if d["parent"] else "",
          revenue_usd_bn="" if d["rev"] is None else d["rev"],revenue_fy=d["fy"],revenue_conf=d["conf"],revenue_url=d["url"],note=d["note"])
        if d["rev"] is not None: cnt[d["conf"]]+=1
        w.writerow(o)
print(cnt, len(rows))
