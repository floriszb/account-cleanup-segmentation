# Phase 3: Data Loader files (nothing loaded yet)

You approved my recommendations on 4 Dec 2026. These files contain only the rows marked **Recommended = Apply** in the review sheet. Each of those rows has a High-confidence source, passed the independent review and the automatic checks, and is on an account with no open opp. Review, Reject, Needs research and create-parent rows are **not** in here.

| Folder | Records | Batches | Fields |
|---|---|---|---|
| `recommended_apply/` | 153 accounts (217 changes) | `batch_01` = 20 rows (check first), `batch_02` = 133 | AnnualRevenue, Revenue_Data_Source__c, ParentId, Lyric Industry/Sub-Industry, BillingCountry |
| `d8_country_format/` | 1,993 accounts | `batch_01` = 20, then 200 each (11 files) | BillingCountry |

The 159 country-format rows on accounts with an open opp are left out. They wait for your OK.

## How to load (Data Loader → Update → Account)
1. In Settings, keep **"Insert null values" OFF**. Blank cells are then left untouched.
2. Load `batch_01.csv`, then check those 20 accounts in Salesforce (tier, strategy, parent).
3. Load the remaining batches one at a time. **Stop if more than 2% of a batch fails**, and send me the error file.
4. To undo, load `rollback.csv` the same way. It restores only the fields each record changed; `#N/A` puts back an empty field. Keep "Insert null values" OFF here too: `#N/A` empties a field on its own, and with the setting ON the blank cells would empty fields that never changed.

Checked on 4 Dec 2026 against live Salesforce: for all 153 `recommended_apply` accounts, the current values equal the values in `rollback.csv`. None of these accounts has an open opp, and all 79 target parents exist. No account is set as the parent of its own parent.
