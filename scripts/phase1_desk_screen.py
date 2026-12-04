"""Turn the Wave 1 desk screen (knowledge-based, no sources) into proposal rows.

Every row is Confidence Low and Action Review: the screen gives no source link,
so nothing here can be applied in bulk. Phase 2 research must find a source first.
"""
import csv, glob, json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from common import load_accounts, load_records, strategy, SUB_TO_IND, norm_country

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
accs = {a["Id"]: a for a in load_accounts()}
open_opp = {o["AccountId"] for o in load_records("opp.json") if not o["IsClosed"]}
parked = {r["Id"] for r in csv.DictReader(open(os.path.join(ROOT, "phase1/coca_cola_universe.csv")))
          if r["Status"] == "Parked: Coca-Cola"}
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, "phase1/desk_screen_raw/out_*.csv"))):
    rows += [r for r in csv.DictReader(open(f)) if r["Id"] not in parked]

out, C, bad_pair = [], Counter(), []
Y = lambda r, k: (r.get(k) or "").strip().upper() == "Y"
for r in rows:
    a = accs[r["Id"]]
    ind, sub, rev = a.get("Lyric_Industry__c"), a.get("Lyric_Sub_Industry__c"), a["_rev"]
    base = [a["Id"], a["Name"], a.get("Type"), "Yes" if a["Id"] in open_opp else "No", "1"]
    old = strategy(ind, sub, rev)
    src = "Desk screen from general knowledge, no source yet"
    if Y(r, "industry_wrong"):
        si, ss = r["suggested_industry"].strip(), r["suggested_sub_industry"].strip()
        if ss and si not in SUB_TO_IND.get(ss, [si]):
            bad_pair.append(a["Name"]); ss = ""
        out.append(base + ["Lyric_Industry__c / Lyric_Sub_Industry__c", f"{ind} / {sub}",
                           f"{si} / {ss}", src, "Low", old, strategy(si, ss, rev), "Review"])
        C["industry"] += 1
        if strategy(si, ss, rev) != old: C["industry_changes_strategy"] += 1
    if Y(r, "country_wrong"):
        out.append(base + ["BillingCountry", a.get("BillingCountry"), norm_country(r["suggested_country"]),
                           src, "Low", old, old, "Review"]); C["country"] += 1
    if Y(r, "is_unit"):
        out.append(base + ["ParentId (unit of group)", (a.get("Parent") or {}).get("Name") or "",
                           r["group_parent_name"], src, "Low", old, old, "Needs research"]); C["unit"] += 1
    if Y(r, "revenue_is_parent_level"):
        out.append(base + ["AnnualRevenue (looks like group revenue)", f"{rev/1e9:.2f}bn", "unit's own revenue",
                           src, "Low", old, "", "Needs research"]); C["revenue_parent_level"] += 1
    if Y(r, "is_unit") or Y(r, "revenue_is_parent_level"): C["unit_or_parent_rev_accounts"] += 1
    if any(Y(r, k) for k in ("industry_wrong", "country_wrong", "is_unit", "revenue_is_parent_level")):
        C["accounts_flagged"] += 1
        if a["Id"] in open_opp: C["accounts_flagged_with_open_opp"] += 1

hdr = ["Id","Name","Type","Has open opp","Wave","Field","Current value","Proposed value",
       "Source link","Confidence","Old strategy","New strategy","Action"]
with open(os.path.join(ROOT, "phase1/wave1_desk_screen.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(hdr); w.writerows(out)
C["screened"] = len(rows); C["rows"] = len(out); C["suggested_pair_invalid"] = len(bad_pair)
json.dump(dict(C), open(os.path.join(ROOT, "phase1/desk_screen_counts.json"), "w"), indent=1)
print(dict(C))
