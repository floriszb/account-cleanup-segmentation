# Backup before merge of 15 duplicate pairs (review rows, 9 Dec evening)
Pairs file: phase3/merge/merge_review_pairs.json (loser -> survivor). Script: phase3/merge/merge_review.apex
Merged losers can be restored from the Recycle Bin for 15 days (Salesforce undelete); contacts moved to the survivor stay there.

| Loser Id | Loser | Website | Revenue | Source | Country | Industry / Sub | Owner | Survivor |
|---|---|---|---|---|---|---|---|---|
| 001bV00001Dwt2RQAR | Abbott Laboratories | abbott.com | 44.33B | Reported | United States | Pharma & Life Sciences / Medical Devices & Supply | 005bV00000SStO1QAL | 001bV000015YHw7QAG Abbott |
| 001bV00001DykEcQAJ | Emerson Electric | emerson.com | 18.98B | Reported | United States | Discrete Manufacturing / Industrial & Heavy Equipment | 005bV00000SStO1QAL | 001bV000015a1hxQAA Emerson |
| 001bV000018y5r0QAA | Ford Motor Company | ford.com | 187.267B | - | United States | Discrete Manufacturing / Auto & Auto Suppliers | 005fn000006KeKPAA0 | 001bV000015aO5PQAU Ford |
| 001bV000018yJ8QQAU | Imperial | imperialoil.ca | 35.70B | - | Canada | Energy & Utilities / Oil & Gas | 005fn000006KeKPAA0 | 001bV000015aKBMQA2 Imperial Oil, Canada |
| 001bV00001DykEWQAZ | J.B. Hunt Transport | jbhunt.com | 12.0B | Reported | United States | Logistics & 3PL / Asset-Based Carriers | 005bV00000SStO1QAL | 001bV000015aNwVQAU J.B. Hunt Transport Services, Inc. |
| 001bV00001Dwt2PQAR | Kellanova (Kellogg Company) | kellanova.com | 12.75B | Reported | United States | Consumer Products / Food & Beverages | 005bV00000SStO1QAL | 001bV000015aNw3QAE Kellanova |
| 001bV00001DykEUQAZ | Marks & Spencer (M&S) | marksandspencer.com | 22.97B | Reported | United Kingdom | Retail & Distribution / Grocery & Food Retail | 005bV00000SStO1QAL | 001bV000015aBwXQAU Marks and Spencer |
| 001bV00001DykEVQAZ | Reckitt Benckiser (RB) | reckitt.com | 18.75B | Reported | United Kingdom | Consumer Products / Home & Personal Care & Beauty | 005bV00000SStO1QAL | 001bV000015aBxSQAU Reckitt |
| 001bV00001Dwt2OQAR | Chipotle | chipotle.com | 11.93B | Reported | United States | Retail & Distribution / Restaurants/QSR | 005bV00000SStO1QAL | 001bV000015a9ZCQAY Chipotle Mexican Grill |
| 001bV00001Dwt2SQAR | H-E-B Grocery Company | heb.com | 52.5B | Estimate | United States | Retail & Distribution / Grocery & Food Retail | 005bV00000SStO1QAL | 001bV000015a9YeQAI H-E-B |
| 001bV00001DykEmQAJ | Schneider US | schneider.com | 5.67B | Reported | United States | Logistics & 3PL / Asset-Based Carriers | 005bV00000SStO1QAL | 001bV000015aNzhQAE Schneider |
| 001bV00001DykErQAJ | Finning Cat | finning.com | 7.58B | Reported | Canada | Retail & Distribution / Distributors | 005bV00000SStO1QAL | 001bV000015aNx9QAE Finning |
| 001bV00001EMRVfQAP | Barentz | barentz.com | 2.83B | Reported | Netherlands | Retail & Distribution / Distributors | 005fn000006KeKPAA0 | 001bV000015aO3eQAE Barentz International |
| 001bV000018yOprQAE | Save A Lot | savealot.com | 4.06B | Estimate | United States | Retail & Distribution / Grocery & Food Retail | 005fn000006KeKPAA0 | 001bV000018yJ0SQAU Save A Lot Grocery |
| 001bV00001DykEaQAJ | Energizer Batteries | energizer.com | 2.95B | Reported | United States | Consumer Products / Consumer Electronics | 005bV00000SStO1QAL | 001bV000015aO4eQAE Energizer Holdings |
