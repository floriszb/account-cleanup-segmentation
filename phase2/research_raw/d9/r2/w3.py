import csv
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(",")
inp=list(csv.DictReader(open("/tmp/claude-0/s/669807506238/scratchpad/research_d9/r2/in_3.csv")))
S={}
S["Novonesis"]=dict(revenue_usd_bn="4.70",revenue_fy="FY2025",revenue_conf="H",revenue_url="https://www.globenewswire.com/news-release/2026/02/25/3244258/0/en/novonesis-annual-report-2025.html",hq_country="Denmark",country_conf="M",country_url="https://filings.xbrl.org/529900T6WNZXD2R3JW38/2025-09-30/ESEF/DK/0/Novonesis-2025-09-30-en/reports/Novonesis-2025-09-30-en.xhtml",note="Net sales EUR 4,157.6m converted at approx 1.13 USD/EUR; industry not described in results, left blank")
S["Manuchar"]=dict(hq_country="Belgium",country_conf="L",country_url="https://www.cbinsights.com/investor/manuchar",note="Revenue: only 'more than 1 billion EUR' floor claim found, no figure; estimates conflict (Growjo 0.56, Prospeo 2.8) so left blank. Antwerp HQ. Industry not described in results")
S["Tata Communications"]=dict(revenue_usd_bn="2.70",revenue_fy="FY2025 (to Mar 2025)",revenue_conf="H",revenue_url="https://www.tatacommunications.com/press-release/q4-fy2025-financial-results",note="Gross revenue INR 23,109 crore (INR 231.09bn) converted at approx 85.6 INR/USD; HQ country and industry not stated in results")
S["Avara Foods"]=dict(revenue_usd_bn="1.72",revenue_fy="FY to 31 May 2025",revenue_conf="M",revenue_url="https://meatmanagement.com/news/avara-achieved-13bn-turnover-in-2025/85737.article",hq_country="United Kingdom",country_conf="L",country_url="https://www.cbinsights.com/company/avara-foods",lyric_industry="Process Manufacturing",lyric_sub_industry="Food & Ingredients",industry_conf="M",industry_url="https://meatmanagement.com/news/avara-achieved-13bn-turnover-in-2025/85737.article",note="Turnover GBP 1.3bn at approx 1.32 USD/GBP; poultry processor; HQ Brackley England; parent not in results")
S["Ascent"]=dict(revenue_usd_bn="2.5",revenue_fy="unknown",revenue_conf="L",revenue_url="https://rocketreach.co/answers/what-is-the-annual-revenue-of-ascent-global-logistics_b4b90916fb2c4489",hq_country="United States",country_conf="L",country_url="https://leadiq.com/c/ascent-global-logistics/5a1d9d532300005a008d2baa",lyric_industry="Logistics & 3PL",lyric_sub_industry="Freight Forwarding & 3PL",industry_conf="M",industry_url="https://www.freightwaves.com/news/ascent-global-logistics-lands-new-owner",note="Ascent Global Logistics, Belleville MI; $2.5bn is a company claim repeated by RocketReach/ZoomInfo, other estimates conflict (LeadIQ 5, IncFact 0.1-0.5); parent/owner not clearly stated")
with open("/tmp/claude-0/s/669807506238/scratchpad/research_d9/r2/out_3.csv","w",newline="") as f:
    w=csv.DictWriter(f,cols);w.writeheader()
    for r in inp:
        d={c:"" for c in cols};d["Id"]=r["Id"];d["Name"]=r["Name"]
        if r["Name"] in S: d.update(S[r["Name"]])
        else: d["note"]="not found: web search budget exhausted before this company could be searched"
        w.writerow(d)
