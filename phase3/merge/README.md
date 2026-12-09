# Merging the duplicates (native Salesforce merge)

The connector cannot run Apex, so you run these scripts with the Salesforce CLI on your own machine, or paste them into Developer Console → Debug → Open Execute Anonymous Window.

**Before:** full backups of every losing record and its contacts, tasks, events, child accounts and Solution Landscape rows are in `phase0/merge_backup/`. Each pair is in `merge_d15_pairs.csv`.

**What each script does:** for up to 25 loser → survivor pairs, it first fills empty survivor fields from the loser. Only these fields: Website, Country, Revenue + data source (researched revenue wins), Lyric Industry/Sub-Industry, Parent. Then it runs `Database.merge`, which moves contacts, activities, opps, child accounts, files and so on to the survivor, exactly like the UI. Each merge stands alone: one failure doesn't stop the others.

**Run one file first:**

    sf apex run --file phase3/merge/merge_d15_01.apex --target-org <your-prod-alias>

Then tell me, and I'll verify every merge from Salesforce, including the losers in the recycle bin and their MasterRecordId. After that, run the rest:

    for f in phase3/merge/merge_d15_*.apex; do sf apex run --file "$f" --target-org <your-prod-alias>; done

Each line of the debug output reads `MERGE|loser|survivor|true/false|error`.

**Undo:** a merged loser stays in the recycle bin for 15 days, but undeleting it does not move its children back. The backups list exactly which children came from which loser.

## Set 2: defunct units into their successor, plus the duplicates found in research
`merge_set2_01.apex` and `merge_set2_02.apex` hold 34 merges (pairs in `merge_set2_pairs.csv`), e.g. HGST → Western Digital, Mylan → Viatris, Alcatel-Lucent → Nokia, The Source → Best Buy Canada, FCA/Peugeot → Stellantis. They move 159 contacts and 249 tasks. Backups are in `phase0/merge_backup/losers_set2_*`.
Run set 2 any time; it doesn't depend on the D15 files.

**After D15 has run:** 8 more pairs (Comcast ×2, Casey's, Florida Crystals, Edible Arrangements, Apache, TDS, Collins) chain with the D15 survivors. I'll generate them once the D15 merges are verified.

**Not merged** (`not_merged.csv`):
- 9 units with no successor in Salesforce.
- 6 junk records with no target.
- 18 units that turned out to be still operating.
- The sample record "salesforce.com (Sample)", and 3 mappings that are still unverified.


## Update, 9 Dec: "same related contact" fix
Batch 1 merged 10 of 25 pairs. The other 15 failed with "Can't merge accounts. These accounts have the same related contact". The cause: a contact was linked to both accounts, once as its own account and once as an extra "related account" link.
- **The fix:** each script now first deletes only that redundant indirect link, then merges. Contacts are never deleted.
- **Backup:** every indirect link on these accounts (920 rows, with roles) is in `phase0/merge_backup/acr_indirect_before.json`.
- **New files:** they cover only the 159 D15 pairs not yet merged (`merge_d15_01` to `_08`) and the 34 set-2 pairs (`merge_set2_01`, `_02`), 20 per file.

## Update 2026-12-09: KIOXIA pair dropped
`merge_d15_05` line KIOXIA Holdings (001bV000018xv8vQAA) → KIOXIA failed with "Records being merged into the principal are ancestors of the master". KIOXIA Holdings is the parent of KIOXIA (set in round 3), so both records are kept; nothing changed in Salesforce. No other pending pair has this conflict (checked all 184 survivors' parents).

## Update 2026-12-09: final combined files
`merge_final_01..03.apex` (32/32/30 pairs) replace `merge_d15_06..08`, `merge_set2_01..02` and `merge_retry_01`: same 94 pairs (`phase3/direct/merge_pairs_final.json`), same v3 script. Do not run the old files as well.
If a run hits a governor limit, Salesforce rolls back the whole run (nothing half-merged); then tell Claude and the file is split smaller.

## Update 2026-12-09: Del Monte Foods
`merge_delmonte.apex` merges Del Monte (delmontefoods.com, 001bV000018yOnsQAE) into Fresh Del Monte (001bV000015aFncQAE). Del Monte Foods filed Chapter 11 in Jul-2025 and was sold in pieces (Fresh Del Monte bought vegetable/tomato/refrigerated fruit for $285M; B&G Foods and Pacific Coast Producers the rest); estate winding down.

## Update 2026-12-09: HJ Heinz France SAS
`merge_heinz.apex` merges "HJ Heinz France SAS" (001bV000015aRBCQA2, website kraftheinzcompany.com, 6 Kraft Heinz group contacts) into Kraft Heinz (001bV000015aNu2QAE). After the merge, add ;kraftheinzcompany.com; to Kraft Heinz Other Email Domains.
