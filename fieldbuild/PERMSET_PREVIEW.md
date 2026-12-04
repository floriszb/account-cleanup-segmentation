# Permission set preview: "Account Segmentation Fields" (needs your OK)

API name `Account_Segmentation_Fields`. One new permission set. No profiles are changed.

| Field | Read | Edit | Why edit |
|---|---|---|---|
| Account.Strategy__c, Parent_Tier__c, Modeling_Use_Cases__c, Planning_Use_Cases__c, LlamaSoft_Rows__c, Optilogic_Rows__c, Has_LlamaSoft__c, Has_Optilogic__c, Next_Tool_Renewal__c | yes | — | formulas and roll-ups are read-only |
| Account.Target_List_Reviewed__c | yes | yes | set by hand when lists are reviewed |
| Solution_Landscape__c.Source__c, Confirmed__c | yes | yes | reps and the loads set these |
| Solution_Landscape__c.Tool_Name__c, Archetype__c, Is_Modeling_Tool__c | yes | yes | needed for the one-off load of the 440 existing rows; afterwards the flow sets them |
| Competitor__c.Counts_As_Modeling_Tool__c | yes | yes | needed for the competitor load |

**Assignment.** I assign it to you (Floris) now, so the loads can run and you can check the fields. You decide who else gets it; my suggestion is all active sales and RevOps users.

**After your OK I will:**
1. Create the permission set and assign it to you.
2. Check that `SELECT Strategy__c FROM Account` works.
3. Show you the counts by Strategy for the full prospect base, to check against my Python version (Surround 1,857 · Replace 2,884 · None 3,873 · No focus 1,254 · Out of scope 178 · blank 77).
4. Stop before any data load.
