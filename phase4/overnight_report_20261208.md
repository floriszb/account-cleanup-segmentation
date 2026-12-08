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
