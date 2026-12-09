# Rollback / backup for 2026-12-09 cleanup (approved by Floris)
Updates:
- 001bV00001VvTMjQAN Kinisla: Other_Email_Domains__c '' -> ';kerrydairyireland.com;'
- 001bV00001VuzRrQAJ Fulfil Nutrition: ParentId 001bV000015aNxiQAE (Hershey) -> 001bV000015aNvEQAU (Ferrero). Source: Ferrero acquired Fulfil (Ireland) Apr-2022 (foodbusinessnews.net/articles/21242); Hershey owns the North American brand only (Hershey 8-K 3-Dec-2026 calls FULFIL an existing Hershey brand).
Deletes (in Recycle Bin, normally restorable for 15 days):
- 001bV00001Vv5QpQAJ Kerry Dairy Ireland (duplicate of Kinisla, created 2026-12-09; no contacts/children). Fields: website kerrydairyireland.com, Ireland, Consumer Products/Food & Beverages, revenue 1,428,240,000 Reported.
- 001fn00000VGLrTAAX Acme (Sample): Salesforce sample data; 1 sample contact 003fn00000CMs2rAAD (info@salesforce.com), 1 task 00Tfn000005pSnVEAU, cases 500fn00000EKX1WAAX, 500fn00000EKX1TAAX.
- 001fn00000VGLrUAAX Global Media (Sample): Salesforce sample data; cases 500fn00000EKX1XAAX, 500fn00000EKX1VAAX, 500fn00000EKX1UAAX.
Held (real contacts attached; contacts must be moved first): salesforce.com (Sample), Young Oil and Gas Professionals LinkedIn Group, Self, Student, Test. TMC Group is a real company (contact @tmcgroup.com) — fix, not delete.
Result: Kerry Dairy Ireland deleted. Acme (Sample) and Global Media (Sample) NOT deleted: "Delete Restricted By Foreign Key" (their sample Cases block it).
- 001bV00001VhHeMQAV TMC Group: Website '' -> tmcgroup.com; BillingCountry '' -> United States; Lyric_Industry__c/Sub '' -> Out of ICP; AnnualRevenue '' -> 9800000 Estimate (ZoomInfo); Ownership '' -> Privately held. Real-estate/investment holding, Garden Grove CA.
