import csv
rows=list(csv.DictReader(open('in_3.csv')))
cols="Id,Name,is_unit,parent_name,parent_conf,parent_url,revenue_usd_bn,revenue_fy,revenue_conf,revenue_url,hq_country,country_conf,country_url,lyric_industry,lyric_sub_industry,industry_conf,industry_url,note".split(',')
S=lambda p,c,u:(p,c,u)
P={ # name: (parent,conf,url)
'Neenah':('Mativ Holdings','H','https://www.sec.gov/Archives/edgar/data/1000623/000100062324000009/matv-20231231.htm'),
'Fikes Wholesale':("Casey's General Stores",'M','https://www.cbinsights.com/company/fikes-wholesale'),
'Stena Bulk':('Stena AB','H','https://stena.com/app/uploads/2024/04/stena-ab-annual-report-2023.pdf'),
'Pepperidge Farm':("The Campbell's Company",'H','https://www.thecampbellscompany.com/resources/2024-annual-report'),
'Morton Salt':('Stone Canyon Industries Holdings','M','https://www.plunkettresearch.com/?p=1942630'),
'Rust-Oleum Corporation':('RPM International','H','https://www.rpminc.com/leading-brands/consumer-brands/'),
'HUBNER Photonics':('HUBNER GmbH & Co. KG (HUBNER Group)','M','https://www.laserfocusworld.com/hbner-photonics-a-division-of-hbner-gmbh-co-kg.html'),
'Hanson UK':('Heidelberg Materials','H','https://heidelbergmaterials.co.uk/en/about-us/history'),
'Marken':('UPS','M','https://www.logisticsmgmt.com/article/upss_acquisition_of_marken_is_made_official'),
'Kerry Indev Logistics Pvt':('Kerry Logistics Network (JV partner)','M','https://www.b2match.com/e/b2bitalyindiabusinessforum/participations/534697'),
'ARDEX Americas':('ARDEX GmbH (ARDEX Group)','M','https://en.wikipedia.org/wiki/Ardex_GmbH'),
'Putzmeister':('SANY Group','H','https://www.putzmeister.com/web/turk/sany-group'),
'Hyster':('Hyster-Yale, Inc.','H','https://prnewswire.com/news-releases/hyster-yale-materials-handling-announces-fourth-quarter-and-full-year-2023-results-302073353.html'),
'R.J. Reynolds Tobacco Company':('Reynolds American Inc. (BAT)','H','https://www.bat.com/ar/2023/documents/BAT_Financials_2023.pdf'),
'Nichiha':('Nichiha Corporation','H','https://edinetdb.jp/company/E02415/text?fy=2024'),
'Dover Fueling Solutions':('Dover Corporation','H','https://www.sec.gov/Archives/edgar/data/29905/000002990524000008/dov-20231231.htm'),
'Nissin Foods':('Nissin Foods Holdings','H','https://nissin.com/en_jp/ir/library/file/2024/4q_financial_statement.pdf'),
'Alon USA':('Delek US Holdings','H','https://ogj.com/articles/2017/07/delek-us-alon-usa-complete-merger.html'),
'Pier 1 Imports':('Retail Ecommerce Ventures (REV)','M','https://www.retailtouchpoints.com/news/pier-1-returns-as-revamped-ecommerce-retailer/73095'),
'Pipelife':('Wienerberger AG','M','https://EN.wikipedia.com/wiki/Wienerberger'),
'Keystone Automotive Operations':('LKQ Corporation','M','https://mergr.com/transaction/lkq-acquires-keystone-automotive-operations'),
'ChemTreat':('Veralto Corporation','H','https://www.sec.gov/Archives/edgar/data/1967680/000196768024000033/vlto-20231231.htm'),
'HEINEKEN Beverages (Distell)':('HEINEKEN N.V.','H','https://au.finance.yahoo.com/news/heineken-successfully-completes-acquisition-distell-060000745.html'),
'Otsuka America Pharmaceutical US':('Otsuka Holdings','M','https://www.otsuka.com/en/ir/library/pdf/annual/2026/03.pdf'),
'MSD Animal Health Netherlands':('Merck & Co. (MSD)','M',''),
'Carlisle Coatings & Waterproofing':('Carlisle Companies','H','https://www.sec.gov/Archives/edgar/data/790051/000079005124000058/csl-20231231.htm'),
'Chalmette Refining':('PBF Holding Co LLC (PBF Energy)','H','https://www.sec.gov/Archives/edgar/data/0001566011/000156601117000003/pbfholding-2016123110k.htm'),
'Wego International Floors':('Wego Chemical Group','M','https://www.floordaily.net/floorfocus/wego-international-floors-to-cease-operations'),
'H-E Parts International':('Hitachi Construction Machinery','H','https://www.hitachicm.com/global/en/solutions/mining-business/group-business/he-parts'),
'Telefónica USA':('Telefónica S.A.','M','https://www.telefonica.com/en/communication-room/press-room/telefonica-increases-revenues-to-e40652-million-and-meets-all-the-2023-financial-targets/'),
'Acument Global Technologies':('Fontana Gruppo','H','https://www.prnewswire.co.uk/news-releases/fontana-gruppo-worldwide-leading-player-in-fastener-solutions-acquires-acument-global-technologies-264033931.html'),
'Rieke Packaging Systems':('TriMas Corporation','H','https://www.businesswire.com/news/home/20240229195618/en'),
'QSC Audio Products':('Acuity Inc.','H','https://www.ocbj.com/technology/costa-mesa-av-firm-qsc-thrives-under-new-owners/'),
'Sealy':('Tempur Sealy International','H','https://sec.gov/Archives/edgar/data/1206264/000120626424000050/tpx-20231231.htm'),
'Clif Bar & Company':('Mondelez International','H','https://www.sec.gov/Archives/edgar/data/1103982/000110398223000009/a10k_coverxfinal.pdf'),
'Hollingshead Cement':('SRM Concrete (Smyrna Ready Mix)','M','https://smyrnareadymix.com/company/about-us'),
}
R={ # name: (rev, fy, conf, url, note)
'Stena Bulk':(0.77,'FY2023','H','https://stena.com/app/uploads/2024/04/stena-ab-annual-report-2023.pdf','Stena AB AR 2023 note 3: Shipping - Tanker revenue SEK 8,173m (tanker segment = Stena Bulk, excl. RoRo SEK 1,060m and Other shipping SEK 7,780m); converted at ~10.61 SEK/USD (2023 avg). Covers the tanker unit only; includes lease income from vessels.'),
'Nichiha':(0.194,'FY2024 (Mar-2024)','M','https://edinetdb.jp/company/E02415/text?fy=2024','Yuho FY3/2024 shows sales JPY 28,039m in the block following the subsidiary table where Nichiha USA, Inc. is flagged as >10% of group sales; block not explicitly labelled so attribution to Nichiha USA is inferred. Converted at ~144.6 JPY/USD. Unit only (US subsidiary; Canada via agent).'),
'Nissin Foods':(1.109,'FY2024 (Mar-2024)','H','https://nissin.com/en_jp/ir/library/file/2024/4q_financial_statement.pdf','Nissin Foods Holdings FY3/2024 Americas segment revenue JPY 160,338m (major countries US and Brazil), at ~144.6 JPY/USD. SEGMENT FIGURE: includes Brazil, Mexico etc., so it OVERSTATES Nissin Foods USA; not unit-only. US-only figure not found.'),
'MSD Animal Health Netherlands':(2.79,'FY2024','L','https://www.liza.nl/en/16028015/intervet-international','Aggregator (Liza) revenue of Intervet International B.V. (KvK 16028015, Boxmeer), EUR 2,581m FY2024 (EUR 2,323m FY2023), at ~1.082 USD/EUR. This legal entity is the Dutch HQ/manufacturing entity of MSD Animal Health and likely books global sales, so it is NOT a Netherlands-country figure; unverified aggregator data. Use with caution.'),
'Rieke Packaging Systems':(0.4636,'FY2023','H','https://www.businesswire.com/news/home/20240229195618/en','TriMas Packaging segment net sales USD 463.6m 2023 (segment table; column order inferred, quarters sum to this). SEGMENT FIGURE: includes Rieke plus Affaba & Ferrari, Taplast, Rapak, Plastic Srl, Aarts, Intertech, Omega; overstates Rieke alone.'),
'QSC Audio Products':(0.535,'FY2024','M','https://www.ocbj.com/technology/costa-mesa-av-firm-qsc-thrives-under-new-owners/','OC Business Journal: QSC reported USD 535m total sales for 2024 (pre-Acuity acquisition). Unit only. Acuity FY2025 (Aug) QSC contribution USD 428.6m is a partial year after Jan-2025 close, not used.'),
'Hanson UK':(1.369,'FY2023','H','https://heidelbergmaterials.co.uk/sites/default/files/2024-10/Hanson%20Quarry%20Products%20Europe%20Limited%20-%202023%20Annual%20Report%20including%20Section%20172%20Statement%20and%20Statement%20of%20Corporate%20Governance%20Arrangements.pdf','Hanson Quarry Products Europe Limited statutory annual report 2023: turnover GBP 1,100.884m (2022: GBP 984.5m), at ~1.244 USD/GBP. Main UK operating entity (aggregates, asphalt, ready-mix, cement); no consolidated UK total found, so may omit other UK entities. Figure taken from search snippet of the filing, PDF not opened.'),
}
blank={
'Neenah':'No Neenah-only figure. Mativ FY2023 net sales USD 2,026m (consolidated; ATM 1,610m / FBS 416m) are group/segment totals, not Neenah; left blank.',
'Fikes Wholesale':'No reliable figure (only Zippia ~USD 38m, implausible). Casey\'s acquired Fikes (CB Insights; closing Nov 2024).',
'Holt Cat':'Estimate sites conflict widely (USD 0.1bn to 1.7bn: Datanyze ~1.1bn, Growjo ~1.6bn, Zippia 0.1/0.6bn); no reliable figure. Holt Cat vs HOLT Group relationship unclear; parent not set.',
'Pepperidge Farm':'Not reported separately. Campbell\'s Snacks segment includes Goldfish, Snyder\'s, Kettle etc. so is not Pepperidge-only; left blank.',
'Morton Salt':'Not found. Plunkett (paywalled) lists parent Stone Canyon Industries. Compass Minerals figures are a different company.',
'Rust-Oleum Corporation':'Not reported separately; sits in RPM Consumer Group (about USD 2.5bn FY2023, includes DAP etc.); left blank.',
'HUBNER Photonics':'Only HUBNER Group sales published (~EUR 521m 2025); Photonics is smallest of three units (~100 staff). No unit figure.',
'Marken':'UPS does not break out Marken; left blank.',
'Kerry Indev Logistics Pvt':'No FY2024 figure found (MCA filings not opened).',
'ARDEX Americas':'No Americas figure; ARDEX Group >EUR 1bn (group total, not used).',
'Putzmeister':'Only SANY group (USD 10.4bn) data; Putzmeister America est. USD 0.1-0.5bn range from IncFact not used as a point value.',
'Hyster':'Hyster brand not reported separately. Hyster-Yale Americas segment ~USD 2.9bn (Hyster+Yale, includes Latin America) is not unit-level; left blank.',
'R.J. Reynolds Tobacco Company':'No RJRT-only figure. Reynolds American Inc. net sales USD 14,905m 2023 covers RJRT plus other subsidiaries; not used.',
'Waterlogic':'Aggregator shows Waterlogic Holdings Ltd (UK) GBP 128.7m 2023, a UK holding entity not the global business; not used. Parent unconfirmed.',
'Dover Fueling Solutions':'Not reported separately; Dover Clean Energy & Fueling segment (~USD 1.8bn, includes OPW, others) is broader; left blank.',
'Certas Energy':'Only turnover band ">GBP 54m" (Endole, year unclear); statutory accounts not read. Left blank.',
'Alon USA':'Merged into Delek US in July 2017; no separate figures.',
'Pier 1 Imports':'Last full-year sales USD 1.553bn FY2019 (pre-bankruptcy, outside 2023+ window). Now an online brand owned by REV; no recent figure.',
'Pipelife':'Wienerberger 2023 reports regional segments only; Piping Solutions not isolated in sources seen.',
'Keystone Automotive Operations':'Only Growjo estimate USD ~0.3bn (unreliable) and LKQ group figure; left blank.',
'ChemTreat':'Not reported separately; Veralto Water Quality segment (~USD 3bn; includes Hach, Trojan) is broader; left blank.',
'HEINEKEN Beverages (Distell)':'No standalone figure found; Heineken group EUR 36.4bn not used.',
'Otsuka America Pharmaceutical US':'No US/OAPI figure found; Otsuka group figures only.',
'Armour Transportation Systems':'Not in Transport Topics Top 100 For-Hire 2023; no figure found. No parent source.',
'Carlisle Coatings & Waterproofing':'CCW not reported; Carlisle CCM segment USD 3.25bn is far broader; left blank.',
'Chalmette Refining':'Only 2-month 2015 contribution (USD 643m) seen; PBF consolidated figures not unit-level.',
'Wego International Floors':'No figure found; subsidiary ceased operations in Sept 2023 (Floor Daily).',
'Buick/GMC':'GM does not report brand revenue; not searched (budget). No parent source seen.',
'WAMGROUP':'Consolidated group not found; ZoomInfo ~USD 570m estimate unreliable; official page shows 408 (unit and currency unstated) so not used.',
'H-E Parts International':'Hitachi CM reports only combined Specialized Parts & Service (with Bradken) JPY 145.2bn FY2026; not unit-only.',
'Telefónica USA':'Telefónica reports no US figure; group EUR 40.7bn not used.',
'Acument Global Technologies':'No Acument figure; Fontana group ~EUR 2bn is group total (not used).',
'Sealy':'Brand not reported separately by Tempur Sealy; left blank.',
'Clif Bar & Company':'Mondelez disclosed USD 361m net revenue for Aug-Dec 2022 (partial year, pre-2023), plus no later figure; not used.',
'Hollingshead Cement':'Bulk cement division of SRM Concrete; estimates range USD 0.1bn to 5.4bn (aggregators), unusable.',
'The Glidden':'Not searched (budget); PPG brand, no brand revenue expected. No parent source seen.',
'ARRK':'Search found no ARRK figures.',
'ARRK_':'',
}
blank['OPW Engineered Systems']='Not searched (budget). Likely part of Dover Clean Energy & Fueling; no unit figure.'
out=[];h=m=l=0
for r in rows:
    n=r['Name']
    p=P.get(n,('','',''))
    d={c:'' for c in cols}
    d.update(Id=r['Id'],Name=n,is_unit='Y',parent_name=p[0],parent_conf=p[1],parent_url=p[2])
    if n in R:
        v=R[n];d.update(revenue_usd_bn=v[0],revenue_fy=v[1],revenue_conf=v[2],revenue_url=v[3],note=v[4])
        if v[2]=='H':h+=1
        elif v[2]=='M':m+=1
        else:l+=1
    else:
        d['note']=blank.get(n,'No figure found.')
    out.append(d)
w=csv.DictWriter(open('out_3.csv','w',newline=''),fieldnames=cols);w.writeheader();w.writerows(out)
print(len(out),h,m,l)
