# Id suffix -> dict
R = {}
def add(id_, **k): R[id_] = k
add("001bV000018xv8cQAA", rev=2.14, fy="FY2025 (calendar 2025)", rc="L", ru="https://ecdb.com/resources/sample-data/retailer/reliancedigital",
    parent="Reliance Retail (Reliance Industries)", pc="M", pu="https://www.ril.com/ar2024-25/retail.html",
    note="ECDB estimate: Reliance Digital e-commerce GMV US$2,138m in 2025 (US$1,920m 2024). Unit only but e-commerce only (online GMV, not total revenue; stores excluded) so total unit revenue likely higher. Reliance Retail segment total (~Rs 3.31 lakh crore) is the group figure and not used. Estimate site, low confidence.")
add("001bV000017G5rQQAS", parent="Migros Industrie (Migros Group)", pc="H", pu="https://report.migros.ch/2024/en/migros-industrie",
    note="No Micarna-only revenue found. Migros Industrie segment total is CHF 6,117m (2024), which matches the CRM figure and is the parent segment, so left blank. Micarna site says only 'largest meat producer in Switzerland by turnover'.")
add("001bV000015ZwEdQAK", rev=1.9, fy="FY2024", rc="L", ru="https://www.zippia.com/saks-fifth-avenue-careers-37435/revenue",
    parent="Saks Global", pc="M", pu="https://us.fashionnetwork.com/news/Saks-slashes-outlook-and-reports-sales-drop-on-inventory-issues%2C1774426.html",
    note="Zippia estimate of Saks Fifth Avenue annual revenue $1.9B (peak 2024); estimate site, unit-only banner but unaudited. Saks Global group (Saks, Neiman Marcus, Bergdorf, OFF 5TH) quarterly sales ~$1.6B not used. Saks Global filed Chapter 11 in 2026.")
add("001bV000018yJ3tQAE", rev=6.08, fy="FY2024 (Apr 2024-Mar 2025)", rc="H", ru="https://www2.jpx.co.jp/disc/81330/140120250428526420.pdf",
    note="Itochu Enex own consolidated IFRS revenue JPY 924,481m for FY ended 31 Mar 2025 (FY Mar-2024: 963,302m); converted at ~152 JPY/USD. Listed company's own reported revenue, unit only (its group includes subsidiaries).")
add("001bV000018yJ3aQAE", note="Clinique brand sales not published; Estee Lauder reports by category (skin care ~ $7bn) and region only. Only group/category figures found, so revenue left blank.",
    parent="The Estee Lauder Companies", pc="M", pu="https://www.happi.com/top-company-profile/estee-lauder/")
add("001bV000015aO1LQAU", rev=4.48, fy="FY2024", rc="H", ru="https://www.lobbyregister.bundestag.de/media/4c/7d/643839/BayWa-r-e-AG-Konzernabschluss-2024-Veroeffentlichungsversion.pdf",
    parent="BayWa AG", pc="H", pu="https://www.baywa.com/en/pressinformation/100725_baywa-ag_financial-_year_2024",
    note="BayWa r.e. AG consolidated statements 2024: Umsatzerloese EUR 4,144.1m (2023: 5,805.6m); converted at ~1.082 USD/EUR. Own group accounts, unit only (BayWa AG renewable energy segment EUR 4.1bn matches).")
add("001bV000015ZwFKQA0", rev=7.54, fy="FY2024", rc="M", ru="https://www.sec.gov/Archives/edgar/data/929008/000092900825000002/wcc-4q2024earnings.htm",
    parent="WESCO International", pc="H", pu="https://investors.wesco.com/news-releases/news-release-details/wesco-international-reports-fourth-quarter-and-full-year-2024",
    note="WESCO Communications & Security Solutions (CSS) segment net sales $7,537.0m FY2024 ($7,152.2m 2023). Closest WESCO segment to the Anixter business, but it is a segment and not Anixter-only (WESCO does not report Anixter separately); treat as approximate. WESCO group total $21.8bn not used.")
add("001bV000018yJ2zQAE", parent="Stellantis (Pro One division)", pc="M", pu="https://www.stellantis.com/en/news/press-releases/2024/february/stellantis-pro-one-delivers-outstanding-results-in-2023-energizing-drive-for-global-commercial-vehicles-leadership",
    note="No Fiat Professional France revenue found. Only Stellantis group / Pro One division figures (Pro One >EUR 60bn in 2023), not used. FCA France accounts exist on Pappers but could not be opened and that entity covers more than Fiat Professional.")
add("001bV000017GdC9QAK", parent="Vistra Corp.", pc="H", pu="https://investor.vistracorp.com/2025-02-27-Vistra-Reports-Fourth-Quarter-and-Full-Year-2024-Results",
    note="Luminant is Vistra's Texas generation operations. Vistra 2024 release gives only consolidated revenue ($17.2bn, group, not used) and Texas segment Adj. EBITDA; Texas segment revenue not retrieved (SEC 10-K not accessible). Revenue left blank.")
add("001bV000018xo23QAA", rev=6.10, fy="FY2024", rc="M", ru="https://syngenta.com/sites/default/files/2025-03/Financial%20Report%202024.pdf",
    parent="Syngenta Group", pc="H", pu="https://www.syngentagroup.com/newsroom/2025/fyr-2024",
    note="Syngenta AG Financial Report 2024: Latin America region sales = Crop Protection $5,237m + Seeds $864m = $6,101m (~36% of $16,981m). Regional figure covers all Latin America (Brazil plus Argentina etc.), so it overstates the Brazil entity, which is a subset; Brazil-only figure not published. Treat as upper bound.")
add("001bV000015aNzJQAU", parent="APA Corporation", pc="H", pu="https://sec.gov/Archives/edgar/data/6769/000178403124000009/apa-20240331.htm",
    note="Apache Corporation is a wholly owned subsidiary of APA Corp and files its own 10-K, but the FY2024 10-K could not be opened (investor site 403, no XBRL revenue). Revenue left blank; do not use APA group total.")
add("001bV000018yOwvQAE", rev=11.06, fy="FY2024", rc="M", ru="https://stockanalysis.com/quote/hkg/6690/financials/metrics",
    parent="Haier Smart Home", pc="H", pu="https://www.haier.com/global/press-events/news/20260402_288863.shtml",
    note="Haier Smart Home 'America' segment revenue RMB 79.53bn FY2024 (stockanalysis, from filings), converted at ~7.19 CNY/USD. Closest available figure to GE Appliances but regional segment (includes Canada/Mexico/other Haier brands in the Americas), not unit-only; GE Appliances alone not reported. Treat as approximate and likely overstated.")
add("001bV000018xo1QQAQ", parent="Johnson Controls", pc="M", pu="https://johnsoncontrols.com/media-center/news/press-releases/2024/11/06/johnson-controls-reports-q4-and-fy24-results",
    note="York International is a legacy Johnson Controls HVAC brand. No York-only revenue found; JCI reports Residential & Light Commercial HVAC (sold to Bosch) as discontinued ops but the figure was not retrieved. JCI group total $27.4bn not used. Revenue left blank.")
add("001bV000015aRBUQA2", rev=9.76, fy="FY2024", rc="H", ru="https://www.businesswire.com/news/home/20250227314530/en/Beacon-Reports-Record-Fourth-Quarter-and-Full-Year-Net-Sales-Strong-Net-Income-and-Highest-Adjusted-EBITDA-in-History",
    note="Beacon Roofing Supply own reported FY2024 net sales $9.76bn (+7.1%). Unit only, as reported before the QXO takeover; CRM figure of 5.23 appears out of date. Company filed as standalone listed company.")
add("001bV000018xo0yQAA", rev=0.433, fy="FY2024 (Oct 2023-Sep 2024)", rc="M", ru="https://www.sec.gov/Archives/edgar/data/63296/000006329624000094/matw-20240930.htm",
    parent="Matthews International Corporation", pc="H", pu="https://www.sec.gov/Archives/edgar/data/63296/000006329624000094/matw-20240930.htm",
    note="Matthews Industrial Technologies segment sales $433.2m FY2024 ($505.8m FY2023). Segment includes product identification (marking), warehouse automation and energy storage, so it is an upper bound for Matthews Marking Systems; marking alone not disclosed. Group total not used.")
