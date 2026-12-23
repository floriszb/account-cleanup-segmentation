# Overnight run, 8 Dec 2026: what was written

Approved by Floris on 8 Dec: "1 yes, 2 yes, 3 yes". Every write was read back from Salesforce afterwards. **Result: 0 failures and 0 mismatches.**

## Backups (taken before the first write)
- **Repo:** `phase0/backup_20261208_account.csv` (10,395 accounts), `phase0/backup_20261208_solution_landscape.csv` (444 rows), `phase0/backup_20261208_competitor.csv` (80 rows).
- **Drive:** the same three files are in the folder "Account Cleanup backups 2026-12-08".
- **Undo:** `phase3/direct/rollback_20261208.csv` has one line per field written, with its old and new value. Steps are in `phase3/direct/ROLLBACK.md`.
- **Automation re-check before writing:** on Account, only the before-save website-domain flow and the LinkedIn company-ID validation rule. Nothing on Solution Landscape or Competitor. No triggers, emails or tasks.

## What was written
| Step | Object | Records | Sent | OK | Read-back |
|---|---|---|---|---|---|
| 1. Recommended "Apply" rows (High confidence, passed review) | Account | 153 (217 field changes: 88 parents, 50 revenues + source, 18 industries, 11 countries) | 153 | 153 | matches |
| 2. Country format (D8), including the 159 open-opp rows | Account | 2,147 | 2,147 | 2,147 | matches |
| Estimate marking (D17): Revenue_Data_Source__c = Estimate | Account | 347 units | 347 | 347 | matches |
| 3a. Solution Landscape: Tool name, archetype, modeling flag; Confirmed on the 14 rows made by hand | Solution_Landscape__c | 440 | 440 | 440 | matches |
| 3b. Competitors: Coupa, Optilogic and AIMMS ticked "Counts as modeling tool" | Competitor__c | 3 | 3 | 3 | API success |
| 3c. AnyLogic competitor created | Competitor__c | 1 (a02bV0000115bUWQAY) | 1 | 1 | API success |

**Not written, on purpose:**
- **Country:** 4 rows already got a country in step 1, and 1 account had changed since the proposal (it now reads United Kingdom).
- **Estimate marking:** 3 units with an open opp, and 1 that already said Estimate.
- **Solution Landscape:** 4 rows created today at 12:50 with Source "Opportunity" by another process were left as they were.

**Side effect:** Lactalis and Primal Kitchen show a new last-modified date because their Solution Landscape roll-ups recalculated. None of their fields changed.

## Effect on tier and strategy (15 accounts)
| Account | Tier | Strategy | Revenue (bn) |
|---|---|---|---|
| Hewlett Packard Enterprise | Swordfish → Whale | Replace → Surround | 3.60 → 34.30 |
| Vertiv | Swordfish → Whale | Replace → Surround | 4.90 → 10.20 |
| Siemens Mobility | Orca → Whale | Surround | 8.25 → 13.64 |
| Primo Water | Swordfish → Orca | Replace → Surround | 2.86 → 6.66 |
| Schwarz Produktion | Swordfish → Orca | Replace → Surround | 3.78 → 6.44 |
| Lineage Logistics | Whale → Orca | Surround | 10.00 → 5.36 |
| Würth Industrie Service | Orca → Plankton | Surround → None | 7.70 → 0.79 (was the group figure) |
| TekniPlex, MSN Group, 4imprint, Alliance Laundry, OQ Chemicals, Power Electronics, Boels | Plankton → Swordfish | None → Replace | each now 1.3 to 2.1 |
| McGraw Hill | Plankton → Swordfish | Out of scope (unchanged) | 0.25 → 2.10 |

The other step 1 revenue fixes changed the figure but kept the tier.

## Things to know
- **Modeling roll-ups:** Has_LlamaSoft and Has_Optilogic count only *confirmed* Solution Landscape rows. Today that is 1 account with LlamaSoft and 0 with Optilogic. The 426 imported rows count once someone confirms them.
- **Not built:** the Solution Landscape flow, which would stamp the tool name on new rows. It was planned as "built inactive". Tool name, archetype and modeling flag are filled on all 440 existing rows, but new rows will not get them until the flow exists. Building it is the next step, with your OK to activate.
- **HubSpot:** all these changes go to HubSpot through the one-way sync (D1).
- **Exelon's account** shows Parent Tier = Plankton, so its revenue in Salesforce is probably wrong. Worth a look.
- **Next step for D17:** 30 Clay-range proposals for units are in the sheet tab "Unit estimates (D17)", as Review rows. Some ranges look wrong, such as Resonac Graphite at 10B+.

## Your 5 "Apply" marks in the sheet (not written yet)
You marked Apply on 5 rows in "Review first". I kept them in the refreshed sheet (`phase3/direct/user_marks_20261208.json`) but did not write them: tonight's approval covered the recommended rows only. On 4 of the 5, "Apply" is ambiguous, because the recommendation is Reject with a reviewer value. Tell me which value you mean:
| Row | Account | Field | Proposed value | Reviewer value |
|---|---|---|---|---|
| W1-00001 | Opel | Revenue | 17.14bn (Opel Automobile GmbH, Medium) | the review was on the old value |
| W1-00072 | Fonterra | Revenue | 13.9bn (Wikipedia) | 15.3bn |
| W1-00173 | Cognizant Life Sciences Mfg | Country | United States | Ireland (current value; reviewer says keep) |
| W1-00221 | Salzgitter | Revenue | 11.32bn | 10.15bn |
| W1-00327 | INEOS Aromatics | Revenue | 0.15bn (one Belgian legal entity) | keep current value (reviewer) |

---
# Reviewer-OK block (approved 8 Dec, later the same night)

These are the "Review – reviewer OK" rows: Medium or Low confidence, where the independent reviewer found nothing wrong.
- **Snapshot before writing:** `phase0/backup_20261208b_reviewok_accounts.csv`.
- **Undo file:** `phase3/direct/rollback_reviewok_20261208.csv`.
- **Written:** 872 accounts and 1,620 field changes (428 revenues, 425 revenue sources, 297 parents, 207 industry/sub-industry pairs, 56 countries).
- **Read-back:** 0 mismatches.
- **Not written:**
  - 27 rows on accounts with an open opp. Your rule is proposals only, so they stay Review.
  - Pinnacle Foods' parent, because its current parent differs from what the proposal assumed.
  - 3 rows that were already correct.
- **What went wrong and was fixed:** one helper re-sent batch 20–220 instead of 420–620. The re-send had identical values, so nothing changed. My read-back caught the missing batch, and I then sent and verified 420–620.

**Effect:** 135 tier changes and 122 strategy changes.
- None → Replace: 28
- Replace → None: 27
- Surround → Replace: 25
- Surround → None: 13
- Surround → Out of scope: 8. These are industry corrections: UK Ministry of Defence, Priceline, ADP, Leidos, ALLDATA, VINCI Autoroutes, Cognizant LS Manufacturing.
- Replace → Surround: 8, for example Mabanaft 13.1bn, Booker 12.1bn, GROWMARK 10.9bn, White Cap, Textron Aviation.
- None → Surround: 3, for example Olam Agri 28.8bn, Wayne-Sanderson Farms, Sumitomo Heavy Industries.
The full list is in `phase3/direct/reviewok_strategy_changes.json`.

**Flow:** `Solution_Landscape_Stamp_Tool_Fields` is saved as an inactive draft (version 1, 301bV00001VoSxpQAF). Its definition is in `fieldbuild/20_Flow.Solution_Landscape_Stamp_Tool_Fields.json`. To turn it on, open it in Flow Builder and activate version 1.

**Data issue found:** the Nestlé parent account has a revenue of 9.8M, which is wrong, so the Parent Tier of its units is wrong too.

---
# Round 3 (8 Dec, later): your 5 marks, parent fixes, new parents, unit estimates

Every write had a rollback file made from the pre-write state and was checked by reading it back. **Result: 0 mismatches across all steps.**

| Step | Written | Read-back | Rollback file |
|---|---|---|---|
| Your 5 marks, using the reviewer value | Opel 17.14bn (re-researched unit figure; the reviewer gave no value), Fonterra 15.3bn, Salzgitter 10.15bn. Cognizant LS Manufacturing and INEOS Aromatics stay as they were, per the reviewer. | OK | `rollback_marks_20261208.csv` |
| Parent revenue fixes | 21 parents, e.g. Nestlé 107.8bn (was 9.8M), Exelon 24.3bn (was 24M), SLB 35.7bn, TDK 16.7bn, Bosch 102.9bn, JD.com 182bn, Louis Dreyfus 53.2bn, Koch 125bn (Low, Forbes). Magnum Ice Cream and Dow Chemical have open opps, so they are proposals only. | OK | `rollback_parentfix_20261208.csv` |
| New parent accounts | 176 created with name, website, HQ country, Lyric industry and sub-industry, and group revenue where published. Tiers: 71 Whale, 38 Orca, 31 Swordfish, 9 Plankton, 27 Unclassified (no published revenue). | OK | `rollback_links_20261208.csv` (the created Ids, if you want them deleted) |
| Units linked to a parent | 288: 217 to new parents, 71 to parents that already existed. 4 units with an open opp are proposals only. | OK | same file |
| Best unit-level revenue | 211 units: 32 Reported (the legal entity's own filing), 179 Estimate (segment share, headcount × revenue per employee, or third-party/Clay). Method and source for each are in `phase2/research_raw/r3/units_out_*.csv`. | OK | `rollback_unitest_20261208.csv` |

**Effect of the unit estimates:** 124 tier changes and 105 strategy changes.
- Surround → Replace: 28
- None → Replace: 26
- Surround → None: 19
- Replace → None: 16
- Replace → Surround: 7

**Not done, on purpose (your call):**
- **Owners skipped because they are private-equity funds:** 11, e.g. Sycamore Partners (Boots), Mubadala Capital, IFM, Balmoral, Stone Canyon, SALIC (Olam Agri). Their units have no parent link.
- **Defunct units to archive:** Netscape, The Source, Brake Parts (First Brands), plus about 60 units the research flagged as retired brands, internal cost centres or merged entities.
- **19 unit estimates left out for review:**
  - The estimate is about the size of the parent: Circle K, Spectrum, Sobeys, American Honda, Utility Warehouse.
  - The parent's own revenue is wrong: R.J. Reynolds under Reynolds American 4.8bn, Cabela's under Bass Pro 7M, Tropicana, Splenda.
  - Upper or lower bounds: MAC, Pepperidge Farm, Case IH, Uniphar Clinical, ASR Group.
  - Bad data: LIBERTY Steel (stale claim), Quadrant (wrong company behind the record), PQ Corporation (wrong parent: sold in 2021).
- **6 parents still need review:** Bass Pro, Tropicana, Fruit of the Loom, Heartland, ARDEX and Système U, plus U.S. DoD (a government body, no revenue).
- **Units still with no figure of their own:** about 140, mostly brands their parent does not report, or private companies. Their revenue is unchanged and marked Estimate.
- **Data issues found:**
  - Duplicate accounts: Comcast ×3, Tempur Sealy/Somnigroup, GE Appliances ×2, U.S. Steel ×2, Lippert ×2, ALDI SÜD and Casey's (encoding).
  - Wrong country: Royal Canin Japon (shows Canada), Goldwind, Blue Water Shipping.
  - Identity: Hitachi Construction Machinery is no longer Hitachi.

## Round 4 (2026-12-09): duplicate and defunct-unit merges
- **202 accounts merged** with native Salesforce merge (Apex run by Floris in Developer Console): 168 D15 duplicates + 34 defunct units / duplicates (set 2).
- Verified by read-back: all 202 are deleted with `MasterRecordId` = the planned surviving account (`phase3/direct/readback/merge_verified_20261209.json`). 0 mismatches.
- No contact was deleted since 2026-12-08 (queryAll on Contact: 0). The 115 tasks deleted in that window are all unlinked "[Meticulate]" email-sync tasks (no account), not merge-related.
- Empty fields on the surviving account (Website, Country, Revenue + source, Lyric Industry/Sub-Industry, Parent) were filled from the merged account before each merge. Redundant indirect contact relations were removed so the merge could run.
- The 8 "chained" set-2 rows turned out to be the same records as D15 losers and are already merged.
- **Not merged (40)**: see `phase3/merge/not_merged.csv`: 18 not defunct, 9 no successor in Salesforce, 6 junk records with no target (hold real contacts), 3 unverified (Terremark, Eni, BiFab), 3 ids not found, 1 kept by design (KIOXIA Holdings is the parent of KIOXIA).
- Renames you need to do by hand (Name is outside the fields I may write): Tempur Sealy → Somnigroup, Keurig Dr Pepper Emerging Brands → Keurig Dr Pepper, Kirkland Lake Gold → Agnico Eagle.
- Undo: merges can't be reversed by API. Deleted accounts sit in the Recycle Bin for 15 days; full pre-merge snapshots of every merged account and its children are in `phase0/merge_backup/`.

### Rename follow-ups written 2026-12-09 (approved by Floris)
- Tempur Sealy (→ Somnigroup): Website somnigroup.com, Revenue $7,476.5M FY2025 Reported, Other Email Domains ;tempursealy.com;. Tier now Orca, Strategy Surround.
- Mattress Firm: parent = Somnigroup (Tempur Sealy record).
- Kirkland Lake Gold (→ Agnico Eagle): Country Canada, Revenue Data Source Reported, LinkedIn agnico-eagle-mines (Medium).
- Keurig Dr Pepper Emerging Brands: Revenue Data Source Reported (has an open opp; user approved).
- Somnigroup LinkedIn: Needs research (still the tempur-pedic page).
- Rollback: phase3/direct/rollback_20261209_renames.csv. Names still to be changed by Floris.
- Later on 2026-12-09 (approved): renamed Tempur Sealy → Somnigroup, Keurig Dr Pepper Emerging Brands → Keurig Dr Pepper, Kirkland Lake Gold (KL) → Agnico Eagle; Somnigroup LinkedIn → linkedin.com/company/somnigroup (Medium, from Dealroom and Yespress listings). Verified by read-back.
- Shiseido (approved 2026-12-09): group record 001bV000018yIAAQA2 revenue $617M → $6.40B (FY2025 ¥970.0bn, Reported), website shiseido.com, other email domain ;sac.shiseido.com;. Shiseido Japan now child of it. Group is Orca / Surround. Cause of the miss: the group record was never queued for research, and Shiseido Japan was cut to its subsidiary revenue ($1.8B) in the reviewer-OK block. Rollback: phase3/direct/rollback_20261209_shiseido.csv.

## Group-scale revenue fixes (2026-12-09, approved)
35 accounts updated and verified by read-back (phase5/group_scale_proposals_20261209.csv, action=revenue). 6 had revenue stored in thousands (CVS, Cisco, Dollar General, Grainger, Whirlpool, Molson Coors); 29 had stale or unit-level revenue. Result: 15 now Whale, 13 Orca, 7 Swordfish. Source: Fortune 500/Global 500 2026, Food Engineering Top 100 2026, Forbes Global 2000 (Reported); Food Processing Top 100 2026 for private US food companies (Estimate). Rollback: phase3/direct/rollback_20261209_groupscale.csv.
Not applied yet (structural): AISIN GROUP record, Temu→PDD Holdings, Orkla Snacks→Orkla, Lactalis American Group→Lactalis, Sovos/Rao's→Campbell's, Del Monte (research).
- Scan of 611 accounts under $100M (2026-12-09): 88 flagged; the 15 High-confidence ones applied and verified (H-E-B, Indorama, Chipotle, Foot Locker, Walsh, Dongwon, Hanesbrands, MISUMI, Parts Town, Peloton, FS, Zepto, Dynamite, Jamieson, Camper). Rollback: phase3/direct/rollback_20261209_scan15.csv (old Revenue Data Source was blank on all 15). 19 Medium and 48 Low remain in phase5/scan_under100m_flags.csv.
- Create plan for $1B+ gaps: Chinese state-controlled firms excluded (50 SOEs + 8 state-controlled listed companies) per Floris.

## New accounts and parent links (2026-12-09, approved)
- 265 accounts created (phase5/create_plan_final.csv; Ids in phase5/created_final_ids.json), verified field-by-field by read-back (0 mismatches): 138 companies ≥$1B (NA/Europe and rest of world; China state-controlled, Russian and out-of-ICP excluded), 125 challenger brands/smaller CPG (acquired brands as children of their owner), plus PDD Holdings and Orkla as new parents. Tiers: 63 Whale, 14 Orca, 64 Swordfish, 17 Plankton, 107 Unclassified (no published revenue). Type left blank and owner = running user, per the rules.
- 22 existing accounts linked to their parent (phase5/link_plan_final.json), verified: Temu→PDD, Orkla Snacks→Orkla, 3 Lactalis units→Lactalis, Foot Locker→Dick's, Hanesbrands→Gildan, Salomon & Arc'teryx→Amer Sports, Nyrstar→Trafigura, Beko→Koç, Prime→Congo Brands, MARR→Cremonini, Alani Nu→Celsius, Olaplex→Henkel, Drunk Elephant→Shiseido, Dr. Squatch→Unilever, Nutrafol→Unilever USA, Charlotte Tilbury→Puig, Kate Farms→Danone North America, Sovos/Rao's→Campbell's, Hu→Mondelēz. Rollback: phase3/direct/rollback_20261209_links2.csv.
- Duplicate created: "Kerry Dairy Ireland" (001bV00001Vv5QpQAJ) and "Kinisla (formerly Kerry Dairy Ireland)" (001bV00001VvTMjQAN) are the same company; both empty. Awaiting Floris on removing one.
- Type = Prospect set on 441 accounts created 2026-12-08/09 (approved); verified: all 455 recent accounts now Type Prospect. Rollback: phase3/direct/rollback_20261209_type.csv. (Helper's phase6/type_resp_*.json were rebuilt from payload ids, not raw; verification is the SOQL count.)
- Enrichment of the 455 accounts created 2026-12-08/09 (approved): Ownership Type on 443, LinkedIn URL on 405, revenue on 134 (web first, else Clay bracket geometric midpoint, all marked Estimate unless company-reported). Verified by read-back, 0 mismatches. Now: LinkedIn 414/455, Ownership 454/455, Revenue 451/455. 6 LinkedIn matches withheld as doubtful (Nippon Steel, Noritz, Petroineos, Washington Companies, Shenghong, Barebells). Rollback: phase3/direct/rollback_20261209_enrich.csv.
- Target List "High Potential CPG sub-$1B" added to 81 independent challenger brands under $1B (38 owned brands skipped; they are reached via their parent). Verified count 81. Rollback: phase3/direct/rollback_20261209_targetlist.csv.
- Cleanup (2026-12-09, approved): Kerry Dairy Ireland duplicate deleted, kerrydairyireland.com added to Kinisla's Other Email Domains; Fulfil Nutrition re-parented Hershey → Ferrero (Ferrero owns Fulfil since 2022; Hershey owns only the North American brand, per Hershey 8-K 3-Dec-2026); TMC Group identified (real-estate holding, Out of ICP) instead of deleted. Sample accounts Acme / Global Media could not be deleted (sample Cases block it). Junk records with real contacts held. See phase3/direct/rollback_20261209_cleanup2.md.
- Junk cleanup (2026-12-09, approved option b): 16 contacts moved to their company accounts (Cisco, JLR, HP, Dow, Thermo Fisher, Hallmark Cards, Amazon, Dell, Fanatics, 7 to Salesforce) and 26 tasks re-pointed (11 → Dow, 15 → Salesforce); verified all 35 related tasks still exist. "Young Oil and Gas Professionals LinkedIn Group" renamed to LinkedIn and "Self" to University of Michigan (both Out of ICP) so their LinkedIn/UMich contacts stay. Deleted: contacts Julie Aho (gmail) and Tim Tan (internal), 6 sample Cases, accounts Acme (Sample), Global Media (Sample), salesforce.com (Sample), Student (3 student contacts), Test (internal contact + 3 internal calendar tasks). Plan/backup: phase3/direct/junk_cleanup_plan_20261209.json.
- LinkedIn second pass: 26 more pages written (High/Medium); recent accounts now 439/454 with LinkedIn. 14 left blank (only Low-confidence candidates). Rollback: phase3/direct/rollback_20261209_li2.csv.
- Weak revenue second pass: 83 weak figures re-researched; 20 improved and written (verified), 63 kept (nothing better found). Rollback: phase3/direct/rollback_20261209_weakrev.csv. Still doubtful: Congo Brands (2023 Prime retail), Barebells, Goodles, Lume, Open Farm, RGE, Madison Industries (too low), SRM Concrete (too high).
- AISIN (approved): 'AISIN GROUP' record turned into the group: website aisin.com, revenue 3.96B FY2025 Reported (Fortune Global 500), at-takaoka.co.jp kept as other email domain, Aisin Takaoka LinkedIn removed, Ownership Public; AISIN World Corp. of America linked as child (Subsidiary). Now Whale/Surround. Rollback: phase3/direct/rollback_20261209_aisin_delmonte.csv. Del Monte Foods: merge file phase3/merge/merge_delmonte.apex prepared (into Fresh Del Monte).
- Doubtful revenues (approved): Congo Brands $1.2B→$300M (Low), Vitamin Well $560M→$1.015B Reported (group incl. Barebells+NOCCO), Goodles $43M→$190M, Open Farm $30M→$290M, RGE $3.2B→$23.4B, Madison Industries $3.3B→$5B (lower bound), SRM Concrete $5.4B→$3.5B (Forbes). Target list: removed from Vitamin Well (now >$1B), added to Congo Brands (now <$1B). Lume and Barebells: nothing better. Rollback: phase3/direct/rollback_20261209_doubtful.csv.
- Del Monte merged into Fresh Del Monte by Floris (2026-12-09); verified: Del Monte IsDeleted, MasterRecordId = Fresh Del Monte, its 3 contacts now on Fresh Del Monte.
- Medium/Low scan flags (approved): 43 revenue updates written (sum checks out against plan, all 43 verified); 3 parents created (Roper Technologies $7.9B FY2025 Reported, DexKo Global no revenue, Greenworks (Jiangsu) ~$0.70B); 18 parent links (Media-Saturn→CECONOMY→JD.com, CSL Behring→CSL, xAI→SpaceX, Festival Foods→Schnucks, Morrison Express→SG Holdings, Greenworks→Greenworks (Jiangsu), GlobalTranz→WWEX, Chick-fil-A Supply→Chick-fil-A, M&M Food Market→Parkland, Holland America→Carnival, Homesense→TJX, Amphenol RF→Amphenol, Dexter Group & Dexter Axle→DexKo, DAT→Roper, Yamato Transport USA & Yamato Transport→Yamato Holdings), verified. Not linked: G-Star (WHP Global, brand owner), Tupperware (lender group). Unresolved: Samora, Miniso Mexico, Ya YA Foods, Erie Meats, Lamour, Butera Market, Tecma, Grupo Monge, Grupo de Tiendas Asociadas, Florida's Natural (2020 figure). Rollback: phase3/direct/rollback_20261209_flagsml.csv, rollback_20261209_links3.csv, ROLLBACK_creates_20261209.md.
- Unresolved revenues (approved): Grupo Monge $500M→$860M (Moody's Local CR, FY2023), Miniso Mexico $3.5M→$546M (Money Querétaro 2024, Low); Florida's Natural already $470M from the earlier batch. 7 still without a public figure (Tecma, GTA, Samora, Ya YA Foods, Erie Meats, Lamour, Butera Market). Rollback: phase3/direct/rollback_20261209_unresolved.csv.
- Review sheet refreshed 9 Dec: Cleanup (D15) column N 'Status 9 Dec'; new tabs Changes 9 Dec, New accounts 9 Dec (457), Revenue changes 9 Dec (259), Parent links 9 Dec (44), Open items; README updated. Earlier marks in Review first untouched.
- Blank Type on older accounts (approved): 76 set to Prospect, verified; 10 left blank for Floris (Alvarez & Marsal, Merkle, Tompkins Solutions, Relanto, The Adecco Group, H.I.G. Capital, Meta, The Walt Disney Company, Miralel, ARMADA Supply Chain Solutions). Rollback: phase3/direct/rollback_20261209_type_older.csv.
- Types (approved): Partner on Alvarez & Marsal, Merkle, Tompkins Solutions, Relanto; Investor on H.I.G. Capital. Meta and Disney left blank: 'Other' is not an active Type value. Pinnacle Foods moved under Conagra Brands; 'Conagara Brands' (empty duplicate) deleted. Native (P&G) website cloudnative-pg.io → nativecos.com. Verified. Rollback: phase3/direct/rollback_20261209_types_conagra.csv.
- Meta and The Walt Disney Company set to Type Prospect (approved), verified. Blank Type left on 3: The Adecco Group, Miralel, ARMADA Supply Chain Solutions.
- Meta Lyric Industry/Sub-Industry set to Out of ICP (approved); strategy now Out of scope.
- Review sheet refreshed again (9 Dec, later): Changes 9 Dec rows for older-account Types, Native website, Meta Out of ICP, Conagara deletion; Pinnacle Foods link added; Open items updated (7 revenues, 3 blank Types).
- Parent website on subsidiary records (approved 'fix'): Mobile Internet Service renamed Hyundai Mobis (South Korea, $43.0B FY2025 Reported); Motorola renamed Motorola Mobility under Lenovo; Safran Engineering Services website cleared. Verified. Delete of the empty copies EDF DÉMÁSZ, Daikin Open Innovation Lab, Eni Energies et Services was blocked pending explicit approval. HJ Heinz France SAS: merge file phase3/merge/merge_heinz.apex for Floris to run. Rollback: phase3/direct/rollback_20261209_parentweb.csv.
- Deleted (approved): EDF DÉMÁSZ, Daikin Open Innovation Lab Silicon Valley, Eni Energies et Services — empty copies of EDF, Daikin Industries, Eni. Verified IsDeleted (in Recycle Bin). Field backup in phase3/direct/rollback_20261209_parentweb.csv.
- HJ Heinz France SAS merged into Kraft Heinz by Floris; verified (IsDeleted, MasterRecordId Kraft Heinz; 66 kraftheinzcompany.com contacts on Kraft Heinz). Kraft Heinz Other Email Domains set to ;kraftheinzcompany.com;.
- Review sheet refreshed (9 Dec, final): Deleted 10, misnamed records fixed, websites corrected 3, Motorola Mobility link; Open items updated. Readiness check on Prospects (10,489): revenue 99%, Lyric industry 99%, country 99%, website 99.8%, LinkedIn 98%, ownership 98%; tier Unclassified 111; Surround/Replace 4,958; Out of ICP 202; Revenue Data Source labelled on 1,575 (rest unlabelled legacy).

## 9 Dec: TAM Explorer prototype (read-only)
- Published a private claude.ai page, "Lyric TAM Explorer": https://claude.ai/artifact/8EFNMdHRYzY2x9KZTjh7rW
- Data: snapshot of 10,540 accounts (Type Prospect, Customer or Former Customer) read from Salesforce at 12:19 UTC; firmographic fields only, no ARR or opportunity data. File: phase7/tam_app/data/accounts.json (built by scripts/build_tam_data.py).
- Live: "Refresh from Salesforce" re-reads all accounts through the viewer's own Salesforce connector (soqlQuery, keyset paging); a live count check shows when Salesforce differs from the data on screen. Nothing is written to Salesforce.
- Download: CSV of the filtered rows through the page's downloads capability.

## 9 Dec: research for TAM page follow-ups (proposals only, nothing written)
- Formulas read from Salesforce: Tier = revenue bands (<$1B Plankton, $1-5B Swordfish, $5-10B Orca, $10B+ Whale); Strategy blank when revenue blank/0; Region Unclassified when BillingCountry blank or unmapped (Palestine is not in the mapping).
- phase8/three_records_out.csv: Amazon UAE (parent Amazon, Subsidiary; $514B is Amazon FY2022 group sales), ExxonMobil (country US; open opps, proposal only), Foxconn (Taiwan, Public, ~$260B FY2025).
- phase8/gaps_out_1.csv, gaps_out_2.csv: 117 accounts; fixes 60 of 108 blank strategies and 74 of 82 Unclassified regions. TCCC units excluded (parked).
- phase8/ownership_proposals_20261209.csv: 720 top-level Whale/Orca "To be enriched"; 649 proposed, 71 need research (incl. 63 broken Wikipedia links). Wikipedia-sourced rows capped at Medium.
- Page: tier labels with revenue brackets, revenue bands aligned to tiers, Priority list (was Target list), Growth strategist column and filter, More filters (Country, Revenue source).

## 9 Dec: applied approved fixes (Floris: "1. Yes, 2, yes, 3 public, 4 yes")
- Plan: phase8/apply_plan_20261209.csv (1,395 field changes on 1,155 accounts). Rollback: phase3/direct/rollback_20261209_phase8.csv (old values from the 12:19 snapshot; no account changed between snapshot and write).
- A: three records (Amazon UAE parent Amazon, Subsidiary, $2.311B Estimate; ExxonMobil country United States, $332.238B Reported; Foxconn Taiwan, Public, $260B).
- B: 321 gap fixes (country, revenue + source, Lyric industry/sub, one website). TCCC units excluded (parked).
- C: 634 top-level ownership values (listed-but-majority-owned = Public, per decision 3; 11 switched from Subsidiary).
- D: 430 subsidiaries inherit parent ownership type (decision 4).
- Held back (open opportunities): 27 changes, phase8/held_back_20261209.csv.
- Result: 1,155 of 1,155 saved, no errors. Readback: "To be enriched" 6,204 -> 5,138; Region Unclassified 82 -> 11; Tier Unclassified 118 -> 68.

## 9 Dec: Strategy formula updated (approved "Yes, update the strategy formula")
- Tooling PATCH on CustomField 00NbV000004X59tUAC returned 204. New rule: Whale/Orca Surround, Swordfish Replace, everything else No focus. Rollback: phase9/ROLLBACK_strategy_formula.md. Readback of counts not yet done (paused by Floris).
- Strategy formula readback: No focus 5,520; no value outside Surround / Replace / No focus.

## 9 Dec: growth strategist and page round 3
- Patrick Searles removed as Growth Strategist on 235 accounts (230 + 5 found on readback). Rollback: phase3/direct/rollback_20261209_gs_patrick.csv. Readback: none left.
- Owner reassignment of Gunther Martin (45) and Richie Estrella (40) accounts to Floris Bakker: NOT done yet. Checked first: the first 26 accounts alone carry 1,644 contacts owned by Richie, and an Account owner change via the API may also move contacts owned by the old owner (Contact is a never-write object). 4 accounts have open opportunities (Weetabix Food, Century Snacks, 3M, TreeHouse Foods). Waiting for Floris's decision.
- Page republished: tiles = tiers then strategies (smaller); Strategy page from Sean's memo; Account Type label; owner Floris Bakker shown as "Not assigned"; revenue source = Reported / Estimate / Source not recorded / No revenue figure; ARR footer text removed; data refreshed 13:20 UTC.
- Owner reassignment via API refused (INSUFFICIENT_ACCESS: OwnerId read-only in Lightning layout for this connector); nothing written. Apex prepared for Floris to run: phase9/reassign_leavers.apex (85 accounts + their contacts owned by the leavers). Rollback: phase3/direct/rollback_20261209_owner_leavers.csv.
- Apex run by Floris, verified: accounts owned by Gunther/Richie 85 -> 0; sample of 6 now owned by Floris Bakker. Contacts owned by the leavers 3,664 -> 229 (the 229 sit on accounts outside the 85: 137 on other Floris-owned accounts, 85 on accounts of active reps, 7 with no account). Open opportunities owned by the leavers: 0.
- Prepared phase9/move_leaver_contacts_floris_accounts.apex: 137 contacts owned by Gunther or Richie on Floris-owned accounts -> Floris (count confirmed by SOQL before run). Rollback lines are printed to the debug log (ROLLBACK,<contactId>,<oldOwnerId>).
- Contact Apex run by Floris, verified: leaver-owned contacts on Floris accounts 137 -> 0; total leaver-owned contacts 229 -> 92 (85 on other reps' accounts + 7 with no account); 5 sampled contacts now owned by Floris Bakker.
- Prepared phase9/move_leaver_contacts_to_account_owner.apex: 85 leaver-owned contacts -> owner of their account (active reps; count confirmed by SOQL). Rollback lines in the debug log.
- Account-owner contact Apex run by Floris, verified: leaver-owned contacts 92 -> 7; all 7 remaining have no account.

## 9 Dec: research round 2 (industry / region / revenue gaps)
- 59 accounts researched (TCCC parked and 6 open-opp accounts excluded). Wrote High/Medium only: 19 accounts (13 revenues, 3 countries, 3 industries). Rollback: phase3/direct/rollback_20261209_gaps2.csv. Readback: tier Unclassified 68 -> 55, region Unclassified 11 -> 8, blank industry 5 -> 2.
- Not written: Low-confidence and not-found rows, absorbed/defunct companies, Transport UK revenue (stale since WMT returned to public ownership Feb 2026). List: phase9/open_items_gaps2.csv.
- Page dataset patched (owners + research values; tier/strategy recomputed with the Salesforce formulas) and republished.
- Region formula: Palestine added to EMEA (rollback phase9/ROLLBACK_region_formula.md); NBC now EMEA.
- Low-confidence revenues written (approved "2 yes"): Koch Enterprises, Fluke, Huvepharma, Griffin Greenhouse, Fender, Tribu, Sparrow XPL, DexKo. Not written: Cyncly (figure is ARR-based), FirstWave (website now a different company, currency unclear). Rollback: phase3/direct/rollback_20261209_gaps2_low.csv.
- Deleted (approved "delete probably if there is nothing on them"): SABMiller, The C. F. Sauer Company, Schwebel Baking Company, Peter Pan Seafood (no contacts, opps, cases, tasks, events, children, Solution Landscape rows or files). Backup: phase3/direct/ROLLBACK_delete_absorbed_20261209.md. Kept (records attached): Cervello (1 contact, 37 tasks), Wright Medical Group (3 contacts), DCP Midstream (1 contact).
- Last 7 leaver contacts (no account): API owner change refused; Apex prepared phase9/move_last7_leaver_contacts.apex.
- Readback: accounts in scope 10,536; tier Unclassified 43; region Unclassified 7. Page republished.
- Last-7 contact Apex run by Floris, verified: contacts owned by Gunther/Richie 7 -> 0; all 7 now Floris Bakker. Leaver clean-up complete (0 accounts, 0 open opps, 0 contacts, 0 growth-strategist assignments for Patrick Searles).

## 9 Dec: no-revenue accounts clean-up (approved "yes, go ahead with 1 to 3")
- Deleted 9 untouched no-revenue accounts (Avatar Natural Foods, Jasmine Vineyards, LUV, Oasis Date, Develey USA, FirstWave, Naturuel, Quinlan, Daily Harvest) after checking contacts/opps/cases/tasks/events/children/Solution Landscape/files. Backup: phase3/direct/ROLLBACK_delete_untouched_20261209.md.
- MEG and Sindra Group linked to Schwarz Produktion; Phillips 66 website dcpmidstream.com -> phillips66.com. Rollback: phase3/direct/rollback_20261209_parents_p66.csv.
- Merge Apex prepared for Floris: phase3/merge/merge_norev.apex (Dow Chemical->Dow, Hoonigan->Wheel Pros, Wright Medical->Stryker, DCP Midstream->Phillips 66, Cervello->Kearney).
- Merge Apex run by Floris, verified via queryAll: all 5 losers IsDeleted with the expected MasterRecordId (Dow Chemical->Dow, Hoonigan->Wheel Pros, Wright Medical->Stryker, DCP Midstream->Phillips 66, Cervello->Kearney). Survivors: Dow 217 contacts, 1 open opp, 2 child accounts; Wheel Pros 8 contacts, 1 open opp; Stryker 344 contacts; Phillips 66 119 contacts; Kearney 4 contacts. Tier Unclassified now 29.

## 9 Dec: best revenue estimates (approved "write the best estimates for all of them")
- Research: phase9/ranges_out.csv (low/high/best per account). Written 18 accounts: 11 private-company best estimates (Estimate), TCCC North America Operating Unit $19.586B (Reported, FY2025 10-K segment), coca-colacompany.com on all 6 TCCC units, 4 countries (US), websites Bionow/AGU/Pearlman Group. Not written: Daxium (no data), Enviveo (only "under $5M"), 5 TCCC internal functions (no own revenue; group revenue not copied). Rollback: phase3/direct/rollback_20261209_ranges.csv. Readback: tier Unclassified 29 -> 17, region Unclassified 7 -> 2.
- Written (approved "yes, do both"): DePuy Synthes $9.26B Reported (FY2025 J&J orthopaedics); Tribu Belgium + Consumer Products/Home & Furnishings (low-confidence match); Enviveo $2.5M Estimate (midpoint of under $5M). Rollback: phase3/direct/rollback_20261209_last3.csv. Research started on MEG, Sindra, Transport UK, Omni Retail Enterprises, Cyncly HQ (phase9/last5_in.csv).
- Final research written: MEG $644M (Reported, FY23/24 PHO G consolidated), Sindra Group $2.11B (Reported, FY23/24, holding of Schwarz Produktion food plants), Transport UK Group $1.10B (Estimate: FY24/25 £2.383bn less West Midlands Trains and Greater Anglia, both now publicly owned), Cyncly country United Kingdom. Omni Retail Enterprises left blank (no credible figure). Rollback: phase3/direct/rollback_20261209_last5.csv.
- Readback: 12 accounts without revenue (5 TCCC internal functions, 4 government bodies, Pharvaris $0, Daxium, Omni Retail Enterprises); 0 accounts with region Unclassified.
- Government budgets written as AnnualRevenue (approved "write the budget as annual revenue"): US DoD $839.2B (FY2026 base discretionary, CRS R48891, Reported); US Army $203.8B (FY2026 enacted, Reported); USMC LOGCOM $1.26B (Estimate: MCLB Albany economic impact, no LOGCOM budget exists); Danish MoD (FMI) $8.37B (FMI 2025 operating + equipment spend, DKK 55.3bn at 6.6137, Reported). Ownership set to Government on LOGCOM and FMI. Result: DoD and Army Whale/Surround, FMI Orca/Surround, LOGCOM Swordfish/No focus. Rollback: phase3/direct/rollback_20261209_gov_budgets.csv. Pharvaris already 0 (Reported).
- Coca-Cola function proxies researched (phase9/budgets_tccc_out.csv); not written, awaiting decision.
- Coca-Cola function proxies written as Estimate (approved "Write all five proxies as estimates"): CPS $28.29B (concentrate operations 59% of FY2025 net revenues), Customer Ops $19.59B (North America segment), Global Supply Chain $18.40B (consolidated COGS), GLS $9.44B (North America COGS), NPSG $7.23B (Coca-Cola Consolidated net sales, floor). All Whale/Orca, Surround; children of The Coca-Cola Company. Rollback: phase3/direct/rollback_20261209_tccc_proxies.csv.
- Readback: 3 accounts left without revenue (Pharvaris $0 by design, Daxium, Omni Retail Enterprises).

## 9 Dec evening: defence, review rows, no-Type accounts, older items
- Defence: U.S. Department of Defense and Danish MoD (FMI) set to Lyric Industry / Sub Industry Out of ICP (strategy now No focus). US Army left as is (open opportunity; Floris decided no).
- Review rows (Cleanup D15): 15 duplicate pairs merged by Floris with phase3/merge/merge_review.apex; verified all 15 losers deleted with the planned MasterRecordId and no contacts left on them. Backup: phase3/merge/ROLLBACK_merge_review_20261209.md.
- Parent links: Fluke Corporation -> Fortive, Leidos UK and Europe -> Leidos, Toyota North America -> Toyota Motor Corporation, Kellanova -> Mars (closed 11 Dec 2025), Thorne -> Procter & Gamble (closed 1 Oct 2026), Purely Elizabeth -> Ferrero (closed 1 Oct 2026), Impact Biomedicines -> Bristol Myers Squibb, Siemens Healthineers -> Siemens (~67%), Motherson SAS -> Samvardhana Motherson International.
- No-Type accounts (approved by Floris): ARMADA Supply Chain Solutions -> Prospect, Logistics & 3PL / Freight Forwarding & 3PL, United States, $6.0B Estimate (Axios / Pittsburgh Business Times), parent Armada Sunset Holdings. The Adecco Group -> Prospect, Out of ICP, Switzerland, EUR 23.082B FY2025 = $26.08B at 1.13 (Reported, adeccogroup.com). Miralel left: company not found; ask Jon Payne.
- Lenovo revenue $10B -> $83.075B FY25/26 Reported (investor.lenovo.com). Motorola Mobility source set to Estimate (Lenovo does not disclose smartphone revenue).
- Rollback: phase3/direct/rollback_20261209_evening.csv. All writes read back.
- LinkedIn URL set on 8 accounts (page name, website and HQ checked): Nippon Steel, Sumitomo Rubber, Goodai Global, Omni Retail (+ website omniretail.africa), Beijing Jianlong, HiteJinro, Dali Foods, Lotte Corporation. Not set (only subsidiary/brand pages): Noritz, Transgourmet, Shenghong, Boulder Canyon, PDD Holdings, Vinda.
- Open items tab rewritten (9 Dec evening).
- Created KCC Corporation (kccworld.co.kr, KRW 6.48T ~ $4.59B 2025, aggregator of filings), KBR (kbr.com, $7.786B 2025, KBR 8-K) and EQT (Investor, eqtgroup.com). Linked Momentive -> KCC, SGT -> KBR, First Student -> EQT.
- Teijin Automotive Technologies renamed CSP, website thecsp.com (Business Wire, 10 Jul 2025).
- Revenue: Toyota Motor Corporation $335.7B (JPY 50.684T, FY to Mar 2026, Toyota release); Leidos $17.174B (2025); Leidos UK and Europe $550M Estimate (Leidos Europe Ltd GBP 266M + Leidos Innovations UK GBP 168M, Companies House via Endole, at ~1.27).
- Netscape delete approved but held: it has one contact (John Pete); deleting the account would delete the contact, and contacts are not written by Claude.
- Kevin Kusiolek: Floris removes him.
- SGT merged into KBR by Floris (merge_sgt.apex); verified deleted with MasterRecordId = KBR, contact Barbara Wade now on KBR.
- Momentive revenue $6.5B -> $2.2B Estimate (silicones >45% of KCC ~$4.6B; Seoul Economic Daily 13 Sep 2026). Approved by Floris.

## 10 Dec: John Underwood's NA Whale review (group 1 and 2)
- Group 1 field fixes on 51 accounts (industry/sub-industry 32, websites 6, countries 7 incl. Lilly APAC->NA, names 2, parents 6). Rollback: phase3/direct/rollback_20261210_jw_group1.csv. All read back.
- Revenue on 26 accounts (batch A and C research; sources in phase10/). Rollback: phase3/direct/rollback_20261210_jw_revenue.csv. All read back.
- Merge script for 21 pairs: phase3/merge/merge_jw.apex; backup phase3/merge/ROLLBACK_merge_jw_20261210.md. Waiting for Floris to run it.
- Revenue batch B on 15 more accounts (ALDI USA ~$30B, Bosch North America $18.8B, Saint-Gobain NA ~$10.4B, Westinghouse ~$5.05B, Entergy Louisiana $5.73B, ITW Automotive $3.29B, Oldcastle $7.12B, SpartanNash $9.55B, WD $12.92B and others). Left: Safran Federal Systems, Lidl US, ADUSA, Retail Business Services (no figure).
- Blanked revenue on 15 accounts with no credible figure (now Unclassified); Mitsui & Co. country United States -> Japan (region APAC). Rollback: phase3/direct/rollback_20261210_jw_blank.csv. merge_jw.apex reported as run, but no merge happened and no Apex log exists for 10 Dec: to be re-run.
- merge_jw.apex re-run by Floris: all 21 losers deleted with the planned MasterRecordId, 0 contacts left on them. WD renamed Western Digital, website wdc.com (45 contacts).
- Group 4: Types left as Prospect (Frito-Lay, Gatorade, Quaker Oats, Imperial Oil, 3M). Closed companies: none deletable (all have contacts; Sears also a child account). Rite Aid, Payless, Sears Holdings, RelayHealth set to Out of ICP (Netscape already was); RelayHealth and Netscape revenue blanked (were McKesson's and Verizon's). Rollback: phase3/direct/rollback_20261210_jw_closed.csv. Group 3 (owners) parked by Floris.
- KDP website https://keurigdrpepper.com -> keurigdrpepper.com (approved despite open opp). Owner script for 3M and KDP to Sean Zonneveld: phase9/reassign_3m_kdp_to_sean.apex (accounts only).
- 3M and Keurig Dr Pepper now owned by Sean Zonneveld (verified after Floris ran reassign_3m_kdp_to_sean.apex).

## 10 Dec: weekend account check
- Rule script weekly_check/check.py and runbook weekly_check/RUNBOOK.md (proposals only). Test run on 10,575 accounts: 9,298 flags on 7,851 accounts, of which 5,364 are ownership-type enrichments.
- Scheduled tasks: "Weekend account check - Saturday run" (Sat 05:47 Amsterdam, trig_01N7UcRBP7MFHA7UvUb9ApDz) and "Weekend account check - Sunday Slack summary" (Sun 18:37 Amsterdam to #revops_team, trig_01TajoeHbwiAxW1hWQM9CP1t). Created without connectors: Floris to add Salesforce, Google Sheets and Slack in the claude.ai routines settings.
- BUG FOUND AND FIXED (10 Dec): scripts/merge_apex.py copied the loser's revenue over the survivor's when the survivor had no revenue source. In the JW merge this set Honeywell (37.44B) and Verizon (135.29B) to the losers' $10.0B estimates (Intermec, Terremark). Both restored (rollback_20261210_merge_revenue_fix.csv). Script now only fills revenue when the survivor has none. Checked all merge survivors' revenue history since 7 Dec: other changes were to comparable real figures (Pilot Company 19.6B -> 42.2B Reported kept).
- Weekend check research target set to 150 accounts per run (test run 10 Dec: ~$20, web-search budget ran out after ~140 accounts).

## 23 Dec 2026 - Weekend check 19 Dec: High/Medium proposals applied

Approved by Floris: apply High and Medium rows from tab "Weekly 2026-12-19"; merge KOBELCO and UNIVEG only.

- Written: 106 accounts, 200 proposal rows (revenue 61, revenue source 72, ownership type 54, parent 8, website 4, industry/sub 3, name 2). Composite PATCH, allOrNone false: 106/106 success; readback matches every field.
- Rollback: phase3/direct/rollback_20261223_weekly19.csv. Payload: phase3/direct/payload_20261223_weekly19.json.
- Parent revenue rows were applied to the parent accounts (ALDI SÜD, Colruyt Group, Evonik Industries, FUJIFILM Holdings, Coca-Cola Europacific Partners). KOBELCO's revenue went to Kobe Steel.
- Not applied: 32 Low rows. General Electric merge (15 contacts incl. GE HealthCare people and a Nestlé email; sort with Ajay first). Spectrum merge (already a child of Charter). Parents not in Salesforce: Nishi-Nippon Railroad (NNR), Tengelmann (OBI), AURELIUS (CSP), YM Inc. (Charlotte Russe). RESONAC -> AURELIUS (deal pending). Renames needing a decision: The Roof Center (a Beacon account already exists under QXO, likely merge), Sumitomo Rubber USA (dissolved), BradyPLUS (merged with Imperial Dade).
- Strategy moves after formula recalculation: Surround -> Replace 13 (Solvay, ZEISS Medical, Coca-Cola CCI, CC Beverages Africa, Solar Coca-Cola, Arvato, BayWa r.e., Coyote, Dr. Oetker, JBM, Leprino, NNR, Windstream IP); Surround -> No focus 1 (RESONAC Graphite); Replace -> No focus 1 (Crane Worldwide); No focus -> Surround 2 (Cumberland Farms, AUTO1).
- Merge Apex prepared for Floris to run: phase3/merge/merge_weekly19.apex (KOBELCO -> Kobe Steel, UNIVEG -> Greenyard). Proof in ROLLBACK_merge_weekly19_20261223.md.
- Seen while checking: Coca-Cola Europacific Partners is now a Whale but its industry is Discrete Manufacturing / Industrial & Heavy Equipment (should be Consumer Products / Food & Beverages). Companhia Fluminense (Coca-Cola) still carries $43.0B (The Coca-Cola Company's figure) and website cocacola.com while its new parent FEMSA is $13.0B.
- Follow-up (approved): Coca-Cola Europacific Partners industry set to Consumer Products / Food & Beverages (was Discrete Manufacturing / Industrial & Heavy Equipment; old value in rollback_20261223_weekly19.csv). Readback OK: Whale, Surround.
- Weekend agent: Saturday task now skips accounts researched in the last 4 weeks (except A7 and D6). RUNBOOK.md and saturday_task_prompt.txt updated; stored task prompt verified identical to the file.
- Merges run by Floris (23 Dec), verified with queryAll: KOBELCO deleted, MasterRecordId = Kobe Steel; UNIVEG deleted, MasterRecordId = Greenyard. Survivors kept their values: Kobe Steel $16.24B Reported, kobelco.com; Greenyard $5.77B Reported, no parent (no self-loop).
- Deleted (approved): Companhia Fluminense de Refrigerantes | Coca-Cola (with junk contact "nnn jjj") and Sumitomo Rubber USA (dissolved, nothing attached). queryAll confirms IsDeleted = true for both. Details in phase3/merge/ROLLBACK_merge_dec23b.md. merge_dec23b.apex now holds only BradyPLUS -> Imperial Dade.
- BradyPLUS -> Imperial Dade merge verified (Eric Cohen moved; Imperial Dade 7 contacts). Imperial Dade industry set to Retail & Distribution / Distributors (was Logistics & 3PL / Freight Forwarding & 3PL), approved.
- TAM Explorer updated: account data reloaded from Salesforce 23 Dec 11:48 UTC (10,498 accounts) and merged into the live page's data file. The page had been rebuilt on 22 Dec in another chat (territory plan, activity fields); its code and activity/territory fields (from 14 Dec) were kept, only firmographic fields replaced. Repo copy of phase7/tam_app synced to the live version.
- TAM Explorer: "Refresh from Salesforce" button removed (per Floris). The data snapshot is now rebuilt daily 07:23 Amsterdam (changed from Sunday on 23 Dec) by scheduled task trig_019dYoNfj4irMVaeFU6s8KAb using tam_snapshot/build.js (same logic as the former button; READ-ONLY on Salesforce; publishes only data/accounts.json and data/meta.json). Page reads its snapshot date from data/meta.json and says "refreshed weekly on Sunday". First full snapshot built and published 23 Dec 11:57 UTC (10,498 accounts, no fallbacks). The mcp capability was removed from the page's declaration (downloads kept).
- Daily snapshot test run (manual fire, 23 Dec 13:05 UTC) succeeded: 10,498 accounts, 20 queries, no fallbacks, page data version 1798031248-773e.
- Overview: "All accounts" and "No focus" tiles greyed out; new "Focus accounts" tile (Surround + Replace, 4,468) highlighted; strategy tiles on row 1, tiers on row 2. Leftover claude.use("mcp") call removed.
- TAM Explorer: "Guide me" tour added; snapshot time shown in US/EMEA/India time.
- Territory plan locked down (Floris, 23 Dec): plan data moved out of territory-plan.js into the page database (doc plan/v1, rule read/write = admin, i.e. Editors and owner only). Verified: view and interact levels get nothing; admin gets the full plan, identical to the original. Non-editors see "The territory plan is restricted". Floris to make Vicki, Moose, Sean, Ganesh, Sara, Liz and Carol Editors. Older page versions in the version history still contain the plan inside territory-plan.js.
