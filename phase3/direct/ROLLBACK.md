# How to undo tonight's direct writes (8 Dec 2026)

- `rollback_20261208.csv` has one line per field written: object, Id, field, the value it had before (from `phase0/backup_20261208_*.csv`) and the value written.
- An empty `Restore_value` means the field was empty before; restoring it sets it back to empty.
- **To restore one step:** filter on `step` (step1 = recommended Apply rows, step2 = country format, estimate = Revenue_Data_Source "Estimate", sl = Solution Landscape, comp = competitors). Pivot it to Id + field columns, then load it with Data Loader → Update, with "Insert null values" switched ON. The file holds only fields that were changed, so blanks really mean "was empty".
- **AnyLogic** (a02bV0000115bUWQAY) was created. To undo it, delete that record.
- The full pre-write snapshots are in `phase0/backup_20261208_account.csv`, `..._solution_landscape.csv` and `..._competitor.csv`. Copies are also in Drive, in the folder "Account Cleanup backups 2026-12-08".
