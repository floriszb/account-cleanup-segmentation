from rows_a import add
add("001bV000015aO0EQAU", parent="Bass Pro Shops", pc="M", pu="https://www.wikipedia.com/wiki/Cabelas",
    note="No 2023+ Cabela's-only revenue found; Cabela's no longer reports separately since Bass Pro acquired it in 2017 (last figures ~$4bn for 2015/2017, too old). Revenue left blank.")
add("001bV000015aO0nQAE", parent="Danaher", pc="H", pu="https://investors.danaher.com/2025-01-29-Danaher-Reports-Fourth-Quarter-and-Full-Year-2024-Results",
    note="Beckman Coulter revenue not reported separately; Danaher discloses only Diagnostics segment (multiple brands) and group ($23.9bn). Revenue left blank.")
add("001bV000018yGyqQAE", parent="The Estee Lauder Companies", pc="M", pu="https://www.sec.gov/Archives/edgar/data/0001001250/000100125026000017/fy2026q3exhibit991.htm",
    note="Origins brand sales not disclosed; Estee Lauder reports by category and region only. Revenue left blank.")
add("001bV000017GdH7QAK", parent="MillerKnoll", pc="M", pu="https://www.sec.gov/Archives/edgar/data/66382/000006638225000069/mlkn-20250531.htm",
    note="Herman Miller brand sales not reported separately; MillerKnoll FY2025 North America Contract segment $1.97bn mixes Herman Miller, Knoll and others and is not a unit figure, and the group total ($3.7bn) matches the CRM figure. Revenue left blank.")
add("001bV000015aOEUQA2", parent="Knauf", pc="M", pu="https://www.floortrendsmag.com/articles/104778-knauf-completes-acquisition-of-usg-corporation",
    note="USG is a Knauf subsidiary (acquired 2019) and no longer files; no 2023+ USG revenue found (last public figure $3.3bn in 2018). Revenue left blank.")
add("001bV000015ZxAtQAK", rev=9.99, fy="FY2024", rc="M", ru="https://www.volvogroup.com/content/dam/volvo-group/markets/master/news/2025/jan/4977976-volvo-group---report-on-the-fourth-quarter-and-the-full-year-2024.pdf",
    parent="Volvo Group (AB Volvo)", pc="H", pu="https://www.volvogroup.com/en/news-and-media/news/2025/jan/volvo-group--the-fourth-quarter-and-full-year-2024.html",
    note="Volvo Group Trucks segment net sales in North America SEK 105,546m FY2024 (SEK 107,975m 2023), converted at ~10.57 SEK/USD. Region figure covers all Volvo Group truck brands sold in North America (includes Mack), so it overstates Volvo Trucks North America; treat as upper bound. Group total not used.")
add("001bV000018yIzAQAU", parent="Asahi Kasei", pc="M", pu="https://www.asahi-kasei.com/company/about",
    note="No Asahi Kasei America revenue found; only Asahi Kasei group (JPY 3,037.3bn FY2024), not used. Revenue left blank.")
add("001bV000017GdVFQA0", rev=0.0545, fy="FY2024", rc="L", ru="https://www.largestcompanies.com/company/Wavin-14337/closing-figures-and-key-ratios?currency=SEK",
    parent="Orbia", pc="M", pu="https://en.wikipedia.org/wiki/Wavin",
    note="largestcompanies.com (Nordic registry data aggregator) lists Wavin (SEK) turnover SEK 575.7m in 2024 (SEK 638.2m 2023); converted at ~10.57 SEK/USD. Page does not state the country explicitly (assumed Swedish entity), so low confidence. Unit only; CRM figure of 2.80 is the Wavin/Orbia group.")
add("001bV000018yIw4QAE", parent="SOPREMA Group", pc="H", pu="https://www.soprema.us/en/about-soprema",
    note="No SOPREMA US revenue found. Only Soprema Group total (about EUR 5.1bn 2024) available, not used. Revenue left blank.")
add("001bV000018yIvqQAE", parent="Revvity", pc="H", pu="https://www.euroimmun.us/about/",
    note="EUROIMMUN US revenue not published; Revvity reports Diagnostics segment ($1,356m 2024) which includes more than EUROIMMUN. Revenue left blank.")
add("001bV000018yIuzQAE", note="Chicopee revenue not found. Berry Global's Health, Hygiene & Specialties segment (FY2024 net sales $2,537m) was spun off in Nov 2024 but sources did not confirm Chicopee's place or share in it and the segment is multi-brand, so left blank.",
    parent="Berry Global (Health, Hygiene & Specialties, now spun off)", pc="L", pu="https://www.nonwovens-industry.com/contents/view_breaking-news/2024-11-19/berrys-sales-increase/")
add("001bV000018yIubQAE", parent="Toyota Tsusho Corporation", pc="M", pu="https://www.toyota-tsusho.com/english/press/detail/250428_006573.html",
    note="No Toyota Tsusho America revenue or Americas segment figure found; only parent group results. Revenue left blank.")
add("001bV000018xiR0QAI", rev=2.4, fy="FY2025", rc="L", ru="https://www.rocketreach.co/answers/what-is-the-annual-revenue-of-ingram-barge-company_b5c66f8ff42e0c8f",
    parent="Ingram Industries", pc="M", pu="https://en.wikipedia.org/wiki/Ingram_Barge_Company",
    note="RocketReach estimate: Ingram Barge Company annual revenue about $2.4bn (2025); private company, no primary disclosure. Other estimate sites conflict (Zippia $0.38bn for Ingram Barge; Ingram Industries $2.1bn to $9.4bn). Low confidence.")
add("001bV000017GUAeQAO", parent="Caterpillar Inc.", pc="H", pu="https://sdbj.com/manufacturing/solar-turbines-changes-manufacturing-rd/",
    note="Caterpillar does not disclose Solar Turbines revenue (listed as undisclosed); only Energy & Transportation segment (far larger, mixed) available. Revenue left blank.")
add("001bV000018yIu3QAE", rev=4.33, fy="FY2023", rc="M", ru="https://www.carrier.com/commercial/de/de/news/news-article/carrier-announces-portfolio-transformation-to-create-global-leader-in-intelligent-climate-and-energy-solutions.html",
    parent="Carrier Global", pc="H", pu="https://www.carrier.com/us/en/news/corporate/2024/carriercompletes-acquisition-of-viessmann-climate-solutions/",
    note="Carrier's announcement gives Viessmann Climate Solutions expected 2023 sales of about EUR 4bn (EBITDA ~EUR 0.7bn); converted at ~1.08 USD/EUR. Unit only (the Climate Solutions segment, which is the unit). Approximate/projected figure; German press cites Viessmann Group consolidated 2023 revenue EUR 4.41bn (heating EUR 3.85bn). No 2024 figure found since Carrier does not break it out.")
add("001bV000018yItbQAE", parent="Aurea (Mike Jatania consortium), previously Aurelius", pc="M", pu="https://www.retail-insight-network.com/news/the-body-shop-aurea-group/",
    note="No reliable 2023/2024 revenue found for The Body Shop. Only an undated UK turnover of GBP 163m reported by RetailDetail (year not stated), so not used. Revenue left blank; check Companies House accounts.")
add("001bV000018yIt2QAE", parent="Stellantis", pc="H", pu="https://www.stellantis.com/fr/actualite/communiques-de-presse/2024/fevrier/resultats-de-l-annee-2023",
    note="No Citroen brand or Automobiles Citroen SA revenue found for 2023+. Only Stellantis group figures (EUR 189.5bn 2023), not used. Revenue left blank.")
add("001bV000017GUC3QAO", parent="CRH", pc="H", pu="https://www.crh.com/wp-content/uploads/2025/09/crh-2024-full-year-results-announcement-1_493940.pdf",
    note="Oldcastle APG sits in CRH Americas Building Solutions (2024 total revenues $7,059m), which also includes other businesses (e.g. building envelope), so it is not a unit figure and is far larger than the APG business. Revenue left blank.")
add("001bV000018yIraQAE", rev=0.033, fy="FY2024", rc="L", ru="https://www.zippia.com/noritz-america-careers-48772/revenue",
    parent="Noritz Corporation (Japan)", pc="M", pu="https://stockanalysis.com/quote/tyo/5943/financials/",
    note="Zippia estimate: Noritz America annual revenue $33.0M (peak year given as 2024). Estimate site, unaudited, likely understated. Unit only. Parent Noritz Corp revenue about JPY 202bn not used.")
add("001bV000018xV95QAE", rev=1.19, fy="FY2025", rc="H", ru="https://www.freudenberg.com/en/technologies/pioneering-portfolio/freudenberg-flow-technologies",
    parent="Freudenberg Group", pc="H", pu="https://www.freudenberg.com/en/technologies/pioneering-portfolio/freudenberg-flow-technologies",
    note="Freudenberg Flow Technologies business group sales EUR 1,050.1m as of December 2025 (company website; page does not say whether fiscal year); converted at ~1.13 USD/EUR. Business group (EagleBurgmann etc.), unit only. Freudenberg Group total EUR 11.9bn not used.")
add("001bV000018xV8kQAE", parent="Balmoral Funds LLC (acquired Aug 2025, now Rangen)", pc="M", pu="https://www.petfoodindustry.com/news-newsletters/pet-food-news/news/15753916/wilburellis-nutrition-acquired-by-equity-firm-will-operate-as-rangen",
    note="Only an undated trade-press figure of 'over $500 million' annual sales for Wilbur-Ellis Nutrition (pre-sale); not confirmed 2023+, so left blank. Wilbur-Ellis group (>$3bn) not used.")
add("001bV000018xV87QAE", parent="Nippon Yusen Kabushiki Kaisha (NYK Line)", pc="H", pu="https://pay.company-information.service.gov.uk/company/03452566",
    note="NYK Group Europe Ltd (UK, 03452566) is the likely entity but its accounts could not be read. Only NYK Line group (about $16bn) available, not used. Revenue left blank.")
add("001bV000018xV7xQAE", parent="PACCAR", pc="H", pu="https://www.businesswire.com/news/home/20250128168864/en/PACCAR-Achieves-Strong-Annual-Revenues-and-Net-Income",
    note="PACCAR does not report Kenworth separately; only Truck, Parts and Other segment ($31.6bn 2024) shared with Peterbilt and DAF. Revenue left blank.")
add("001bV000015aFnwQAE", rev=2.69, fy="FY2025 (Apr 2025-Mar 2026)", rc="M", ru="https://www.asahi-kasei.com/content/dam/asahi-kasei/us/en/ir/library/financial-briefing/pdf/2603supplement.pdf",
    parent="Asahi Kasei", pc="H", pu="https://www.asahi-kasei.com/company/business/zoll",
    note="Asahi Kasei Critical Care segment net sales JPY 404.2bn FY2025 (JPY 370.7bn FY2024), converted at ~150 JPY/USD. Critical Care is the ZOLL business unit per Asahi Kasei; segment figure, assumed to be essentially ZOLL, not separately confirmed as ZOLL-only.")
add("001bV000015aRBtQAM", parent="Veralto", pc="H", pu="https://en.wikipedia.org/wiki/Veralto",
    note="Hach is a brand in Veralto's Water Quality segment ($3.3bn FY2025; $3.0bn 2023) which also includes ChemTreat and Trojan Technologies; no Hach-only figure. Revenue left blank.")
add("001bV000018yIjwQAE", rev=0.615, fy="FY2024 (Oct 2023-Sep 2024)", rc="M", ru="https://www.itreseller.ch/Artikel/102334/Media_Markt_mit_Umsatzminus_in_der_Schweiz.html",
    parent="Ceconomy (MediaMarktSaturn)", pc="H", pu="https://mediamarktsaturn.com/sites/default/files/2025-02/CECONOMY_Sustainability%20report_FY%202023_24.pdf",
    note="Trade press (itreseller.ch): Media Markt Switzerland revenue EUR 568m (prior year EUR 575m), converted at ~1.08 USD/EUR. CRM billing country says Spain but website is mediamarkt.ch, so this is the Swiss entity; if the account is the Spanish entity this figure is wrong. Not cross-checked against the Ceconomy annual report and looks low versus CRM figure.")
add("001bV000018yHmZQAU", parent="ANDRITZ Group", pc="H", pu="https://www.andritz.com/newsroom-en/metals/2025-03-13-schuler-andritz-group",
    note="Schuler is part of ANDRITZ Metals (Metals Forming). ANDRITZ Metals segment revenue EUR 1,811.2m 2024 also includes Metals Processing, so not a unit figure. Revenue left blank.")
add("001bV000015aO7XQAU", parent="ProDriven Global (per company site)", pc="L", pu="https://www.wernerco.com/ca/company",
    note="Private company; only conflicting undated estimates (Owler $25-100M, ZoomInfo $1bn, Clodura $3.29bn likely mixed with Werner Enterprises). No reliable 2023+ figure, so left blank.")
add("001bV000018yIitQAE", parent="Mitsubishi Chemical Group (Mitsubishi Chemical Advanced Materials)", pc="M", pu="https://www.compressortech2.com/news/quadrant-now-mitsubishi-chemical-advanced-materials/8004541.article",
    note="Quadrant (engineering plastics) is now Mitsubishi Chemical Advanced Materials; no unit revenue found. Group figure not used. Revenue left blank.")
add("001bV000018yIh5QAE", parent="Lactalis", pc="H", pu="https://www.lactalis.com/en/le-groupe-lactalis/the-lactalis-group-in-figures",
    note="No Galbani-only revenue for 2023+. Only Lactalis group (EUR 30.3bn 2024), Lactalis Italia (>EUR 2.9bn, undated) and an old Galbani figure (EUR 1.3bn at acquisition). Revenue left blank.")
