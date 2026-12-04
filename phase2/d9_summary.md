# D9: bulk-estimate revenues researched (4 Dec 2026)

**STOP. Nothing has been written to Salesforce.** To apply rows, set `Action = Apply` in `phase2/waveD9_proposals.csv`.

## Scope

D9 covers the **1,566 prospects** (Swordfish and Plankton) whose revenue matched unrelated companies to the dollar, a sign of a bulk estimate. Excluded:
- retail under $5B (your no-spend rule);
- non-prospects (report only);
- Whale and Orca accounts, which Wave 1 already covered.

The research took 9 rounds of web search with one search per company. No Clay credits were used. Every value has a source link. Raw output is in `phase2/research_raw/d9/`.

The same rules apply as in Wave 1:
- Country, industry and parent need a High or Medium source.
- A unit never gets its group's revenue, and a subsidiary never gets its parent's HQ country.
- A figure equal to the current Salesforce value is not counted as confirmation.
- Apply only on High confidence. Open opps and unclear identity go to Review.

## Results

Proposal rows exist for 1,216 accounts: Wave 2 has 91, Wave 3 has 376 and Wave 4 has 749.

| Field | Apply (High) | Review | Needs research / Proposal |
|---|---|---|---|
| AnnualRevenue (+ Revenue_Data_Source__c) | 84 | 410 | 360 units with group-only revenue |
| ParentId | 95 | 134 | 169 proposals to create a parent account (D12) |
| Lyric Industry / Sub-Industry | 25 | 72 | |
| BillingCountry | 12 | 27 | |
| Nothing usable found | | | 295 |

**136 strategy changes:**

| Change | Accounts |
|---|---|
| None → Replace (Plankton is really ≥ $1B) | 60 |
| Replace → None (Swordfish is really < $1B) | 41 |
| Replace → Surround (really ≥ $5B, e.g. HPE, Vertiv, Monster, Bath & Body Works) | 21 |
| None → Surround | 7 |
| → No focus (retail under $5B) | 5 |
| → Out of scope | 2 |

What this shows about the bulk estimate: about 1 in 10 of these accounts is in the wrong tier, in both directions. Many estimate-site figures simply repeat the bulk value; the research did not count those, so they confirm nothing.

## Fixes found along the way (all in the proposal file, Review)

- **Wrong country:** Freeport (US, not China), Keter (Israel), Belcorp (Peru), Zespri (New Zealand), Temsa (Turkey), Heineken Beverages (South Africa), Mabanaft (Germany), Pöppelmann (Germany) and others.
- **New owner:**
  - Ziply Fiber → BCE
  - Natures Way Foods → Taylor Farms
  - Aludyne NA → Linamar
  - Environmental Solutions Group → Terex
  - Medtronic Diabetes spun off as MiniMed
- **Defunct (for the cleanup list):** Pier 1 Imports, Central Grocers, Wego International Floors, Burntisland Fabrications, Lucent Bell Labs, Alon USA (now Delek), Northvolt (bankrupt).
- **Wrong company behind the record:**
  - hollister.com is Hollister Inc. (medical products), not the apparel brand.
  - "Lilly" with loxooncology.com
  - healthfirst.com
  - Cat's Whisker / whisker.com
- **Likely duplicates:** the two TDS Telecom records, and Werner / ProDriven Global Brands.
