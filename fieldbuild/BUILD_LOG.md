# Field build log: 4 Dec 2026 (approved by Floris: "build fields is OK")

All 18 changes returned success. Each was verified independently: the Tooling API `CustomField` query shows the 16 new fields, and `PicklistValueInfo` shows the new picklist values.

| # | Change | Result | Id |
|---|---|---|---|
| 1 | Solution_Landscape__c.Source__c | created | 00NbV000004X51pUAC |
| 2 | Solution_Landscape__c.Confirmed__c | created | 00NbV000004X53RUAS |
| 3 | Solution_Landscape__c.Is_Modeling_Tool__c | created | 00NbV000004X553UAC |
| 4 | Solution_Landscape__c.Tool_Name__c | created | 00NbV000004X4iuUAC |
| 5 | Solution_Landscape__c.Archetype__c | created | 00NbV000004X56fUAC |
| 6 | Competitor__c.Counts_As_Modeling_Tool__c | created | 00NbV000004X58HUAS |
| 7 | Solution_Landscape__c.Use_Case__c | value "Unknown" added | 00NbV000003zWAvUAM |
| 8 | Account.Target_List__c | 5 values added | 00NbV00000467xNUAQ |
| 9 | Account.Strategy__c | created | 00NbV000004X59tUAC |
| 10 | Account.Parent_Tier__c | created | 00NbV000004X5BVUA0 |
| 11 | Account.Modeling_Use_Cases__c | created | 00NbV000004X5D7UAK |
| 12 | Account.Planning_Use_Cases__c | created | 00NbV000004X5EjUAK |
| 13 | Account.LlamaSoft_Rows__c | created | 00NbV000004X5GLUA0 |
| 14 | Account.Optilogic_Rows__c | created | 00NbV000004X5HxUAK |
| 15 | Account.Has_LlamaSoft__c | created | 00NbV000004X5MnUAK |
| 16 | Account.Has_Optilogic__c | created | 00NbV000004X5OPUA0 |
| 17 | Account.Next_Tool_Renewal__c | created | 00NbV000004X5JZUA0 |
| 18 | Account.Target_List_Reviewed__c | created | 00NbV000004X5LBUA0 |

Rollback: deleting fields through this connector is not available (Beta gate). Delete in Setup → Object Manager if needed. Picklist values can be deactivated there too.

**Open item: field access.** The fields have no field-level security yet, so nobody can see them, including System Administrators. A SOQL query on Strategy__c returns "Invalid field". Next step is the permission set "Account Segmentation Fields", which needs approval.

## Permission set: 4 Dec 2026 (approved: "permission set OK")

- Created `Account_Segmentation_Fields` (0PSbV000000piobWAA): read on all 16 fields; edit only on Target_List_Reviewed__c, Source__c, Confirmed__c, Tool_Name__c, Archetype__c, Is_Modeling_Tool__c and Counts_As_Modeling_Tool__c.
- Assigned to Floris Bakker (0PabV00000oM7dySAC).
- Check: `Strategy__c` on all prospects in Salesforce

| Strategy | Salesforce (all 10,157 prospects) | Python this morning (10,123, parked excluded) |
|---|---|---|
| Surround | 1,870 | 1,857 |
| Replace | 2,893 | 2,884 |
| None | 3,883 | 3,873 |
| No focus | 1,254 | 1,254 |
| Out of scope | 178 | 178 |
| blank | 79 | 77 |

The +34 difference is the 32 parked Coca-Cola prospects plus 2 prospects created since the morning pull. The formula behaves as specified.
