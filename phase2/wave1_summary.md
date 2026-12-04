# Wave 1 proposals: complete research (4 Dec 2026)

**STOP. Nothing has been written to Salesforce.** To apply rows, set `Action = Apply` on the rows you approve in `phase2/wave1_proposals.csv` and send it back. Phase 3 then builds Data Loader files and a rollback file from those rows only.

## What was researched

The research covered 850 Wave 1 prospects (≥$5B, Coca-Cola parked): the ones the desk screen flagged, plus those whose revenue is a shared bulk estimate or a round-billion placeholder. It ran in five rounds of web search, about 900 searches in total, with **no Clay credits used**. Every value has a source link.

Only **41 accounts have nothing sourced** (5 of them junk). These are mostly odd or ambiguous records, such as "DSC", "Hershey Business Systems", "Jumbo Amsterdam Zakelijk" and "Faurecia Interior Pilot".

## Rules (`scripts/phase2_wave.py`)

- **Sources**
  - A revenue value needs a source link.
  - A country, industry or parent needs a source link **and** High or Medium confidence.
  - Values the agents filled from memory were dropped.
- **Revenue**
  - Proposed only when it differs from Salesforce by more than 10%.
  - Group revenue is never put on a unit. Where only group revenue exists, the row is Needs research. Unit figures described as a group total were caught and dropped, for example Spectrum (= Charter) and SFR (= Altice France).
- **Parent:** proposed only if the parent already exists as a Salesforce account. No accounts are created.
- **Apply only for High confidence.** These always go to Review instead:
  - accounts with an open opp;
  - records whose website points to another company;
  - rows where the agent said a link was guessed or needs checking;
  - currency-converted revenue within 15% of a tier line, because conversion rates are approximate.
- Revenue_Data_Source__c is set to `Reported` for a High or Medium source and `Estimate` for a Low one.

## Proposal file: `phase2/wave1_proposals.csv` (1,284 rows, 444 accounts with a change)

| Field | Apply (High) | Review | Needs research |
|---|---|---|---|
| AnnualRevenue (+ Revenue_Data_Source__c) | 54 | 109 | 350 (unit with only group revenue published) |
| ParentId | 84 | 111 | 187 (parent has no account in Salesforce) |
| Lyric Industry / Sub-Industry | 28 | 116 | |
| BillingCountry | 15 | 26 | |
| Nothing found | | | 41 |

11 accounts with an open opp have a proposal; all of them are Review.

**72 tier changes, and 46 of these change strategy. Every one moves away from Surround:**

| Strategy change | Accounts | Examples |
|---|---|---|
| Surround → Replace | 19 | Trimble 3.6B, Toro 4.5B, Giti Tire 3.1B (High); Posti, Panasonic (India unit), Sonepar Deutschland, Lactalis Iberia, GKN Aerospace |
| Surround → None (below $1B) | 14 | Mostly units carrying group revenue: Ford India 0.6B (High), Baxter Belgium, DENSO Europe, Weetabix, Mecca Australia |
| Surround → Out of scope | 8 | ADP, Leidos, Priceline, UK Ministry of Defence, ÖBB passenger rail, VINCI Autoroutes, ALLDATA, Cognizant Life Sciences |
| Surround → No focus (retail under $5B) | 5 | Pottery Barn, Best Buy Canada, Harris Teeter, King Soopers, Rawlings |

So about 46 of the 1,923 Wave 1 accounts are probably not Whale or Orca. Most are units whose CRM revenue was their group's.

**350 units need their own revenue.** These units publish no figure of their own. Options:
- (a) keep the current value and let the parent link carry the tier (see `Parent_Tier__c`);
- (b) clear revenue so the account shows as Unclassified;
- (c) use Clay estimates.

I recommend (a) for now. Clearing revenue syncs blanks to HubSpot.

**187 parents are not in Salesforce,** for example Berkshire Hathaway, Sinochem and Roark Capital. Creating parent accounts would be a separate decision.

**Records to look at by hand** (all Review):
- Website or name points to another company: Cleveland-Cliffs / arcelormittal.com, Phillips 66 / dcpmidstream.com, "Mobile Internet Service" (= Hyundai Mobis), the two "Philips" records, "United Technologies" ×2 (now RTX), Momentive.
- Possible duplicates: Collins Aerospace ×2, bpostgroup / Bpost, GE Appliances ×2, KIOXIA / KIOXIA Holdings, Burlington ×2.
- Junk: "Test", "Student", "Self", "Recipes", a LinkedIn group.
- Defunct or renamed: Alcatel-Lucent, Nash Finch, Dr Pepper Snapple, Sanderson Farms, Tata Steel Europe, The Source.

Raw research (every round, with notes) is in `phase2/research_raw/`.
