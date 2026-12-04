"""Phase 3: build Data Loader update files + rollback for rows marked Apply.

Usage: python3 scripts/phase3_build.py <name> <proposal_csv> [--fields F1,F2]
Writes phase3/<name>/:
  batch_NN.csv      Id + new values, 200 rows per batch (batch_01 = the first 20 rows, shown for review first)
  rollback.csv      Id + values as they are in Salesforce today (from the Phase 0 backup)
  manifest.json     counts per batch and field
Only rows with Action == "Apply" are loaded. Blank cells are left untouched by Data Loader
(keep "Insert null values" OFF); #N/A in rollback.csv restores an empty field. Rows for accounts with an open opp are refused.
"""
import csv, json, os, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
name, src = sys.argv[1], sys.argv[2]
ALLOWED = {"AnnualRevenue", "Revenue_Data_Source__c", "BillingCountry", "Website", "Lyric_Industry__c",
           "Lyric_Sub_Industry__c", "ParentId", "Target_List__c"}
backup = {r["Id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "phase0/backup_20261204.csv")))}

upd = defaultdict(dict)
refused = []
for r in csv.DictReader(open(src)):
    if r["Action"] != "Apply":
        continue
    if r.get("Has open opp") == "Yes":
        refused.append((r["Id"], "open opp"))
        continue
    f, v = r["Field"].split(" (")[0], r["Proposed value"]
    if f == "Lyric_Industry__c / Lyric_Sub_Industry__c":
        i, s = [x.strip() for x in v.split(" / ")]
        upd[r["Id"]]["Lyric_Industry__c"] = i
        upd[r["Id"]]["Lyric_Sub_Industry__c"] = s
        continue
    if f == "ParentId":
        v = v.split(" ")[0]
    if f not in ALLOWED:
        refused.append((r["Id"], f"field {f} not allowed"))
        continue
    upd[r["Id"]][f] = v

fields = sorted({k for d in upd.values() for k in d})
out = os.path.join(ROOT, "phase3", name)
os.makedirs(out, exist_ok=True)
ids = sorted(upd)
batches = [ids[:20]] + [ids[i:i + 200] for i in range(20, len(ids), 200)]
man = {"source": os.path.relpath(src, ROOT), "fields": fields, "records": len(ids), "batches": [], "refused": refused}
for n, b in enumerate(batches, 1):
    with open(os.path.join(out, f"batch_{n:02d}.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["Id"] + fields)
        for i in b:
            w.writerow([i] + [upd[i].get(f, "") for f in fields])  # blank = not touched by Data Loader
    man["batches"].append({"file": f"batch_{n:02d}.csv", "rows": len(b)})
with open(os.path.join(out, "rollback.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["Id"] + fields)
    for i in ids:
        # restore only the fields this record changes; #N/A = set back to empty
        w.writerow([i] + [((backup.get(i, {}).get(f, "") or "#N/A") if f in upd[i] else "") for f in fields])
json.dump(man, open(os.path.join(out, "manifest.json"), "w"), indent=1)
print(json.dumps({k: man[k] for k in ("fields", "records")}), len(batches), "batches", len(refused), "refused")
