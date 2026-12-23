# Merges from weekend check 19 Dec (approved 23 Dec 2026)

| Loser (deleted) | Survivor | Proof |
|---|---|---|
| KOBELCO 001bV000018y8zUQAQ (kobelco.co.jp, $17.67B, no contacts/opps/children) | Kobe Steel 001bV000018y8zVQAQ | Same company (KOBELCO is Kobe Steel's brand); same revenue and import batch. https://www.kobelco.co.jp/english/ir/results/pdf/260511_4q.pdf |
| UNIVEG 001bV000017G5s0QAC (greenyard.group, $5.94B, Prospect, owner Floris, no contacts/opps/children) | Greenyard 001bV00001VoZLvQAN (already its parent) | Univeg merged into Greenyard in 2015, renamed Greenyard Fresh 2016. https://www.greenyard.group/divisions/fresh/about-us/history |

Survivor revenue is not overwritten (merge_apex.py fix of 10 Dec). Kobe Steel already set to $16.24B Reported on 23 Dec.
Undo: losers are in the recycle bin for 15 days (queryAll IsDeleted, MasterRecordId); undelete restores the record but not automatically the moved children (none existed).
