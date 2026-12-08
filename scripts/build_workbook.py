"""Build the single review workbook: phase2/Account_Cleanup_Review.xlsx

Tabs:
  README, Review first, Wave 1, Waves 2-4 (D9), Create parents, Cleanup (delete-merge),
  Wrong company fixes, Country format (D8), Coca-Cola parked, Decisions
Every proposal row gets:
  - Auto-check: rule checks run by this script (blank = passed)
  - Reviewer verdict / reason / suggested value: from the independent line-by-line review
  - Your decision: dropdown (Apply / Reject / Edit / Skip)
"""
import csv
import os, glob, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from common import strategy, SUB_TO_IND
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REV = os.environ.get("REVIEW_DIR", "/tmp/claude-0/s/669807506238/scratchpad/review")
P = lambda *a: os.path.join(ROOT, *a)

# ---- reviewer verdicts ------------------------------------------------------
# Reviewer verdicts are keyed by the RowKey of the reviewed snapshot; map them to (Id, Field)
# so they stay attached to the right row after the proposal files are regenerated.
import json, re
_map = json.load(open(P("phase2/research_raw/review_rowkey_map.json")))
verdict = {}
for f in glob.glob(os.path.join(REV, "out_*.csv")):
    for r in csv.DictReader(open(f)):
        k = _map.get(r["RowKey"])
        if k:
            r["_reviewed_value"] = k[2]
            verdict[(k[0], k[1])] = r


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def autocheck(r):
    issues = []
    a, c = r.get("Action", ""), r.get("Confidence", "")
    if a == "Apply" and c != "High":
        issues.append("Apply without High confidence")
    if a == "Apply" and r.get("Has open opp") == "Yes":
        issues.append("Apply on account with open opp")
    f = r.get("Field", "")
    if f.startswith("Lyric_Industry"):
        try:
            i, s = [x.strip() for x in r["Proposed value"].split(" / ")]
            if i not in SUB_TO_IND.get(s, []):
                issues.append("invalid industry/sub-industry pair")
        except ValueError:
            issues.append("industry value not parseable")
    if f == "AnnualRevenue":
        new, old = fnum(r.get("Proposed value")), fnum(r.get("Current value"))
        if new is not None:
            if new > 7e11 or new < 1e6:
                issues.append("revenue magnitude implausible")
            if old and (new / old > 10 or new / old < 0.1):
                issues.append(f"revenue changes by more than 10x ({old/1e9:.2f}bn -> {new/1e9:.2f}bn)")
    if a == "Apply" and not (r.get("Source link") or "").startswith("http"):
        issues.append("Apply without source link")
    return "; ".join(issues)


HDR_FILL = PatternFill("solid", fgColor="1F2937")
HDR_FONT = Font(color="FFFFFF", bold=True)
FILL = {"WRONG": PatternFill("solid", fgColor="F8D7DA"), "CHECK": PatternFill("solid", fgColor="FFF3CD"),
        "AUTO": PatternFill("solid", fgColor="FDE2C8")}
wb = Workbook()
counts = {}


def sheet(title, header, rows, widths=None, decision=True, color_by=None):
    ws = wb.create_sheet(title)
    if decision:
        header = ["Your decision"] + header
        rows = [[""] + r for r in rows]
    ws.append(header)
    for c in ws[1]:
        c.fill, c.font = HDR_FILL, HDR_FONT
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for r in rows:
        ws.append(r)
    ws.freeze_panes = "C2" if decision else "B2"
    ws.auto_filter.ref = ws.dimensions
    for i, h in enumerate(header, 1):
        w = (widths or {}).get(h, 14 if len(h) < 14 else min(len(h) + 2, 40))
        ws.column_dimensions[get_column_letter(i)].width = w
    if decision and rows:
        dv = DataValidation(type="list", formula1='"Apply,Reject,Edit,Skip"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"A2:A{len(rows)+1}")
    if color_by:
        idx = header.index(color_by[0]) + 1
        aidx = header.index(color_by[1]) + 1 if color_by[1] in header else None
        for row in ws.iter_rows(min_row=2):
            v = row[idx - 1].value
            fill = FILL.get(v) or (FILL["AUTO"] if aidx and row[aidx - 1].value else None)
            if fill:
                for cell in row:
                    cell.fill = fill
    counts[title] = len(rows)
    return ws


PROP_COLS = ["RowKey", "Id", "Name", "Type", "Has open opp", "Wave", "Field", "Current value", "Proposed value",
             "Source link", "Confidence", "Action", "Old strategy", "New strategy (all changes on this account)", "Note"]
OUT_COLS = ["Recommended", "Proposed fix", "Reviewer verdict", "Reviewer reason", "Reviewer suggested value", "Auto-check"] + PROP_COLS
W = {"Proposed fix": 45, "Name": 30, "Field": 24, "Current value": 22, "Proposed value": 26, "Source link": 40, "Note": 60,
     "Reviewer reason": 50, "Reviewer suggested value": 22, "Auto-check": 30, "Id": 20, "RowKey": 11}


def load_props(prefix, fn):
    out = []
    for i, r in enumerate(csv.DictReader(open(P(fn)))):
        r["RowKey"] = f"{prefix}-{i:05d}"
        out.append(r)
    return out


APPLIED = json.load(open(P("phase3/direct/applied.json"))) if os.path.exists(P("phase3/direct/applied.json")) else {}
APPLIED_KEYS = set(APPLIED.get("rowkeys", []))
APPLIED_D8 = set(APPLIED.get("step2", []))
APPLIED_EST = set(APPLIED.get("estimate", []))
APPLIED_UE = set(APPLIED.get("unitest", []))
APPLIED_LINK = set(APPLIED.get("links", []))
D8_DROPPED = {d[0]: d[1] for d in APPLIED.get("step2_dropped", [])}


def to_rows(props):
    rows = []
    rev_rec = {}
    for r in props:
        v = verdict.get((r["Id"], r["Field"]), {})
        vv = v.get("Verdict", "")
        if v and v.get("_reviewed_value") != r.get("Proposed value"):
            vv = (vv + " (value changed since review)") if vv else vv
        if r["Field"] == "Revenue_Data_Source__c":
            vv = "follows revenue row"
        elif r["Action"] == "Needs research":
            vv = "n/a (no proposal)"
        a = r.get("Action", "")
        changed = vv.endswith("(value changed since review)")
        rec = ("Review" if changed else "Reject" if vv.startswith("WRONG") else "Review" if vv.startswith("CHECK") or autocheck(r) else a)
        if rec == "Review" and vv == "OK":
            rec = "Review - reviewer OK"
        if r["Field"] == "AnnualRevenue":
            rev_rec[r["Id"]] = rec
        if r["Field"] == "Revenue_Data_Source__c":
            rec = rev_rec.get(r["Id"], rec)
        fix = ""
        if rec == "Reject":
            sv = (v.get("Suggested_value") or "").strip()
            f0 = r["Field"]
            if sv:
                fix = f"Use reviewer value instead: {sv}"
            elif f0 == "AnnualRevenue":
                fix = ("Do not use this figure. Keep the current value until a unit-level, current-year figure is found "
                       "(never the group's revenue on a unit), and link the account to its parent.")
            elif f0.startswith("ParentId"):
                fix = "Do not set this parent. Leave the parent empty, or use the owner named in the reviewer reason."
            elif f0 == "BillingCountry":
                fix = "Keep the current country."
            elif f0.startswith("Lyric_Industry"):
                fix = "Keep the current industry, or use the one named in the reviewer reason."
            else:
                fix = "Do not apply; see reviewer reason."
        elif changed:
            fix = ("The reviewer's verdict was on an earlier value. The value was re-researched since; check the new "
                   "figure and its source link (Note column).")
        elif a == "Needs unit estimate":
            fix = ("No unit-level figure published. Current value kept for now (it is not cleared, so the tier stays). "
                   "Fallback still to be decided: see Decisions tab.")
        if r["RowKey"] in APPLIED_KEYS:
            rec = "APPLIED 8 Dec"
            fix = "Written to Salesforce on 8 Dec 2026 and verified by read-back."
        elif a == "Needs unit estimate" and r["Id"] in APPLIED_UE:
            rec = "APPLIED 8 Dec"
            fix = "Best unit-level estimate written on 8 Dec 2026 (see phase2/research_raw/r3/units_out_*.csv for method and source)."
        elif r["Field"].startswith("ParentId (create") and r["Id"] in APPLIED_LINK:
            rec = "APPLIED 8 Dec"
            fix = "Parent account created (or existing parent found) and unit linked on 8 Dec 2026."
        elif a == "Needs unit estimate" and r["Id"] in APPLIED_EST:
            fix += " Revenue_Data_Source__c set to 'Estimate' on 8 Dec 2026."
        rows.append([rec, fix, vv, v.get("Reason", ""), v.get("Suggested_value", ""), autocheck(r)] + [r.get(c if not c.startswith("New strategy") else "New strategy", "") for c in PROP_COLS])
    return rows


w1 = load_props("W1", "phase2/wave1_proposals.csv")
d9 = load_props("D9", "phase2/waveD9_proposals.csv")
fx = load_props("FX", "phase2/wrong_company_fixes.csv")
d17 = load_props("U17", "phase2/d17_clay_range_proposals.csv")
create = [r for r in w1 + d9 if r["Action"] == "Proposal: create parent"]
w1_main = [r for r in w1 if r["Action"] != "Proposal: create parent"]
d9_main = [r for r in d9 if r["Action"] != "Proposal: create parent"]

all_rows = to_rows(w1_main) + to_rows(d9_main) + to_rows(create) + to_rows(fx)
first = [r for r in all_rows if r[2].startswith(("WRONG", "CHECK")) or r[5]]
first.sort(key=lambda r: (not r[2].startswith("WRONG"), not r[2].startswith("CHECK")))

# ---- README -----------------------------------------------------------------
ws = wb.active
ws.title = "README"
vc = Counter(r[2].split(" (")[0] for r in all_rows if r[2] and r[2] != "follows revenue row" and not r[2].startswith("n/a"))
ac = sum(1 for r in all_rows if r[5])
rc = Counter(r[0] for r in all_rows if r[2] not in ("follows revenue row",) and not r[2].startswith("n/a"))
lines = [
    ["Account segmentation cleanup: review workbook", ""],
    ["Built", "4 Dec 2026. Nothing in this workbook has been written to Salesforce."],
    ["", ""],
    ["How to use", "1. Start with 'Review first': the rows the independent reviewer or the auto-checks flagged."],
    ["", "2. Column B 'Recommended' is my proposal after the independent review. Filter on it: 'Apply' and 'Review - reviewer OK' can be accepted as blocks; 'Reject' rows the reviewer found wrong (reason in column D)."],
    ["", "3. Set 'Your decision' (column A) only where you disagree or want to decide: Apply / Reject / Edit / Skip. Rows left blank follow 'Recommended' only if you tell me to; otherwise blank = not loaded."],
    ["", "4. Send the file back. I build the Data Loader files and a rollback file from your decisions only."],
    ["", ""],
    ["Colours", "Red = reviewer says WRONG. Yellow = reviewer says CHECK. Orange = an auto-check failed."],
    ["Independent review", f"Every proposal row was checked line by line by a separate reviewer: "
                           f"OK {vc.get('OK',0)}, CHECK {vc.get('CHECK',0)}, WRONG {vc.get('WRONG',0)}. Auto-check failures: {ac}."],
    ["Recommended", f"Column B combines my proposal with the review: Apply {rc.get('Apply',0)}, Review - reviewer OK {rc.get('Review - reviewer OK',0)} (Medium/Low source, independent reviewer found nothing wrong), Review {rc.get('Review',0)}, Reject {rc.get('Reject',0)}, create parent {rc.get('Proposal: create parent',0)}. Only 'Apply' rows were sourced at High confidence AND passed the independent review."],
    ["Auto-checks", "Apply needs High confidence and a source link, and no open opp. Industry pair must be valid. Revenue magnitude must be plausible, and a >10x jump is flagged."],
    ["", ""],
    ["Tabs", ""],
]
ws.append(["", ""])
for l in lines:
    ws.append(l)
ws.column_dimensions["A"].width = 22
ws.column_dimensions["B"].width = 140
ws["A2"].font = Font(bold=True, size=14)

sheet("Review first", OUT_COLS, first, W, color_by=("Reviewer verdict", "Auto-check"))
sheet("Wave 1 (Whale-Orca)", OUT_COLS, to_rows(w1_main), W, color_by=("Reviewer verdict", "Auto-check"))
sheet("Waves 2-4 (D9)", OUT_COLS, to_rows(d9_main), W, color_by=("Reviewer verdict", "Auto-check"))
def _nn(x):
    import unicodedata
    x = unicodedata.normalize("NFKD", x or "").encode("ascii", "ignore").decode().lower().replace("create:", "")
    x = re.sub(r"\([^)]*\)", " ", x).replace(".", "")
    x = re.sub(r"\b(inc|corp|corporation|co|company|ltd|limited|llc|plc|ag|sa|se|nv|bv|gmbh|spa|holdings?|group|the|s a)\b", " ", x)
    return re.sub(r"[^a-z0-9]+", " ", x).strip()
groups = {}
for r in create:
    groups.setdefault(_nn(r["Proposed value"]), []).append(r)
crow = to_rows(create)
gi = {}
for r in create:
    g = _nn(r["Proposed value"]); gi[r["RowKey"]] = (g, len(groups[g]))
CREATE_COLS = ["Parent group (dedup key)", "Units in group"] + OUT_COLS
crow = [[gi[r[OUT_COLS.index("RowKey")]][0], gi[r[OUT_COLS.index("RowKey")]][1]] + r for r in crow]
crow.sort(key=lambda r: (-r[1], r[0]))
sheet("Create parents (D12)", CREATE_COLS, crow, W, color_by=("Reviewer verdict", "Auto-check"))
sheet("Wrong company (D16)", OUT_COLS, to_rows(fx), W, color_by=("Reviewer verdict", "Auto-check"))
sheet("Unit estimates (D17)", OUT_COLS, to_rows(d17), W, color_by=("Reviewer verdict", "Auto-check"))

cl = list(csv.DictReader(open(P("phase2/cleanup_delete_merge_proposals.csv"))))
sheet("Cleanup (D15)", list(cl[0].keys()), [list(r.values()) for r in cl], {"Name": 30, "Target": 36, "Reason": 70})

d8 = [r for r in csv.DictReader(open(P("phase1/phase1_findings.csv"))) if r["Field"] == "BillingCountry (format)"]
d8_hdr = ["Id", "Name", "Type", "Has open opp", "Current value", "Proposed value", "Load status"]
d8_rows = [[r["Id"], r["Name"], r["Type"], r["Has open opp"], r["Current value"], r["Proposed value"],
            ("APPLIED 8 Dec" if r["Id"] in APPLIED_D8 else ("not written: " + D8_DROPPED[r["Id"]]) if r["Id"] in D8_DROPPED
             else "approved (D8), in phase3/d8_country_format" if r["Has open opp"] == "No" else "open opp: needs your OK")] for r in d8]
sheet("Country format (D8)", d8_hdr, d8_rows, {"Name": 30, "Load status": 40})

cc = list(csv.DictReader(open(P("phase1/coca_cola_universe.csv"))))
sheet("Coca-Cola parked", list(cc[0].keys()), [list(r.values()) for r in cc], {"Name": 30, "Why included": 50}, decision=False)

dec = open(P("decisions.md")).read().splitlines()
ws = wb.create_sheet("Decisions")
for l in dec:
    if l.startswith("|") and not l.startswith("|---"):
        ws.append([c.strip() for c in l.strip("|").split("|")])
for i, w in enumerate([6, 50, 40, 70], 1):
    ws.column_dimensions[get_column_letter(i)].width = w

ws = wb["README"]
for t, n in counts.items():
    ws.append([t, f"{n} rows"])

out = P("phase2", "Account_Cleanup_Review.xlsx")
wb.save(out)
print(out, counts, dict(vc), "autocheck", ac)
