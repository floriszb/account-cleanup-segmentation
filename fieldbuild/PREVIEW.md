# Field build preview (needs your OK before anything is created)

Production org, Metadata API, one field at a time. After each create I read the field back to confirm it exists, because the API can report an error even when the write succeeded.

**Build order:**
1. Create the fields (this list).
2. Load the data.
3. Switch on the flow.

**New fields have no field-level security.** New fields are hidden from users until access is granted. I propose one permission set, *Account Segmentation Fields*: read for everyone, edit only for `Source__c`, `Confirmed__c` and `Target_List_Reviewed__c`. You assign it.

## 1. Fields

| # | Action | Field | Type | Definition |
|---|---|---|---|---|
| 1 | create | `Solution_Landscape__c.Source__c` | Picklist | Where this tool fact came from. Drives trust in the roll-ups. |
| 2 | create | `Solution_Landscape__c.Confirmed__c` | Checkbox | Only confirmed rows count in the Account roll-ups (modeling/planning use cases, Has LlamaSoft/Optilogic, next  |
| 3 | create | `Solution_Landscape__c.Is_Modeling_Tool__c` | Checkbox | Set by the Solution Landscape flow from Competitor Counts As Modeling Tool. Do not edit by hand. |
| 4 | create | `Solution_Landscape__c.Tool_Name__c` | Text | Copy of the competitor name, set by flow. Needed because roll-up filters cannot read the Competitor lookup. |
| 5 | create | `Solution_Landscape__c.Archetype__c` | Text | Modeling, Planning or Frontier, set by flow from Use Case. Needed because roll-up filters cannot match use-cas |
| 6 | create | `Competitor__c.Counts_As_Modeling_Tool__c` | Checkbox | Ticked for real modeling tools (Coupa/LlamaSoft, Optilogic, AIMMS, AnyLogic). Excel and in-house builds stay u |
| 7 | update | `Solution_Landscape__c.Use_Case__c` | picklist | add value 'Unknown' to the existing restricted picklist (read-modify-write) |
| 8 | update | `Account.Target_List__c` | picklist | add values: Modeling outbound; Q3 Modeling Campaign; Modeling Audience 2026-09; CPG Swordfish; LlamaSoft expiring |
| 9 | create | `Account.Strategy__c` | Text | formula: `IF(ISPICKVAL(Lyric_Industry__c,"Out of ICP"),"Out of scope",IF(AND(OR(ISPICKVAL(Lyric_Sub_Industry__c,"Grocery & Food Re…` |
| 10 | create | `Account.Parent_Tier__c` | Text | formula: `Parent.Account_Tier__c` |
| 11 | create | `Account.Modeling_Use_Cases__c` | Summary | COUNT of Solution Landscape where Confirmed__c=True AND Archetype__c=Modeling |
| 12 | create | `Account.Planning_Use_Cases__c` | Summary | COUNT of Solution Landscape where Confirmed__c=True AND Archetype__c=Planning |
| 13 | create | `Account.LlamaSoft_Rows__c` | Summary | COUNT of Solution Landscape where Confirmed__c=True AND Tool_Name__c=Coupa (formerly LLamasoft) |
| 14 | create | `Account.Optilogic_Rows__c` | Summary | COUNT of Solution Landscape where Confirmed__c=True AND Tool_Name__c=Optilogic |
| 15 | create | `Account.Has_LlamaSoft__c` | Checkbox | formula: `LlamaSoft_Rows__c > 0` |
| 16 | create | `Account.Has_Optilogic__c` | Checkbox | formula: `Optilogic_Rows__c > 0` |
| 17 | create | `Account.Next_Tool_Renewal__c` | Summary | MIN of Solution Landscape where Confirmed__c=True |
| 18 | create | `Account.Target_List_Reviewed__c` | Date | Date the account's target lists were last reviewed. |

The full XML for each field is in `fieldbuild/NN_*.xml`.

**Change from the approved spec:** `Solution_Landscape__c.Archetype__c` (Text, set by the flow: Modeling, Planning or Frontier, using the mapping in `phase1/field_spec.md`). The roll-ups filter on it because several use-case values contain commas, and a roll-up filter on a picklist breaks on commas.

## 2. Data loads after the fields exist

| File | Rows | What it does |
|---|---|---|
| `fieldbuild/data/sl_confirmed_load.csv` | 440 | Sets `Confirmed__c` (14 TRUE: rows made by hand, Source = Rep confirmed; 426 FALSE: the 7 and 10 Sep imports), plus `Tool_Name__c`, `Archetype__c` and `Is_Modeling_Tool__c` for the existing rows |
| `fieldbuild/data/competitor_load.csv` | 4 | Ticks Counts As Modeling Tool on Coupa, Optilogic and AIMMS; creates the AnyLogic competitor |

After this load, the Has LlamaSoft / Has Optilogic flags light up only on the 1 hand-made modeling-tool row. The 31 imported modeling-tool rows stay unconfirmed until the tool pilot checks them (D5).

## 3. Flow (last)

A before-save record-triggered flow on Solution Landscape, running on create and when Competitor or Use Case changes. It sets `Tool_Name__c`, `Is_Modeling_Tool__c` (from the competitor's checkbox) and `Archetype__c`. I'll build it in the org as **inactive**, show it to you, and activate it only on your OK.

## Your OK

Reply **"build fields"** to run step 1 (18 changes). I'll stop after step 1 and report before loading data.