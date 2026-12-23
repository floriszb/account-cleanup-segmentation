# Weekend account check: runbook

Owner: Floris Bakker (RevOps). Runs every weekend. **Proposals only.**

## Hard rules (never break)
- Never write to Salesforce or HubSpot. Read-only queries only. Changes are applied later by Floris's main session after approval.
- Never propose Gunther Martin, Richie Estrella or Patrick Searles for anything (they have left).
- Keep ARR, contract values and opportunity amounts out of every file and message.
- Do not guess. No credible source -> proposal "Needs research". Every researched proposal has a source URL and a confidence (High / Medium / Low).
- Accounts with an open opportunity: list them separately, marked "open opp".
- Revenue = latest full fiscal year of THAT entity (not its parent), in USD; state currency, FX and fiscal year.

## Step 1 (Saturday): pull data with the Salesforce soqlQuery tool
Results are saved to files; keep the paths.
1. Accounts, paginated by Id (about 6 pages of 2,000):
   `SELECT Id, Name, Website, Type, BillingCountry, Account_Region__c, Lyric_Industry__c, Lyric_Sub_Industry__c, AnnualRevenue, Revenue_Data_Source__c, Account_Tier__c, ParentId, Parent.Name, Parent.AnnualRevenue, Account_Ownership_Type__c, Owner.Name, Owner.IsActive, Linkedn_URL__c, CreatedDate, CreatedBy.Name FROM Account WHERE Id > '<last Id of previous page>' ORDER BY Id LIMIT 2000`
   (first page without the `Id >` filter; stop when a page has < 2000 records; get the last Id with `jq -r '.records[-1].Id' <file>`).
2. Opportunities: `SELECT AccountId, Name, RecordType.Name, StageName, IsWon, IsClosed, Owner.Name FROM Opportunity WHERE IsWon = true OR IsClosed = false`
   (RecordType "Professional Services" = services; "New Business", "Expansion", "Renewal" = SaaS.)
3. Revenue history: `SELECT AccountId, OldValue, NewValue, CreatedBy.Name, CreatedDate FROM AccountHistory WHERE Field = 'AnnualRevenue' AND CreatedDate = LAST_N_DAYS:7`

## Step 2: rule pass
`python3 weekly_check/check.py --accounts <page files...> --opps <opps file> --history <history file> --out weekly_check/runs/<YYYY-MM-DD>`
Writes `flags.csv` (one row per account x rule, sorted by priority) and `summary.json`.

## Step 3: research (target 150 accounts per run, Whales first; the web-search budget runs out around there)
- Take rows with `research = Y` and no open opp, group by account, order by priority (Whales, then Orcas, then Swordfish).
- Skip accounts researched in the last 4 weeks: read the review sheet's tabs named `Weekly <date>` from the last 28 days (get_spreadsheet for the tab list, then column B "Salesforce Id" of each) and leave those Ids out of the research queue. Exception: still research them for A7 (revenue changed >50% this week) and D6 (new this week). Fill the 150 slots with the next accounts in priority order instead, and report in the summary how many were skipped for this reason.
- Always include: every A1/A2/A3/A4/A7 row of any tier, then A6 rotation, then D4 ownership (Whale/Orca/Swordfish), then B1/C1/C3/C4/C5/D5/D6.
- Spread the work over parallel research agents (about 25 accounts each). Each agent gets the account name, website, country, parent, current values and the rules flagged, and must return per account and field: current value, proposed value, source URL, confidence, note.
- What to determine per rule:
  - A1-A7: correct revenue of the entity itself; Reported or Estimate.
  - B1: the company's real website domain (and whether the record is the company it claims to be).
  - B2: same company (merge, name the survivor) or unit (name the parent).
  - B4/B6 (spot during research): renamed, acquired or closed; current owner/parent.
  - C1/C3: headquarters country.
  - C4/C5/C6: Lyric industry and sub-industry, using only the valid pairs in check.py VALID_SUB; align with peers.
  - D4: Ownership type (Public, Privately held, Subsidiary, PE-backed, VC, Government, Cooperative, Nonprofit, Bootstrapped, Other).
  - D5: verified LinkedIn company page URL (name, website and HQ on the page must match).
- Rule-only rows (no research) carry the proposal from check.py.

## Step 4: write results
1. Save `weekly_check/runs/<date>/proposals.csv` with columns: Account, Salesforce Id, Tier, Owner, Rule, Field, Current, Proposed, Source, Confidence, Open opp, Note.
2. In the review Google Sheet `1axELnJomNqXtqBGp2Yb8mAlycsGbwyyiD_5t5Rq1P0I` add a tab `Weekly <YYYY-MM-DD>` (update_spreadsheet addSheet, frozen header) and write proposals.csv into it (append_values in blocks of about 500 rows). Researched proposals first (by priority), then rule-only rows, then open-opp rows. D4 and A5 rows that were not researched are NOT listed, only counted.
3. Commit the run folder to the repository branch you are on and push if allowed.

## Step 5 (Sunday evening): Slack summary to #revops_team (C0A9EJNFERM)
One message, plain and short:
- Title: "Weekly account check - <date>"
- Accounts checked, accounts flagged, proposals researched.
- Counts per rule group: Revenue, Duplicates & parent-child, Location & classification, Customer/Type, Ownership type, LinkedIn, New accounts.
- Top 10 proposals by impact (Whales first): account, what, current -> proposed, confidence.
- Open-opp accounts: count, listed separately in the sheet.
- Link to the sheet tab. Ask Floris to reply with what to apply.
No ARR or deal values in the message.
