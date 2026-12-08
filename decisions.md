# Decisions log

| # | Decision | Answer (Floris, 4 Dec 2026) | What I did |
|---|---|---|---|
| D1 | Write despite Salesforce → HubSpot sync | Yes, Salesforce is the source of truth | — |
| D2 | Retail list (Grocery, Fashion, Hardlines, E-commerce, Restaurants/QSR; not Distributors or Food Distribution) | Confirmed | Used in `Strategy__c` and the waves |
| D3 | Wave 2 = Consumer Products only | Confirmed | — |
| D4 | Park Reyes Holdings, Arca Continental, Niagara Bottling and Pepsi Bottling Ventures | Yes | Parked, together with their children |
| D5 | Existing Solution Landscape rows confirmed? | Imports no, rows made by hand yes | 14 of 440 rows load as Confirmed: the ones not created in the 7 and 10 September bulk imports (`fieldbuild/data/sl_confirmed_load.csv`) |
| D6 | Modeling tools = Coupa/LlamaSoft, Optilogic, AIMMS, AnyLogic; create an AnyLogic record | Yes | `fieldbuild/data/competitor_load.csv` |
| D7 | Check 14 titles | As recommended | — |
| D8 | Load the country-format fixes | Yes | `phase3/d8_country_format/`: 1,993 loadable rows. The other 159 are on accounts with an open opp and wait for your OK. |
| D9 | Research the 2,274 bulk-estimate revenues | Yes | 1,566 prospects queued, Swordfish first. Retail under $5B and non-prospects are excluded by your rules. |
| D10 | Field spec | Approved | XML in `fieldbuild/`. One change: an `Archetype__c` helper field (see `fieldbuild/PREVIEW.md`). |
| D11 | 350 units without their own revenue | Use Clay, and check for garbage accounts | Clay run in progress (budget 2,000 credits) |
| D12 | Parents not in Salesforce | Put them in the list as proposals | 168 rows with `Action = Proposal: create parent` in `phase2/wave1_proposals.csv` |
| D13 | Pause HubSpot enrichment; check the sync direction | Yes, check first | Checked: sync is **one-way, Salesforce → HubSpot**. HubSpot enrichment does not reach Salesforce; Salesforce overwrites it on the next sync. A pause only keeps HubSpot tidy. |
| D14 | Martin Brower stays parked | Yes | — |
| D15 | Delete list | Propose one | `phase2/cleanup_delete_merge_proposals.csv` |
| D16 | Wrong-company records | Propose fixes | `phase2/wrong_company_fixes.csv` |
| W1 | Mark Apply rows in `phase2/wave1_proposals.csv` | Later, when the rest is done | — |
| D17 | Units carrying their group's revenue (e.g. Opel with Stellantis's) | A unit must not carry its parent's revenue, and clearing it is the worst option because the account then gets no tier | Unit-level research done for 571 units in 4 rounds. 220 now have a unit figure of their own, and 351 still publish none. Those 351 are marked `Needs unit estimate` with the current value kept. Options 1 and 2, as recommended (8 Dec). The headcount method failed: Clay counts LinkedIn members, and group revenue only comes as a range. So: 30 Clay-range Review rows (tab "Unit estimates (D17)"), and Revenue_Data_Source__c set to Estimate on 347 units (8 Dec). 3 units with an open opp and 1 already set to Estimate were left out. |
| D18 | Overnight direct write, 8 Dec | 1 yes (write steps 1-3 directly), 2 yes (Estimate marking), 3 yes (include the 159 open-opp country rows) | Done and verified; see `phase4/overnight_report_20261208.md`. |
