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
