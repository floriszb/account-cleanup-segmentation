# Strategy__c formula: rollback (saved 2026-12-09 before change)

Field: Account.Strategy__c (CustomField Id 00NbV000004X59tUAC), Text formula, label "Strategy".

Old description: Sales strategy from tier and retail rule (Sean's memo): Whale/Orca Surround, Swordfish Replace, Plankton None, retail under $5B No focus, Out of ICP Out of scope.
Old help text: Calculated. Fix revenue or industry to change it.

Old formula:
```
IF(ISPICKVAL(Lyric_Industry__c,"Out of ICP"),"Out of scope",IF(AND(OR(ISPICKVAL(Lyric_Sub_Industry__c,"Grocery & Food Retail"),ISPICKVAL(Lyric_Sub_Industry__c,"Fashion, Apparel & Footwear"),ISPICKVAL(Lyric_Sub_Industry__c,"Hardlines & Home Improvement"),ISPICKVAL(Lyric_Sub_Industry__c,"E-commerce & Marketplace"),ISPICKVAL(Lyric_Sub_Industry__c,"Restaurants/QSR")),AnnualRevenue>0,AnnualRevenue<5000000000),"No focus",IF(OR(ISBLANK(AnnualRevenue),AnnualRevenue=0),"",IF(AnnualRevenue>=5000000000,"Surround",IF(AnnualRevenue>=1000000000,"Replace","None")))))
```
Counts before change (Prospect/Customer/Former Customer): None 4,011; No focus 1,235; Out of scope 216; blank 58.
To roll back: PATCH /services/data/v66.0/tooling/sobjects/CustomField/00NbV000004X59tUAC with the old formula and description.
