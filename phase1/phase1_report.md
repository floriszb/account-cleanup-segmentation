# Phase 0 and Phase 1 report (read-only, 4 Dec 2026)

Nothing has been written to Salesforce, HubSpot or anywhere else. Everything below comes from read-only queries.

**STOP. Before Phase 2 I need your answers in section 7.**

## 1. Phase 0

**How I reach Salesforce.** Only through the Salesforce MCP connector in this session: SOQL plus Tooling API reads, running as you (System Administrator). There is no `sf` CLI and no sandbox. The connector can write, but I have not used it to write and won't without your approval. HubSpot is also connected; I only read McKesson's property history from it.

**Backup.** `phase0/backup_20261204.csv` holds all 10,378 accounts with every field we could touch, plus tier, region, TAM, owner and growth strategist. This file is the rollback source.

**What a write would trigger**

| Thing | What it does to our writes |
|---|---|
| Flow `Account_Normalize_Website_Domain` (before-save, Account) | Recomputes `Website_Domain_Normalized__c` on every Account save. Harmless, and it is the only record-triggered flow on Account. |
| Scheduled flow `Sync_Growth_Strategist_from_Account_Team` | Not fired by our writes. |
| Validation rule `Check_Company_Id_Value` | Only checks the LinkedIn company id. Our fields don't touch it. |
| Apex triggers | On FeedItem, Contact, an event and Opportunity only. None on Account or Solution Landscape. |
| Solution_Landscape__c | No flows, triggers or validation rules today. |
| **Salesforce → HubSpot sync** | **Live.** HubSpot property history for McKesson shows `annualrevenue`, `industry` and `name` "changed by the matching record in Salesforce that then synced to HubSpot". So every Account change we make (revenue, country, website, industry) **will sync to HubSpot**. HubSpot Data Enrichment also writes revenue, so the two systems can overwrite each other. |
| Packages | Slack, LID (Sales Navigator), lemlist, Sales Insights. I found no Account triggers from them. lemlist may read Account fields for campaigns. |

**D1 answered (4 Dec):** proceed. Salesforce is the source of truth, and changes are allowed to sync to HubSpot.

## 2. Counts against the 3 Dec baselines

| | 3 Dec | Today | |
|---|---|---|---|
| Accounts | 10,377 | 10,378 | ok |
| No revenue | 196 | 197 | ok |
| No Lyric Industry | 152 | 148 | ok |
| Out of ICP | 204 | 205 | ok |
| With a parent | 81 | 82 | ok |
| Retail prospects under $5B | 1,249 | 1,254 | ok |

Every gap is within a few records, so I did not stop.

**Prospects** (10,155): Whale 1,097, Orca 831, Swordfish 3,407, Plankton 4,710, no revenue 78.

**Waves** (prospects, Coca-Cola parked)

| Wave | Accounts |
|---|---|
| W1, ≥$5B | 1,923 |
| W2, Swordfish Consumer Products | 424 |
| W3, other Swordfish except retail | 2,491 |
| W4, Plankton and retail under $5B (report only) | 5,202 |
| Parked: Coca-Cola | 37 prospects (49 accounts of any type) |
| No revenue | 78 |

**Strategy today, using the proposed formula on current data:** Surround 1,857, Replace 2,884, None 3,873, No focus 1,254, Out of scope 178, blank 77.

**Missing on prospects:** revenue 78, country 47, website 17, Lyric Industry 51, industry or sub-industry 52 (the Wave 4 exception you expected). There are 0 invalid industry/sub pairs because the dependent picklist enforces them.

## 3. What is wrong (files)

**`phase1/phase1_findings.csv`** has 8,792 rows in the proposal column format.

| Action | Rows | Meaning |
|---|---|---|
| Apply (High) | 2,152 | Country code → full name only (US → United States). Prospects and open-opp accounts. The region formula reads both forms, so no tier, region or strategy changes. |
| Review | 312 | |
| Needs research | 245 | Mostly likely-children with no parent, and related accounts sharing one revenue figure (Ford / Ford Motor Company, LyondellBasell AMER/EMEA, Hitachi / Hitachi Vantara). |
| Duplicate | 416 | Listed only, never merged. |
| Hygiene: report | 5,619 | |
| Parked: Coca-Cola | 49 | |

**`phase1/wave1_desk_screen.csv`** has 869 rows from a screen of the 1,923 Wave 1 accounts not parked. The screen used general knowledge, **not sources**, so every row is Low and Review or Needs research. Its job is to point Phase 2 research at the right records.

| Flag | Accounts | Examples |
|---|---|---|
| Industry or sub-industry looks wrong | 232 (20 would change strategy) | Amazon on Grocery, Costco on Distributors, Owens Corning on Distributors, P&G on Industrial Equipment, Vodafone on Auto, ADP should be Out of ICP |
| Country looks wrong | 48 | Volkswagen US, Lilly JP, Lenovo US, Chanel GB, MediaTek US |
| Unit of a larger group, no parent set | 443 | Walmart Canada, Amazon UAE, Sikorsky, Lexus, Gatorade, Pampers |
| Revenue is group revenue, not the unit's | 146 | Walmart Canada 572.8B, Amazon UAE 514B, Opel 203B, INEOS Köln 183B |
| Any flag | 633 accounts | 13 have an open opp |

One more thing shows up: many Wave 1 revenues sit on round placeholder values (10.00B, 5–7B buckets). Separately, 2,274 accounts share exact revenue figures with unrelated companies (422 groups, e.g. Norbrook / Zoox / Calor Gas all at 543,142,000). That points to a bulk enrichment estimate, not real revenue, and it matters for tiering. The data source field doesn't say which load did it.

**Hierarchy:** 267 likely children with no parent (61 at ≥$5B); 480 names with a country or region suffix and no parent (109 at ≥$5B; my pattern is broader than your 84); 8 children whose revenue is ≥90% of the parent's (Georgia-Pacific 125B vs Koch; J&J Schaffhausen 94.9B); 2 parents that are themselves children.

**Country:** 2,222 non-standard values (US 1,451, GB 116, DE 103, …) and 66 where the website's country domain disagrees with the billing country.

**Duplicates:** 42 domain groups (84 accounts) and 163 name groups (332 accounts).

## 4. Hygiene checks 1–15

| # | Check | Count |
|---|---|---|
| 1–2 | Revenue, country, industry gaps; bad pairs | Section 2. 0 invalid pairs. |
| 3 | Empty Type | 94 |
| 3 | Prospect with a closed-won opp | 0 |
| 3 | Customer with no active MSSA | 18 (9 excluding Coca-Cola) |
| 3 | Partner, consultancy or competitor typed Prospect | 4 |
| 4 | Test records / all-caps names / no website (all types) | 4 / 174 / 70 |
| 5 | Same revenue, related accounts / unrelated (bulk estimate) | 57 / 2,274 |
| 6 | Inactive owner | 101 total; **86 on prospects ≥$1B** (Gunther Martin 50, Richie Estrella 45) |
| 6 | Patrick Searles still growth strategist | 238 accounts |
| 7 | Book size by owner | `phase1/book_size_by_owner.csv`. You own 9,111 prospects. |
| 8 | Whale/Orca with no activity ever and no opp | 1,152 |
| 9 | Target_List__c values in use | One: "High Potential CPG sub-$1B" (171 accounts) |
| 10 | Whale/Orca on no target list | All 1,923; 1,775 not in the Q3 Modeling campaign either (campaign = 231 accounts) |
| 11 | Solution Landscape | 440 rows on 344 accounts, 0 duplicates, **0 renewal dates**, 32 accounts with a modeling-tool row (Coupa/LlamaSoft 25) |
| 12 | Competitor mentioned but not in Solution Landscape | 94 accounts |
| 13 | Open opps: no competitor / no next step / close date in the past | 188 / 182 / 7 (of 284) |
| 14 | Open-opp accounts: no supply chain leader / no IT contact / neither | 49 / 69 / 33 |
| 15 | Whale/Orca prospects with zero contacts | 692 |

**Open opportunities:** 188 accounts. All have industry and sub-industry filled. 4 are Out of ICP (MJ Holding, Recology, Grant Thornton, Tiger Analytics) and 12 sit in the Coca-Cola universe. Any change on these will be Review only.

## 5. Coca-Cola universe (parked)

`phase1/coca_cola_universe.csv` lists 49 accounts: Coca-Cola names and domains, bottlers, fairlife, BodyArmor, Nigerian Bottling and their hierarchy. Each shows Type, owner, parent and revenue as they are today, with Action = Parked: Coca-Cola. They are left out of every proposed-change count.

**D4 answered (4 Dec): yes.** Reyes Holdings, Arca Continental, Niagara Bottling and Pepsi Bottling Ventures are now parked. Two Reyes children came in through the hierarchy rule: Reyes Beverage Group, and **Martin Brower** (a McDonald's distributor). Tell me if Martin Brower should come out.

## 6. Field spec

See `phase1/field_spec.md`. Nothing is built. Two things differ from your spec:
- **Has_LlamaSoft / Has_Optilogic.** A roll-up filter can't read the Competitor lookup. The flow therefore stamps a plain text `Tool_Name__c`, and the roll-up filters on that.
- **Modeling-tool definition.** The Competitor "Modeling" domain includes Excel and In-House Built. I propose a `Counts_As_Modeling_Tool__c` checkbox on Competitor instead. AnyLogic has no Competitor record yet.

## 7. Decisions I need

| | Decision | My recommendation |
|---|---|---|
| D1 | ~~HubSpot sync~~ | **Answered: proceed; Salesforce is the source of truth.** It is still worth pausing HubSpot enrichment of revenue and industry so it doesn't overwrite our values. |
| D2 | Retail sub-industry list (5 subs; Distributors and Food Distribution excluded) [CONFIRM] | As listed |
| D3 | Wave 2 = Consumer Products only [CONFIRM WITH SEAN] | |
| D4 | ~~Coca-Cola extra 4~~ | **Answered: yes** |
| D5 | Existing 440 Solution Landscape rows: Confirmed TRUE or FALSE? | FALSE for imported rows, TRUE for rep-made rows |
| D6 | Which competitors count as a modeling tool (River Logic, FICO Xpress?) and may I create an AnyLogic Competitor record? | Coupa, Optilogic, AIMMS, AnyLogic |
| D7 | Check 14 titles | Proposal in field_spec.md |
| D8 | The 2,157 country-format rows (Apply/High). Load them in Phase 3? | Yes, they are safe and don't change formulas |
| D9 | The 2,274 bulk-estimate revenues: research them or leave them? Most are below $5B. | Research only those that would cross a tier line in W1–W3 |
| D10 | Approve the field spec | |

## 8. Inputs still missing

- CPG Swordfish list
- Ashley's two cleanup files (test cases)
- LlamaSoft expiring list
- Vicki's Territory Review
- ICP page
- Sean's memo
- The "Modeling Audience - Net of Exclusions … 2026-09-17" Google Sheet (not fetched yet)

Phase 2 needs these to build the target-list proposals and to check against Ashley's test cases.

## Files

- `phase0/backup_20261204.csv`
- `phase1/phase1_findings.csv`, `phase1/wave1_desk_screen.csv` (+ `desk_screen_raw/`)
- `phase1/coca_cola_universe.csv`, `phase1/book_size_by_owner.csv`
- `phase1/counts.json`, `phase1/desk_screen_counts.json`
- `phase1/field_spec.md`
- `scripts/` (rerun with `python3 scripts/phase1_audit.py` then `python3 scripts/phase1_desk_screen.py`)

No ARR or contract values appear in any file.
