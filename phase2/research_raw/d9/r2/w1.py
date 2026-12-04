import csv
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(",")
d="/tmp/claude-0/s/669807506238/scratchpad/research_d9/r2/"
rows=list(csv.DictReader(open(d+"in_1.csv")))
o={}
o["001bV000018yIvuQAE"]=dict(is_unit="N",revenue_usd_bn="5.4",revenue_fy="FY2025",revenue_conf="L",revenue_url="https://craft.co/puget-energy/financials",hq_country="United States",country_conf="H",country_url="https://www.pse.com/-/media/PDFs/001-Energy-Supply/003-Acquiring-Energy/2026-Gas-Decarbonization-RFP/PES-10K-20251231.pdf",lyric_industry="Energy & Utilities",lyric_sub_industry="Conventional Power & Utilities",industry_conf="L",industry_url="https://www.cbinsights.com/company/puget-energy",note="Revenue from Craft aggregator (~99% from Puget Sound Energy); HQ Bellevue WA per FY2025 10-K cover page; industry from utility-subsidiary description")
o["001bV000018yIvqQAE"]=dict(is_unit="Y",parent_name="Revvity",parent_conf="M",parent_url="https://www.euroimmun.com/about-us/company-profile/",hq_country="United States",country_conf="L",country_url="https://medindexer.com/directory/euroimmun-us-inc",note="US arm of Euroimmun (Lubeck, Germany), owned by Revvity; US address Mountain Lakes NJ; no standalone revenue found; industry not found in results")
o["001bV000018yIvNQAU"]=dict(is_unit="Y",parent_name="VodafoneZiggo",parent_conf="H",parent_url="https://www.vodafoneziggo.nl/en/integrated-annual-report-2025/",hq_country="Netherlands",country_conf="H",country_url="https://www.vodafoneziggo.nl/en/integrated-annual-report-2025/",note="Ziggo brand within VodafoneZiggo JV (Utrecht); standalone revenue not found, group 2025 revenue EUR 4.0bn (not assigned); industry not found in results")
o["001bV000017GdVxQAK"]=dict(is_unit="N",revenue_usd_bn="2.6",revenue_fy="2025",revenue_conf="M",revenue_url="https://dfg.nl/en/news/heemskerk-flowers-becomes-part-of-dutch-flower-group/",hq_country="Netherlands",country_conf="L",country_url="https://www.liza.nl/en/34109352/dutch-flower-group",note="Revenue EUR 2.3bn combined per company press material, converted at approx 1.13 USD/EUR; HQ De Kwakel per third-party registry; industry not found in results")
o["001bV000015aO41QAE"]=dict(is_unit="N",revenue_usd_bn="2.78",revenue_fy="2025",revenue_conf="L",revenue_url="https://stockanalysis.com/quote/fra/PHH2/revenue/",hq_country="Germany",country_conf="L",country_url="https://www.globaldata.com/company-profile/paul-hartmann-ag/",note="Assumed Paul Hartmann AG (Heidenheim). Revenue EUR 2.46bn per stockanalysis at approx 1.13 USD/EUR; sources conflict (EUR 2.41bn Eulerpool); company annual report not opened; industry not found in results")
oth="Not researched: WebSearch budget exhausted (shared limit) before this company; not found"
out=csv.DictWriter(open(d+"out_1.csv","w",newline=""),fieldnames=cols)
out.writeheader()
for r in rows:
    x={c:"" for c in cols}; x["Id"]=r["Id"]; x["Name"]=r["Name"]
    x.update(o.get(r["Id"],{"note":oth}))
    out.writerow(x)
