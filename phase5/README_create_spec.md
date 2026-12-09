# Spec for new-account create plans (phase5)

Output CSV columns (exactly):
key,Name,Website,BillingCountry,Lyric_Industry__c,Lyric_Sub_Industry__c,AnnualRevenue,Revenue_Data_Source__c,revenue_year,revenue_source_url,parent_sf_id,parent_create_key,ownership_note,confidence,include,exclude_reason

- key: lower-case short unique key.
- Website: bare domain (e.g. graza.co), verified to be the company's own site.
- BillingCountry: full English country name as used in Salesforce ("United States", "United Kingdom", "Germany", "South Korea", ...).
- AnnualRevenue: whole USD (not millions). Blank if no published figure. Convert non-USD at the average rate of that fiscal year and say the rate in ownership_note.
- Revenue_Data_Source__c: Reported (company filings/press release) or Estimate (credible press/list estimate). Blank if no revenue.
- Lyric_Industry__c / Lyric_Sub_Industry__c: must be one of the pairs below.
- parent_sf_id: Salesforce Id of the owning company when the owner is a strategic corporate owner holding >50% / consolidating, and that owner exists in phase5/accounts_index.csv. Private-equity / VC owners are NOT parents (put them in ownership_note).
- parent_create_key: if the strategic owner is not in Salesforce, add the owner as its own row in the same CSV and put its key here.
- confidence: High / Medium / Low.
- include: Y or N (N for out-of-ICP, defunct, duplicate of an existing account, sanctioned, etc.; say why in exclude_reason).

Lyric Industry -> Sub-Industry pairs:
Consumer Products: Food & Beverages | Consumer Health | Consumer Electronics | Home & Personal Care & Beauty | Home & Furnishings
Retail & Distribution: Grocery & Food Retail | Hardlines & Home Improvement | Fashion, Apparel & Footwear | Distributors | Food Distribution | E-commerce & Marketplace | Restaurants/QSR
Pharma & Life Sciences: Pharmaceutical & Biotech | Medical Devices & Supply | Vaccines
Process Manufacturing: Chemicals & Materials | Food & Ingredients | Packaging & Paper | Cement & Building Materials | Metals & Mining
Discrete Manufacturing: Industrial & Heavy Equipment | Auto & Auto Suppliers | Aerospace & Defense | Professional & Industrial Tools | Contract & Outsourced Manufacturing
High-tech & Electronics: Semiconductors | Technology & IT | Electronics Manufacturing | Data Center & AI Infrastructure
Logistics & 3PL: Freight Forwarding & 3PL | Parcel & Post | Asset-Based Carriers
Energy & Utilities: Oil & Gas | Renewables | Conventional Power & Utilities
Telecommunications: Wireless/Mobile Network | Wireline/Cable & Broadband | ISP / Internet Services
