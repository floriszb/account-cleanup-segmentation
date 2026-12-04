# Field spec for approval (Phase 1, 4 Dec 2026)

Nothing here is built yet. Build order once approved: (1) create fields, (2) load data, (3) switch on the flow that sets `Is_Modeling_Tool__c` and `Tool_Name__c`.

Checked in the org on 4 Dec:
- `Solution_Landscape__c.Account__c` is **Master-Detail(Account)**, so native roll-up summaries work.
- Account has 7 roll-ups today. Adding 6 brings it to 13, well under the limit.
- None of the proposed API names exist yet.
- There are no flows, triggers or validation rules on `Solution_Landscape__c` today.

## Account

| Field | Type | Definition | Notes |
|---|---|---|---|
| `Strategy__c` | Formula (Text) | `IF(ISPICKVAL(Lyric_Industry__c,"Out of ICP"),"Out of scope", IF(AND(OR(ISPICKVAL(Lyric_Sub_Industry__c,"Grocery & Food Retail"),ISPICKVAL(Lyric_Sub_Industry__c,"Fashion, Apparel & Footwear"),ISPICKVAL(Lyric_Sub_Industry__c,"Hardlines & Home Improvement"),ISPICKVAL(Lyric_Sub_Industry__c,"E-commerce & Marketplace"),ISPICKVAL(Lyric_Sub_Industry__c,"Restaurants/QSR")), AnnualRevenue>0, AnnualRevenue<5000000000),"No focus", IF(OR(ISBLANK(AnnualRevenue),AnnualRevenue=0),"", IF(AnnualRevenue>=5000000000,"Surround", IF(AnnualRevenue>=1000000000,"Replace","None")))))` | Uses the same breakpoints as `Account_Tier__c`. Retail with **no** revenue gets blank, not "No focus". Retail list is pending your [CONFIRM] in section 12. |
| `Parent_Tier__c` | Formula (Text) | `Parent.Account_Tier__c` | Shows one level up only. A unit under a unit shows the middle account's tier. Two such chains exist today. |
| `Modeling_Use_Cases__c` | Roll-up COUNT of Solution Landscape | Filter: `Confirmed__c = TRUE` AND `Use_Case__c` in the Modeling list below | Works natively: checkbox and picklist are both allowed in roll-up filters. |
| `Planning_Use_Cases__c` | Roll-up COUNT of Solution Landscape | Filter: `Confirmed__c = TRUE` AND `Use_Case__c` in the Planning list below | Same. |
| `Has_LlamaSoft__c` | Roll-up COUNT (`LlamaSoft_Rows__c`, hidden) + Formula (Checkbox) `LlamaSoft_Rows__c > 0` | Filter: `Confirmed__c = TRUE` AND `Tool_Name__c = "Coupa (formerly LLamasoft)"` | **Changed from your spec:** a roll-up filter cannot use the `Competitor__c` lookup or a cross-object formula. So the flow also stamps the competitor name into a plain text field `Tool_Name__c`, and the roll-up filters on that. |
| `Has_Optilogic__c` | Same pattern (`Optilogic_Rows__c` + checkbox) | Filter: `Confirmed__c = TRUE` AND `Tool_Name__c = "Optilogic"` | Same. |
| `Next_Tool_Renewal__c` | Roll-up MIN of `Renewal_Date_if_known__c` | Filter: `Confirmed__c = TRUE` | Today **0 of 440** rows have a renewal date, so this stays blank until dates are loaded. MIN also returns dates in the past. To show only future renewals you need a scheduled flow or a report filter, because roll-ups cannot filter on TODAY(). |
| `Target_List_Reviewed__c` | Date | Set by hand or by the load when target lists are reviewed | No automation proposed. |

## Solution_Landscape__c

| Field | Type | Definition | Notes |
|---|---|---|---|
| `Source__c` | Picklist (restricted) | HubSpot flag (checked), Web research, Clay scan, Opportunity, Rep confirmed | |
| `Confirmed__c` | Checkbox, default FALSE | Only confirmed rows count in roll-ups | **Decision needed:** the 440 existing rows load as FALSE, so every roll-up starts at zero. Options: (a) mark existing rows Confirmed = TRUE with Source = "Rep confirmed", or (b) leave them FALSE and re-check them in the pilot. I recommend (b) for rows made by imports and (a) for rows a rep created by hand. |
| `Is_Modeling_Tool__c` | Checkbox, set by flow | TRUE when the competitor is a modeling tool | See the competitor definition below. |
| `Tool_Name__c` | Text(80), set by flow | Copy of `Competitor__r.Name` | Needed only for the Has_* roll-up filters. |

**Flow (switch on last):** a before-save record-triggered flow on `Solution_Landscape__c`, running on create and on update when `Competitor__c` changes. It sets `Tool_Name__c = Competitor__r.Name` and `Is_Modeling_Tool__c`.

**Which competitors count as a modeling tool.** `Competitor__c.Competitor_Domain__c = "Modeling"` tags 10 records today: Coupa (formerly LLamasoft), Optilogic, AIMMS, River Logic, FICO Xpress, Palantir, SAS, **Spreadsheet / Excel / Sheets** and **In-House Built**. Rule 10 names Coupa/LlamaSoft, Optilogic, AIMMS and AnyLogic. Using the domain field as-is would count Excel and in-house builds as modeling tools. Proposal: add a checkbox `Competitor__c.Counts_As_Modeling_Tool__c`, ticked for Coupa, Optilogic, AIMMS, AnyLogic, and River Logic and FICO Xpress only if you agree, and let the flow read that. **AnyLogic has no Competitor record**, so one needs to be created before any AnyLogic row can load.

## Picklist changes

- `Solution_Landscape__c.Use_Case__c`: add **Unknown**.
- `Account.Target_List__c`: add values. Today it has one value, "High Potential CPG sub-$1B" (171 accounts).

| Proposed value | Source list |
|---|---|
| Modeling outbound | Rule 10 (Whale/Orca prospects with a confirmed modeling tool) |
| Q3 Modeling Campaign | Campaign 701bV00001DyJ7rQAF (1,232 members, 231 accounts) |
| Modeling Audience 2026-09 | Google Sheet "Modeling Audience - Net of Exclusions ... 2026-09-17" |
| CPG Swordfish | CPG Swordfish list ([PATH] still to come) |
| LlamaSoft expiring | Sara's LlamaSoft expiring-accounts sheet ([PATH] still to come) |
| Wave: \<name\> | One per industry wave, once Sean names it |

Whether a campaign also needs a list tag is your call. The campaign already sits in Salesforce, so tagging it is optional.

## Use Case → archetype mapping (for review)

The archetype stays on the use case. There is no field on Account.

| Use Case | Proposed | Unsure? |
|---|---|---|
| Network Design & Optimization | Modeling | |
| Capacity Modeling & Run Strategy | Modeling | |
| Risk, Resilience & Scenario Analysis | Modeling | |
| Profitability to Serve | Modeling | |
| Tariff, Trade & Landed Cost Optimization | Modeling | |
| Transportation & Load Optimization | Modeling | check: could be execution |
| Warehouse Capacity & Peak / Labor Planning | Modeling | check: could be Planning |
| Marine & Vessel Optimization | Modeling | |
| Returns / Reverse Logistics | Modeling | check |
| Demand Planning | Planning | |
| Demand Sensing | Planning | |
| Supply Planning / DRP / MPS | Planning | |
| S&OP / Integrated Business Planning | Planning | |
| S&OE / Short-Term Planning | Planning | |
| Multi-Echelon Inventory Optimization (MEIO) | Planning | |
| Rough-cut capacity planning | Planning | |
| Allocation & Deployment Planning | Planning | |
| Order Promising | Planning | |
| Production Planning & Detailed Scheduling (PPDS) | Planning | |
| Supplier Collaboration | Planning | |
| End-to-End Composable Optimization | Frontier | check |
| Control Tower | Frontier | check: could be Planning |
| Predictions | Frontier | |
| Out-of-Stock Forensics | Frontier | |
| Commodity Hedging & Trading Optimization | Frontier | |
| Decision Automation / Orchestration | Frontier | |
| Unknown (new) | none | counts in neither roll-up |

## Hygiene check 14: proposed supply chain leadership titles

**Counted now:** the title contains "supply chain" and one of Chief, CSCO, SVP, VP, Vice President or Head. That gives CSCO, Chief Supply Chain Officer, SVP/VP Supply Chain and Head of Supply Chain.

**Proposed additions:**
- Chief Operating Officer at manufacturers
- VP/Head of Planning, S&OP or Supply Chain Planning
- VP Logistics or Distribution
- VP Network Strategy

**Proposed exclusion:** Directors. They are numerous: "Supply Chain Director" alone appears on 789 contacts.

**IT side:** CIO, Chief Information/Technology/Digital Officer, or "IT" or "Information Technology" in the title.
