"""D15/D16: delete / merge proposals and wrong-company fixes. Proposals only, nothing is written.

Delete is proposed only when the record has no contacts, no opportunities, no activity and no
Solution Landscape rows. Otherwise the proposal is Merge (keeps contacts/opps) or Review.
"""
import csv, glob, os, re, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from common import load_accounts, load_records

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
accs = {a["Id"]: a for a in load_accounts()}
opps = defaultdict(int); open_opp = set()
for o in load_records("opp.json"):
    opps[o["AccountId"]] += 1
    if not o["IsClosed"]:
        open_opp.add(o["AccountId"])
slc = defaultdict(int)
for s in load_records("sl.json"):
    slc[s["Account__c"]] += 1
checked = set(open(os.path.join(ROOT, "phase2/research_raw/dup_contact_ids_checked.txt")).read().split())
contacts = {l.split()[0]: int(l.split()[1]) for l in open(os.path.join(ROOT, "phase2/research_raw/dup_contact_counts.txt"))}
parked = {r["Id"] for r in csv.DictReader(open(os.path.join(ROOT, "phase1/coca_cola_universe.csv"))) if r["Status"] == "Parked: Coca-Cola"}
find = list(csv.DictReader(open(os.path.join(ROOT, "phase1/phase1_findings.csv"))))


def usage(i):
    a = accs[i]
    return {"contacts": contacts.get(i, 0), "opps": opps[i], "sl": slc[i], "activity": a.get("LastActivityDate") or ""}


def empty(i):
    if i not in checked:
        return False  # contacts not counted for this account: never propose Delete
    u = usage(i)
    return not (u["contacts"] or u["opps"] or u["sl"] or u["activity"])


def rank(i):
    a, u = accs[i], usage(i)
    return (i in open_opp, (a.get("Type") or "") in ("Customer", "Partner"), u["opps"], u["contacts"], u["activity"], -int(a["CreatedDate"][:4]))


rows = []


def out(i, kind, action, target, reason):
    a, u = accs[i], usage(i)
    rows.append([i, a["Name"], a.get("Type") or "", "Yes" if i in open_opp else "No", kind, action, target,
                 u["contacts"] if i in checked else "not checked", u["opps"], u["sl"], u["activity"], reason])


# 1. same-name duplicates -> merge into survivor ------------------------------------------
groups = defaultdict(set)
for f in find:
    if f["Field"].startswith("Hygiene: Duplicates (same name"):
        groups[f["Current value"]].add(f["Id"])
done = set()
for key, ids in groups.items():
    ids = [i for i in ids if i not in parked]
    if len(ids) < 2:
        continue
    keep = max(ids, key=rank)
    for i in ids:
        if i == keep:
            continue
        done.add(i)
        act = "Delete (empty duplicate)" if empty(i) and i not in open_opp else "Merge into survivor"
        out(i, "Duplicate (same name)", act, f"{keep} ({accs[keep]['Name']})",
            f"survivor chosen by open opp > customer/partner > opps > contacts > activity > oldest; key '{key}'")
# 2. same-website, different name -> unit of the other, not a duplicate ---------------------
dom = defaultdict(set)
for f in find:
    if f["Field"].startswith("Hygiene: Duplicates (same website"):
        dom[f["Current value"]].add(f["Id"])
for d, ids in dom.items():
    ids = [i for i in ids if i not in parked and i not in done]
    if len(ids) < 2:
        continue
    top = max(ids, key=lambda i: (accs[i]["_rev"], rank(i)))
    for i in ids:
        if i == top or accs[i].get("ParentId") == top:
            continue
        out(i, "Same website, different name", "Review: set ParentId (likely unit)", f"{top} ({accs[top]['Name']})",
            f"both use {d}; not merged because the names differ")
# 3. junk / test / defunct ---------------------------------------------------------------
junk = {}
sold = {}
for f in find:
    if f["Field"] == "Hygiene: Names (test record)":
        junk[f["Id"]] = "test record name"
for f in glob.glob(os.path.join(ROOT, "phase2/research_raw/**/out_*.csv"), recursive=True):
    for r in csv.DictReader(open(f)):
        n = (r.get("note") or "").lower()
        if "junk record" in n:
            junk.setdefault(r["Id"], "web research: " + r["note"][:120])
        elif re.search(r"\bdefunct\b|merged into|no longer exists|ceased", n):
            junk.setdefault(r["Id"], "web research: " + r["note"][:160])
clay = os.path.join(ROOT, "phase2/research_raw/clay_out.csv")
if os.path.exists(clay):
    for r in csv.DictReader(open(clay)):
        gr = r.get("garbage_reason") or ""
        if (r.get("garbage_flag") or "").upper() == "Y" and not gr.startswith("Not from Clay"):
            if re.search(r"\b(sold|acquired|acquisition|bought)\b", gr, re.I) and not re.search(r"defunct|ceased|closed|dissolved|merged into", gr, re.I):
                sold[r["Id"]] = "Clay: " + gr[:160]
            else:
                junk.setdefault(r["Id"], "Clay: " + gr[:160])
for i, why in junk.items():
    if i not in accs or i in parked or i in done:
        continue
    act = "Delete" if empty(i) and i not in open_opp else "Review: junk/defunct but has data"
    out(i, "Junk / test / defunct", act, "", why)

for i, why in sold.items():
    if i in accs and i not in parked and i not in done and i not in junk:
        out(i, "Acquired / new owner (still operating)", "Review: update parent to new owner", "", why)

hdr = ["Id", "Name", "Type", "Has open opp", "Category", "Proposed action", "Target", "Contacts", "Opps",
       "Solution Landscape rows", "Last activity", "Reason"]
with open(os.path.join(ROOT, "phase2/cleanup_delete_merge_proposals.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(hdr); w.writerows(rows)
from collections import Counter
print(Counter((r[4], r[5]) for r in rows))
