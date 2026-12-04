import csv
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(",")
inp=list(csv.DictReader(open('/tmp/claude-0/s/669807506238/scratchpad/research_d9/r2b/in_3.csv')))
D={}
def r(name,**k): D[name]=k
CM="Cement & Building Materials";PM="Process Manufacturing"
r("Roca Tile USA",is_unit="Y",parent_name="Roca Group",parent_conf="H",parent_url="https://rocatileusa.com/about-us",
 hq_country="United States",country_conf="L",country_url="https://www.zoominfo.com/c/roca-tile-usa/466534664",
 lyric_industry=PM,lyric_sub_industry=CM,industry_conf="H",industry_url="https://rocatileusa.com/about-us",
 note="Revenue blank: only group revenue (Roca Group EUR1.96bn 2025) and conflicting estimates; ZoomInfo $2.4bn matches CRM bulk figure. HQ Miami FL per search summary of listings; country_url L")
r("Rockman Industries",is_unit="Y",parent_name="Hero Group",parent_conf="L",parent_url="https://www.clodura.ai/directory/company/rockman-industries",
 revenue_usd_bn="0.95",revenue_fy="unspecified (page updated Nov 2025)",revenue_conf="L",revenue_url="https://www.clodura.ai/directory/company/rockman-industries",
 hq_country="India",country_conf="L",country_url="https://www.emis.com/php/company-profile/IN/Rockman_Industries_Limited_en_3749788.html",
 lyric_industry="Discrete Manufacturing",lyric_sub_industry="Auto & Auto Suppliers",industry_conf="L",industry_url="https://www.cbinsights.com/investor/rockman-industries",
 note="Revenue is Clodura estimate $950m, year unclear; verify vs filings")
r("CERATIZIT",is_unit="Y",parent_name="Plansee Group",parent_conf="M",parent_url="https://en.wikipedia.org/wiki/Ceratizit",
 revenue_usd_bn="2.2",revenue_fy="2025 (estimate)",revenue_conf="L",revenue_url="https://rocketreach.co/answers/what-is-the-annual-revenue-of-ceratizit_b5c7a233f42e0d55",
 hq_country="Luxembourg",country_conf="M",country_url="https://en.wikipedia.org/wiki/Ceratizit",
 lyric_industry="Discrete Manufacturing",lyric_sub_industry="Professional & Industrial Tools",industry_conf="M",industry_url="https://en.wikipedia.org/wiki/Ceratizit",
 note="Revenue is RocketReach/ZoomInfo estimate; Matmatch says 1B+; no official figure found. Owner per Wikipedia (Plansee Group); Ceratizit is itself a group")
r("San Miguel Pure Foods",is_unit="Y",parent_name="San Miguel Corporation",parent_conf="M",parent_url="https://en.wikipedia.org/wiki/San_Miguel_Food_and_Beverage",
 revenue_usd_bn="7.0",revenue_fy="2024",revenue_conf="L",revenue_url="https://www.globaldata.com/company-profile/san-miguel-food-and-beverage-inc/",
 hq_country="Philippines",country_conf="M",country_url="https://en.wikipedia.org/wiki/San_Miguel_Food_and_Beverage",
 lyric_industry="Consumer Products",lyric_sub_industry="Food & Beverages",industry_conf="M",industry_url="https://en.wikipedia.org/wiki/San_Miguel_Food_and_Beverage",
 note="Now San Miguel Food and Beverage Inc, Pasig, Philippines (CRM country US is wrong). Revenue per GlobalData (secondary aggregator); other sources $3.2-6.6bn, scope/year differ")
r("Menasha Corporation",hq_country="United States",country_conf="L",country_url="https://incfact.com/company/menasha-neenah-wi",
 note="Revenue blank: estimates conflict ($1.2bn LeadIQ to $5.9bn IBISWorld), none from filings. HQ Neenah WI. Industry not stated in results; not found")
r("U Logistique",is_unit="Y",parent_name="Systeme U (Cooperative U)",parent_conf="M",parent_url="https://www.lejournaldesentreprises.com/article/u-log-centralise-la-logistique-du-groupement-u-27037",
 hq_country="France",country_conf="M",country_url="https://www.lejournaldesentreprises.com/entreprise/u-logistique",
 note="Logistics arm of Systeme U retail cooperative (captive logistics); revenue blank, only group figure (EUR25.89bn 2023). Industry: unit serves a retail group, no clear sub-industry sourced, left blank")
r("Schweitzer Engineering Laboratories (SEL)",hq_country="United States",country_conf="H",country_url="https://selinc.com/company/history/",
 note="Revenue not found (private, employee-owned). Industry not stated in results; not found. Pullman WA")
r("Eviosys",hq_country="Switzerland",country_conf="L",country_url="https://www.cbinsights.com/company/eviosys/",
 note="Revenue not found for Eviosys. Crown Holdings sold its Eviosys equity investment in Q4 2025 (Crown 10-K/press release); current owner/parent not confirmed from a source. Industry not stated in results")
r("VIZIO",is_unit="Y",parent_name="Walmart",parent_conf="H",parent_url="https://corporate.walmart.com/news/2024/12/03/walmart-completes-acquisition-of-vizio",
 revenue_usd_bn="1.739",revenue_fy="FY ended 2024-09-30",revenue_conf="L",revenue_url="https://electroiq.com/stats/vizio-statistics/",
 hq_country="United States",country_conf="M",country_url="https://en.wikipedia.com/wiki/Vizio",
 note="Acquired by Walmart Dec 2024, now reported in Walmart US segment; revenue is last pre-acquisition figure from stats site. Industry not stated in results")
r("Luminous",is_unit="Y",parent_name="Schneider Electric",parent_conf="M",parent_url="https://www.wikiwand.com/en/articles/Luminous_Power_Technologies",
 revenue_usd_bn="0.526",revenue_fy="FY2024 (Mar 2024)",revenue_conf="L",revenue_url="https://craft.co/luminous-power-technologies",
 hq_country="India",country_conf="M",country_url="https://www.wikiwand.com/en/articles/Luminous_Power_Technologies",
 lyric_industry="Energy & Utilities",lyric_sub_industry="Renewables",industry_conf="L",industry_url="https://renewablewatch.in/2024/04/15/luminous-power-technologies-diversifying-into-solar-module-manufacturing/",
 note="Revenue INR 43.9bn (Craft.co) at ~83.5 INR/USD; other sources conflict (Tofler >INR50cr; INR4,059cr FY22). Inverters/UPS/storage plus solar modules; industry choice is judgment")
r("Wintershall Dea",is_unit="Y",parent_name="Harbour Energy",parent_conf="H",parent_url="https://www.harbourenergy.com/news-and-media/latest-news/2025/full-year-results-2024",
 lyric_industry="Energy & Utilities",lyric_sub_industry="Oil & Gas",industry_conf="H",industry_url="https://www.harbourenergy.com/news-and-media/latest-news/2025/full-year-results-2024",
 note="Harbour completed acquisition of Wintershall Dea non-Russian upstream business 3 Sep 2024; standalone revenue not reported, only Harbour group ($6.2bn 2024). HQ country not found")
r("Dwr Cymru Welsh Water",is_unit="Y",parent_name="Glas Cymru Holdings Cyfyngedig",parent_conf="L",parent_url="https://open.endole.co.uk/insight/company/09917809-glas-cymru-holdings-cyfyngedig",
 revenue_usd_bn="1.172",revenue_fy="FY to 2025-03-31",revenue_conf="L",revenue_url="https://open.endole.co.uk/insight/company/02366777-dwr-cymru-cyfyngedig",
 hq_country="United Kingdom",country_conf="L",country_url="https://open.endole.co.uk/insight/company/02366777-dwr-cymru-cyfyngedig",
 lyric_industry="Energy & Utilities",lyric_sub_industry="Conventional Power & Utilities",industry_conf="H",industry_url="https://corporate.dwrcymru.com/en/news-media/2025/welsh-water-invests-record-amount-of-629m--in-its-water-and-wastewater-networks",
 note="Revenue GBP915.7m (Endole) at ~1.28 USD/GBP; audited report is on corporate.dwrcymru.com. Water/wastewater utility, nearest Lyric fit is utilities. Cardiff, Wales")
r("CountryMark",revenue_usd_bn="1.43",revenue_fy="2025",revenue_conf="H",revenue_url="https://www.countrymark.com/about-us/news-releases/countrymark-ranked-among-indianas-largest-private-companies/",
 hq_country="United States",country_conf="M",country_url="https://indyencyclopedia.org/countrymark-cooperative/",
 note="Farmer-owned cooperative, Indianapolis. Industry not stated in results; not found")
r("Prime Communications",hq_country="United States",country_conf="L",country_url="https://builtin.com/company/prime-communications",
 note="Revenue blank: estimates conflict ($1bn-$5bn). Largest privately held AT&T Authorized Retailer (Sugar Land TX); wireless retailer, no clean Lyric sub-industry sourced")
r("Haribo",hq_country="Germany",country_conf="M",country_url="https://www.Wikipedia.com/wiki/Haribo",
 lyric_industry="Consumer Products",lyric_sub_industry="Food & Beverages",industry_conf="M",industry_url="https://www.foodnavigator.com/Article/2026/04/27/haribo-gummy-first-strategy-fuels-global-growth/",
 note="Group revenue not found; 2025 record volumes (+4.5% sales) but no group euro figure. Head office Grafschaft since 2018")
r("Conair Corporation",hq_country="United States",country_conf="M",country_url="https://en.Wikipedia.com/wiki/BaByliss",
 revenue_usd_bn="2.0",revenue_fy="unspecified (IBISWorld 2026 profile)",revenue_conf="L",revenue_url="https://www.ibisworld.com/united-states/supplieriq/conair-llc/10091/",
 note="Revenue is IBISWorld estimate; Wikipedia $2.11bn is 2016, ZoomInfo $1.4bn. Stamford CT. Industry not stated in results")
r("URM Stores Inc",hq_country="United States",country_conf="M",country_url="https://en.wikipedia.org/wiki/URM_Stores",
 revenue_usd_bn="1.8",revenue_fy="2025 (approx)",revenue_conf="M",revenue_url="https://www.spokesman.com/stories/2025/aug/04/then-and-now-urm-stores-warehouse",
 lyric_industry="Retail & Distribution",lyric_sub_industry="Food Distribution",industry_conf="M",industry_url="https://www.spokanejournal.com/local-news/urm-grows-west/",
 note="Spokane WA wholesale grocery cooperative; $1.8bn annual sales per company website as cited by Spokesman-Review 2025. Sub-industry changed from Distributors to Food Distribution")
r("SEG Automotive",hq_country="Germany",country_conf="L",country_url="https://www.cbinsights.com/company/seg-automotive",
 lyric_industry="Discrete Manufacturing",lyric_sub_industry="Auto & Auto Suppliers",industry_conf="L",industry_url="https://www.cbinsights.com/company/seg-automotive",
 note="Revenue not found. Stuttgart")
r("Franz",hq_country="United States",country_conf="M",country_url="https://en.wikipedia.org/wiki/Franz_Bakery",
 lyric_industry=PM,lyric_sub_industry="Food & Ingredients",industry_conf="M",industry_url="https://en.wikipedia.org/wiki/Franz_Bakery",
 note="Franz Family Bakeries / United States Bakery, Portland OR. Revenue blank: estimates conflict ($0.5-5bn). Bread/pastry maker")
r("North American Lighting",is_unit="Y",parent_name="Koito Manufacturing",parent_conf="H",parent_url="https://nal.com/corporate-headquarters/",
 hq_country="United States",country_conf="H",country_url="https://nal.com/corporate-headquarters/",
 lyric_industry="Discrete Manufacturing",lyric_sub_industry="Auto & Auto Suppliers",industry_conf="H",industry_url="https://www.nal.com/?p=2167",
 note="Wholly owned subsidiary of Koito; revenue not found (aggregator 459.1M unreliable, no currency/year). Paris IL")
r("Toyota Tsusho America",is_unit="Y",parent_name="Toyota Tsusho Corporation",parent_conf="M",parent_url="https://www.Wikipedia.com/wiki/Toyota_Tsusho",
 hq_country="United States",country_conf="L",country_url="https://leadiq.com/c/toyota-tsusho-america/5a1d85c92400002400603087",
 lyric_industry="Retail & Distribution",lyric_sub_industry="Distributors",industry_conf="L",industry_url="https://www.taiamerica.com/?p=7139",
 note="Revenue blank: only conflicting estimates ($28m to $250-500m); parent FY3/2025 JPY10.31tn. HQ New York per LeadIQ (Kentucky listing also seen)")
r("Ply Gem Canada",is_unit="Y",parent_name="Cornerstone Building Brands",parent_conf="H",parent_url="https://www.cornerstonebuildingbrands.com/news/oh-canada-how-cornerstone-building-brands-is-championing-product-innovation-north-of-the-border",
 hq_country="Canada",country_conf="L",country_url="https://www.houzz.com/professionals/building-supplies/ply-gem-canada-cornerstone-building-brands-pfvwus-pf~1229585787",
 lyric_industry=PM,lyric_sub_industry=CM,industry_conf="M",industry_url="https://www.cornerstonebuildingbrands.com/news/oh-canada-how-cornerstone-building-brands-is-championing-product-innovation-north-of-the-border",
 note="Canadian business unit of Cornerstone Building Brands; revenue not found (unit-level). Calgary office listing only")
r("MediaCom",hq_country="United States",country_conf="H",country_url="https://mediacomcable.com/investor-relations",
 lyric_industry="Telecommunications",lyric_sub_industry="Wireline/Cable & Broadband",industry_conf="H",industry_url="https://mediacomcable.com/about/news/mediacom-best-managed-company-for-5th-consecutive-year",
 note="Mediacom Communications (cable), Mediacom Park NY. Revenue not found (estimates only >$1bn)")
r("Cavendish Farms",is_unit="Y",parent_name="J.D. Irving, Limited",parent_conf="M",parent_url="https://en.wikipedia.com/wiki/Cavendish_Farms",
 revenue_usd_bn="2.1",revenue_fy="unspecified",revenue_conf="L",revenue_url="https://www.zoominfo.com/c/cavendish-farms/1138077067",
 hq_country="Canada",country_conf="M",country_url="https://en.wikipedia.com/wiki/Cavendish_Farms",
 lyric_industry=PM,lyric_sub_industry="Food & Ingredients",industry_conf="M",industry_url="https://en.wikipedia.com/wiki/Cavendish_Farms",
 note="Revenue is ZoomInfo estimate and equals the CRM bulk figure, so not independent; treat as unverified. Dieppe NB")
r("Red Chamber",hq_country="United States",country_conf="L",country_url="https://leadiq.com/c/red-chamber-company/5a1d848924000024005f14ef",
 lyric_industry="Retail & Distribution",lyric_sub_industry="Food Distribution",industry_conf="L",industry_url="https://www.worldbenchmarkingalliance.org/publication/seafood-stewardship-index/companies/red-chamber-group",
 note="Seafood importer/processor, Vernon CA. Revenue blank: only old figures ($2.2bn FY2017, $2.575bn 2018) and LeadIQ $309m")
r("Duvenbeck",note="not found: search returned no results about this company")
r("CoorsTek, Inc.",hq_country="United States",country_conf="M",country_url="https://Www.Wikipedia.org/wiki/CoorsTek",
 note="Revenue blank: estimates conflict ($100m-$5bn). Golden CO. Industry not stated in results; CRM building-materials class unverified")
r("Freudenberg Flow Technologies",is_unit="Y",parent_name="Freudenberg Group",parent_conf="H",parent_url="https://www.freudenberg.com/en/company/press-media/news-detail/2023-12-04-new-business-group-freudenberg-flow-technologies",
 hq_country="Germany",country_conf="H",country_url="https://www.freudenberg.com/en/company/press-media/news-detail/2023-12-04-new-business-group-freudenberg-flow-technologies",
 note="Business group formed 2024 (EagleBurgmann + Oil & Gas Technologies). Revenue blank: only '>EUR1bn expected' 2023 outlook, no actual. Industry not stated in results")
r("Bachoco USA",is_unit="Y",parent_name="Industrias Bachoco",parent_conf="M",parent_url="https://www.provisioneronline.com/articles/97316-ok-industries-acquired-by-industrias-bachoco-",
 revenue_usd_bn="1.22",revenue_fy="2022",revenue_conf="M",revenue_url="https://wattagnet.com/top-poultry-companies/company/ok-foods-inc",
 hq_country="United States",country_conf="M",country_url="https://www.fmi.org/uploadFiles/directoryPDF/a5dffd090eb706967fccb6848093a15a.pdf",
 lyric_industry=PM,lyric_sub_industry="Food & Ingredients",industry_conf="M",industry_url="https://wattagnet.com/top-poultry-companies/company/ok-foods-inc",
 note="OK Foods, Fort Smith AR; revenue is 2022 (WATTAgNet), no newer figure found")
r("Danone North America",is_unit="Y",parent_name="Danone",parent_conf="M",parent_url="https://dairynews.today/milkypedia/organization/danone_north_america_pbc_9210117",
 hq_country="United States",country_conf="M",country_url="https://www.bcorporation.net//en-us/find-a-b-corp/company/danone-north-america",
 lyric_industry="Consumer Products",lyric_sub_industry="Food & Beverages",industry_conf="M",industry_url="https://en.wikipedia.com/wiki/WhiteWave_Foods",
 note="Revenue blank: only 2017 '>$6bn' launch claim; Danone group EUR/USD28.95bn FY2024 is parent. White Plains NY / Broomfield CO")
r("Alkegen",hq_country="United States",country_conf="L",country_url="https://www.cbinsights.com/company/unifrax",
 revenue_usd_bn="2.2",revenue_fy="unspecified (estimate)",revenue_conf="L",revenue_url="https://growjo.com/company/ALKEGEN",
 note="Revenue is Growjo estimate. Buffalo NY per CB Insights (other sources differ). Clearlake portfolio company. Industry not stated in results")
r("Entergy Nuclear",is_unit="Y",parent_name="Entergy Corporation",parent_conf="H",parent_url="https://www.entergy.com/about",
 hq_country="United States",country_conf="H",country_url="https://www.entergy.com/about",
 lyric_industry="Energy & Utilities",lyric_sub_industry="Conventional Power & Utilities",industry_conf="H",industry_url="https://www.entergy.com/wp-content/uploads/2026/04/Entergy-fact-sheet-2026.pdf",
 note="Nuclear fleet unit of Entergy (Jackson MS fleet HQ; corporate New Orleans). No unit revenue; group operating revenue $12.9bn 2025")
r("BellRing Brands (Premier Protein)",revenue_usd_bn="2.3166",revenue_fy="FY2025 (Sep 30, 2025)",revenue_conf="H",revenue_url="https://www.sec.gov/Archives/edgar/data/1772016/000162828025052773/brbrexh991-q42025earningsr.htm",
 hq_country="United States",country_conf="M",country_url="https://sg.finance.yahoo.com/quote/BRBR/profile",
 lyric_industry="Consumer Products",lyric_sub_industry="Food & Beverages",industry_conf="L",industry_url="https://www.foodprocessing.com/directory/company/55389925/bellring-brands-inc",
 note="Net sales $2,316.6m FY2025 per Q4 earnings release. St. Louis MO. Premier Protein is a brand of BellRing")
r("ABF Ingredients",is_unit="Y",parent_name="Associated British Foods",parent_conf="H",parent_url="https://www.abf.co.uk/our-businesses/food/ingredients",
 hq_country="United Kingdom",country_conf="M",country_url="https://wikiwand.com/EN/Associated_British_Foods",
 lyric_industry=PM,lyric_sub_industry="Food & Ingredients",industry_conf="H",industry_url="https://www.abf.co.uk/our-businesses/food/ingredients",
 note="Division of ABF; revenue blank: only segment figure GBP2,105m (includes AB Mauri, year unclear) and group figures. Country is parent HQ London")
r("Crane Worldwide Logistics",hq_country="United States",country_conf="L",country_url="https://pitchbook.com/profiles/company/128761-66",
 lyric_industry="Logistics & 3PL",lyric_sub_industry="Freight Forwarding & 3PL",industry_conf="L",industry_url="https://www.ttnews.com/logistics/companies/crane/2023",
 note="Houston TX. Revenue blank: estimates conflict ($290m-$2bn), none from company")
r("Alltech",hq_country="United States",country_conf="H",country_url="https://alltech.com/about/locations/global-headquarters-0",
 note="Nicholasville KY. Revenue blank: estimates conflict ($0.5-3bn). Animal nutrition/crop science; CRM Pharma class unverified and no clean Lyric fit sourced")
r("Ferrara Candy",is_unit="Y",parent_name="Ferrero",parent_conf="H",parent_url="https://www.ferrara.com/news/global-confectionery-group-ferrero-acquires-ferrara",
 revenue_usd_bn="1.5",revenue_fy="2022",revenue_conf="H",revenue_url="https://www.ferrara.com/about",
 hq_country="United States",country_conf="H",country_url="https://www.ferrara.com/about",
 lyric_industry="Consumer Products",lyric_sub_industry="Food & Beverages",industry_conf="H",industry_url="https://www.ferrara.com/about",
 note="Net revenue $1.5bn in 2022 per company site; no newer figure found. HQ Chicago")
r("SHOWA",note="Revenue not found (Prospeo $36.8m implausible, not used). HQ country unclear (Amsterdam commercial address; founded in Japan). Glove maker; no clean Lyric sub-industry sourced")
r("Wilbur-Ellis Nutrition",is_unit="Y",parent_name="Wilbur-Ellis Company",parent_conf="M",parent_url="https://mergr.com/company/wilbur-ellis-nutrition",
 hq_country="United States",country_conf="L",country_url="https://www.cbinsights.com/company/wilbur-ellis-company",
 note="Revenue blank: parent $3.5bn only (company site wilburellis.com/about). Parent HQ San Francisco per sources (Denver move unconfirmed). Industry not stated in results")
r("Ammega",hq_country="Netherlands",country_conf="L",country_url="https://craft.co/ammega-group",
 revenue_usd_bn="1.03",revenue_fy="2024",revenue_conf="L",revenue_url="https://craft.co/ammega-group",
 lyric_industry="Discrete Manufacturing",lyric_sub_industry="Industrial & Heavy Equipment",industry_conf="M",industry_url="https://ammeraalbeltech.com/en/knowledge-center/about-us",
 note="Revenue EUR954m (Craft.co) at ~1.08 USD/EUR; Prospeo $265m disagrees. Conveyor/process belts maker; sub-industry is judgment")
rows=[];missing=[]
for x in inp:
    d=D.get(x['Name'])
    if d is None: missing.append(x['Name']);d={'note':'not found'}
    row={c:'' for c in cols};row['Id']=x['Id'];row['Name']=x['Name'];row.update(d);rows.append(row)
print("missing",missing,len(rows))
w=csv.DictWriter(open('/tmp/claude-0/s/669807506238/scratchpad/research_d9/r2b/out_3.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(rows)
print(sum(1 for r_ in rows if r_['revenue_usd_bn']),sum(1 for r_ in rows if r_['hq_country']),sum(1 for r_ in rows if r_['lyric_industry']),sum(1 for r_ in rows if r_['revenue_usd_bn'] and r_['hq_country'] and r_['lyric_industry']))
