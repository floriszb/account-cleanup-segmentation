# Loop 2: finding new ICP accounts with Clay (implementation spec)

Owner: Floris Bakker (RevOps) · Draft 23 Dec 2026 · Audience: RevOps, Clay (Benjamin Rapperport), Carol (Marketing)

## Goal
Every month, find companies that match our ICP and are **not yet in Salesforce**. Hand them to RevOps as a reviewed list, then create them in Salesforce so they appear in the TAM Explorer the next morning (strategy and tier are set by the existing formulas).

Success after the first run:
- 100–300 net-new candidate accounts with revenue ≥ $1B, each with domain, revenue + source, HQ country, Lyric industry pair and the reason it matched.
- Under 5% turn out to be duplicates of existing Salesforce accounts or units of an existing group.

## Scope (what "matches what we do" means)
Taken from the current TAM (4,985 Surround + Replace accounts in Salesforce, 23 Dec 2026).

| Filter | Value |
|---|---|
| Annual revenue | ≥ $1B (Swordfish and up). Whale ≥ $10B, Orca $5–10B, Swordfish $1–5B |
| Retail | Only ≥ $5B (below that it is No focus), except Distributors and Food Distribution |
| Excluded | Out of ICP: government, defence, education, healthcare providers, financial services, professional services, law, real estate, construction contractors |
| Ownership | Any except Government / Nonprofit |
| Regions | NA, EMEA, APAC, LATAM (no restriction; NA and EMEA first) |

**Industry priority** (where our focus accounts sit today, largest first). Search the first wave only in month 1.

| Wave | Lyric industry / sub-industry | Focus accounts today |
|---|---|---|
| 1 | Consumer Products / Food & Beverages | 465 |
| 1 | Consumer Products / Home & Personal Care & Beauty | 100 |
| 1 | Process Manufacturing / Food & Ingredients | 160 |
| 1 | Retail & Distribution / Distributors, Food Distribution | 352 |
| 1 | Retail & Distribution / Grocery, Hardlines, Fashion (≥ $5B only) | 275 |
| 2 | Discrete Manufacturing / Industrial & Heavy Equipment, Auto & Auto Suppliers | 833 |
| 2 | Process Manufacturing / Chemicals & Materials, Packaging & Paper, Metals & Mining, Cement & Building Materials | 708 |
| 2 | Pharma & Life Sciences / Pharmaceutical & Biotech, Medical Devices & Supply | 337 |
| 3 | Energy & Utilities, Logistics & 3PL, High-tech & Electronics, Telecommunications | rest |

Wave 1 follows the board memo: Consumer Products & Retail is the pod where our references sit.

## Build in Clay (day 1–2)

### Table A: "SFDC existing accounts" (de-duplication lookup)
- Source: a Salesforce export of **all** accounts (every Type, including Partner, Competitor and Investor), refreshed before each run.
- Columns: Salesforce Id, Account Name, Website, normalised domain, Parent Id, Parent Name, Type.
- Normalised domain = lower-case, no `www.`, no path. Keep a second column with the root domain (`kobelco.co.jp` → `kobelco`) to catch country sites.
- RevOps provides this file (the SOQL is at the end of this spec).

### Table B: "ICP discovery"
1. **Find companies**: Clay company search with filters per wave:
   - Industry: the LinkedIn industries that map to the wave (mapping table below).
   - Annual revenue ≥ $1B (≥ $5B for retail chains).
   - Employee count ≥ 1,000 as a cheap pre-filter.
   - Exclude the Out of ICP industries.
2. **Enrich** (only on rows that survive step 3, to save credits):
   - Company domain, LinkedIn URL, HQ country.
   - Annual revenue with year and source (prefer a reported figure from annual report or filings; otherwise an estimate, marked as Estimate).
   - Parent company and ownership type (Public, Privately held, Subsidiary, PE-backed, Cooperative).
   - Current planning / APS tool if found (Kinaxis, o9, Blue Yonder, SAP IBP, Anaplan, OMP, Oracle). This sets Surround vs Replace messaging; optional in month 1.
3. **De-duplicate** against Table A, before enrichment:
   - Exact match on normalised domain → drop (already in Salesforce).
   - Root-domain match or fuzzy name match (≥ 0.9) → flag "Possible duplicate: <Salesforce name, Id>". Do not drop; RevOps decides.
   - Parent is in Salesforce → flag "Unit of <parent>". Add only if the unit runs its own supply chain and is ≥ $1B on its own.
4. **Classify** with a Clay AI column:
   - Lyric industry and sub-industry, chosen **only** from the valid pairs in the appendix.
   - Tier from revenue.
   - A one-line "why it matches", for example "Peer of Wayfair, home furnishings e-commerce, $6.2B".
   - Confidence High, Medium or Low.

### Seeds for lookalikes (optional in month 1)
Use our customers as seeds for "similar companies". Examples: ExxonMobil, Wayfair, e.l.f. Cosmetics, Krispy Kreme, Niagara Bottling, Ingredion, Kuehne+Nagel, Smurfit Westrock, TreeHouse Foods, Sysco, Five Below, Petco.

Peers of a landed use case go first (the "industry wave"): oil & gas upstream, poultry processors, F&B shelf life.

## Hand-off and write-back (day 3)
Do not sync from Clay straight into Salesforce in month 1.

1. Export Table B to the review sheet `1axELnJomNqXtqBGp2Yb8mAlycsGbwyyiD_5t5Rq1P0I`, tab `New accounts <YYYY-MM>`. Columns:
   - Account Name, Website, HQ country.
   - Annual revenue (USD), Revenue year, Revenue source URL, Revenue type (Reported or Estimate).
   - Parent, Ownership type.
   - Lyric Industry, Lyric Sub-industry, Tier.
   - Why it matches, Confidence, Duplicate flag, APS tool.
2. RevOps reviews:
   - Approve or reject each row.
   - For each "Possible duplicate", choose: link to parent, merge, or skip.
3. Approved rows are created in Salesforce:
   - Fields: Type = Prospect, Website, BillingCountry, AnnualRevenue, Revenue_Data_Source__c, Lyric_Industry__c, Lyric_Sub_Industry__c, Account_Ownership_Type__c, ParentId.
   - Owner = Floris Bakker (unassigned) until routing (step 5).
   - Tier, Strategy, Region and TAM bucket fill themselves through the formulas.
4. Next morning: the accounts show in the TAM Explorer under "No active conversation yet", so Coverage counts them as accounts still to reach.
5. Routing:
   - New Swordfish (Replace) go to the growth strategists' outbound pool.
   - New Whales and Orcas go to Sean and the AE leads for assignment.

From month 2, if the duplicate rate stays under 5%, switch step 3 to Clay's Salesforce sync for rows marked Approved.

## Guardrails
- Never overwrite an existing Salesforce account from this loop. It only creates new ones.
- Revenue must be the entity's own figure, not its parent's. No source → Confidence Low and Revenue type Estimate.
- Never assign accounts to people who have left (Gunther Martin, Richie Estrella, Patrick Searles).
- Credit budget per run: search and de-duplication on everything, enrichment only on non-duplicates. Month 1 target: ≤ 1,000 enrich rows (wave 1).

## Timeline (one week)
| Day | Who | What |
|---|---|---|
| 1 | RevOps | Export all Salesforce accounts (Table A); share the ICP filters and valid industry pairs with Clay |
| 1–2 | Clay + RevOps | Build Table B for wave 1; test on 50 rows; check the duplicate matching against Table A |
| 3 | Clay | Full wave 1 run; export to the review sheet |
| 4 | RevOps | Review, approve, create in Salesforce (with rollback file) |
| 5 | RevOps + Carol | Check the new accounts in the TAM Explorer; agree routing and which campaigns target them |
| Monthly | RevOps | Re-run, adding waves 2 and 3 |

## Appendix A: SOQL for Table A
```
SELECT Id, Name, Website, Type, ParentId, Parent.Name, BillingCountry FROM Account ORDER BY Id
```
Paginate by Id in pages of 2,000, as the weekend check does.

## Appendix B: valid Lyric industry / sub-industry pairs
- Consumer Products: Consumer Electronics, Home & Personal Care & Beauty, Food & Beverages, Consumer Health, Home & Furnishings
- Retail & Distribution: Food Distribution, Hardlines & Home Improvement, Restaurants/QSR, Grocery & Food Retail, Fashion, Apparel & Footwear, E-commerce & Marketplace, Distributors
- Process Manufacturing: Packaging & Paper, Chemicals & Materials, Cement & Building Materials, Metals & Mining, Food & Ingredients
- Telecommunications: Wireline/Cable & Broadband, ISP / Internet Services, Wireless/Mobile Network
- Pharma & Life Sciences: Vaccines, Pharmaceutical & Biotech, Medical Devices & Supply
- Logistics & 3PL: Asset-Based Carriers, Parcel & Post, Freight Forwarding & 3PL
- Discrete Manufacturing: Professional & Industrial Tools, Contract & Outsourced Manufacturing, Industrial & Heavy Equipment, Aerospace & Defense, Auto & Auto Suppliers
- High-tech & Electronics: Data Center & AI Infrastructure, Technology & IT, Electronics Manufacturing, Semiconductors
- Energy & Utilities: Conventional Power & Utilities, Oil & Gas, Renewables

## Appendix C: starting map from LinkedIn industries to Lyric industries (wave 1)
| LinkedIn industry | Lyric industry / sub-industry |
|---|---|
| Food and Beverage Manufacturing; Beverage Manufacturing; Food and Beverage Services | Consumer Products / Food & Beverages |
| Personal Care Product Manufacturing; Cosmetics | Consumer Products / Home & Personal Care & Beauty |
| Dairy Product Manufacturing; Meat Products; Agriculture-related food processing | Process Manufacturing / Food & Ingredients |
| Wholesale; Wholesale Building Materials; Wholesale Food and Beverage | Retail & Distribution / Distributors or Food Distribution |
| Retail Groceries; Supermarkets | Retail & Distribution / Grocery & Food Retail (≥ $5B) |
| Retail Apparel and Fashion | Retail & Distribution / Fashion, Apparel & Footwear (≥ $5B) |
| Home Improvement; Retail Building Materials | Retail & Distribution / Hardlines & Home Improvement (≥ $5B) |

Clay's AI column decides the final pair. This map only sets the search filters. Check it against the first 50 rows.
