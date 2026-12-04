"""Phase 0 backup + Phase 1 read-only audit.

Reads the JSON pulls in DATA_DIR, writes:
  phase0/backup_20261204.csv
  phase1/phase1_findings.csv      (proposal-format list: hygiene + parked + candidates)
  phase1/coca_cola_universe.csv
  phase1/book_size_by_owner.csv
  phase1/counts.json              (every number used in the report)
"""
import csv
import json
import os
import re
from collections import Counter, defaultdict
from datetime import timedelta

from common import *  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P0 = os.path.join(ROOT, "phase0")
P1 = os.path.join(ROOT, "phase1")
os.makedirs(P0, exist_ok=True)
os.makedirs(P1, exist_ok=True)

A = load_accounts()
byid = {a["Id"]: a for a in A}
opps = load_records("opp.json")
sl = load_records("sl.json")
cm = load_records("cm.json")
camp = load_records("camp.json")

C = {}  # counts

# ---------------------------------------------------------------- Phase 0 backup
BACKUP_COLS = ["Id", "Name", "Type", "OwnerId", "ParentId", "AnnualRevenue", "Revenue_Data_Source__c",
               "BillingCountry", "Website", "Lyric_Industry__c", "Lyric_Sub_Industry__c", "Target_List__c",
               "Account_Tier__c", "Account_Region__c", "TAM_Bucket__c", "Account_Growth_Strategist__c"]
with open(os.path.join(P0, "backup_20261204.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(BACKUP_COLS)
    for a in sorted(A, key=lambda x: x["Id"]):
        row = []
        for c in BACKUP_COLS:
            v = a.get(c)
            if c == "AnnualRevenue" and v is not None:
                v = f"{v:.0f}"
            row.append("" if v is None else v)
        w.writerow(row)
C["backup_rows"] = len(A)

# ---------------------------------------------------------------- helpers
GENERIC_LABELS = {"global", "group", "corporate", "corp", "about", "www", "en", "us", "investors", "careers",
                  "jobs", "home", "site", "web", "online", "shop", "store", "company", "inc", "info"}
open_opp_acc = defaultdict(list)
all_opp_acc = defaultdict(list)
won_acc = set()
for o in opps:
    all_opp_acc[o["AccountId"]].append(o)
    if not o["IsClosed"]:
        open_opp_acc[o["AccountId"]].append(o)
    if o["IsWon"]:
        won_acc.add(o["AccountId"])

children = defaultdict(list)
for a in A:
    if a.get("ParentId"):
        children[a["ParentId"]].append(a["Id"])


def descendants(i):
    out, stack = [], [i]
    while stack:
        x = stack.pop()
        for c in children.get(x, []):
            out.append(c)
            stack.append(c)
    return out


SUFFIX = re.compile(r"[,.]?\s+(inc|incorporated|llc|l\.l\.c|ltd|limited|gmbh|ag|sa|s\.a|nv|n\.v|bv|b\.v|plc|corp|"
                    r"corporation|co|company|group|holdings?|s\.p\.a|spa|ab|as|a/s|oy|oyj|kk|k\.k|pte|pty|sas|srl|"
                    r"s\.r\.l|se|lp|l\.p)\.?$", re.I)


def norm_name(n):
    n = (n or "").lower().strip()
    n = n.replace("&", "and")
    prev = None
    while prev != n:
        prev = n
        n = SUFFIX.sub("", n).strip(" ,.")
    n = re.sub(r"^the\s+", "", n)
    return re.sub(r"[^a-z0-9]+", " ", n).strip()



# ---------------------------------------------------------------- Coca-Cola universe (rule 12)
CC_NAME = re.compile(r"coca[\s\-]*cola|\bcoke\b|\btccc\b|\bcona\b|fairlife|bodyarmor|\babarta\b", re.I)
CC_DOM = re.compile(r"coca-?cola|(^|\.)coke|ccbcc|ccep\.|swirecc|cchbc|ccbj|ccbagroup|hccb|eccbc|cokecanada|libertycoke", re.I)
CC_MANUAL = {  # bottlers whose name/domain does not say Coca-Cola
    "Nigerian Bottling": "Coca-Cola HBC bottler in Nigeria",
    # D4, confirmed by Floris on 4 Dec 2026:
    "Reyes Holdings": "added on Floris's instruction (D4)",
    "Arca Continental": "added on Floris's instruction (D4)",
    "Niagara Bottling": "added on Floris's instruction (D4)",
    "Pepsi Bottling Ventures": "added on Floris's instruction (D4)",
}
CC_POSSIBLE = re.compile(r"arca continental|embotelladora andina|coca-cola icecek|reyes holdings|bottling", re.I)

cc_ids = {}
for a in A:
    why = []
    if CC_NAME.search(a["Name"] or ""):
        why.append("name")
    if a["_dom"] and CC_DOM.search(a["_dom"]):
        why.append("domain")
    if a["Name"] in CC_MANUAL:
        why.append("known bottler: " + CC_MANUAL[a["Name"]])
    if why:
        cc_ids[a["Id"]] = ", ".join(why)
for i in list(cc_ids):
    for d in descendants(i):
        cc_ids.setdefault(d, "in hierarchy under " + byid[i]["Name"])
cc_possible = [a for a in A if a["Id"] not in cc_ids and CC_POSSIBLE.search(a["Name"] or "")]
C["coca_cola_universe"] = len(cc_ids)

with open(os.path.join(P1, "coca_cola_universe.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Id", "Name", "Type", "Owner", "Parent", "AnnualRevenue", "Website", "Why included", "Status"])
    for i, why in sorted(cc_ids.items(), key=lambda kv: byid[kv[0]]["Name"].lower()):
        a = byid[i]
        w.writerow([i, a["Name"], a["Type"], g(a, "Owner.Name"), g(a, "Parent.Name") or "",
                    f"{a['_rev']:.0f}" if a["_rev"] else "", a.get("Website") or "", why, "Parked: Coca-Cola"])
    for a in cc_possible:
        w.writerow([a["Id"], a["Name"], a["Type"], g(a, "Owner.Name"), g(a, "Parent.Name") or "",
                    f"{a['_rev']:.0f}" if a["_rev"] else "", a.get("Website") or "",
                    "name suggests bottler, not confirmed as Coca-Cola", "NOT included - please confirm"])

# ---------------------------------------------------------------- waves
def wave(a):
    if a["Type"] != "Prospect":
        return "Other type"
    if a["Id"] in cc_ids:
        return "Parked"
    t = a["_tier"]
    sub = a.get("Lyric_Sub_Industry__c")
    if t in ("Whale", "Orca"):
        return "1"
    if t == "Swordfish":
        if sub in RETAIL_SUBS:
            return "4"
        if a.get("Lyric_Industry__c") == "Consumer Products":
            return "2"
        return "3"
    if t == "Plankton":
        return "4"
    return "No revenue"


for a in A:
    a["_wave"] = wave(a)
    a["_openopp"] = a["Id"] in open_opp_acc

P = [a for a in A if a["Type"] == "Prospect"]
C["accounts_total"] = len(A)
C["by_type"] = dict(Counter(a["Type"] or "(blank)" for a in A))
C["waves"] = dict(Counter(a["_wave"] for a in P))
C["wave1_in_icp"] = sum(1 for a in P if a["_wave"] == "1" and a.get("Lyric_Industry__c") != "Out of ICP")

# ---------------------------------------------------------------- findings list
FIND_COLS = ["Id", "Name", "Type", "Has open opp", "Wave", "Field", "Current value", "Proposed value",
             "Source link", "Confidence", "Old strategy", "New strategy", "Action"]
findings = []


def add(a, field, current="", proposed="", action="Hygiene: report", source="Salesforce", conf=""):
    findings.append({
        "Id": a["Id"], "Name": a["Name"], "Type": a["Type"] or "", "Has open opp": "Yes" if a["_openopp"] else "No",
        "Wave": a["_wave"], "Field": field, "Current value": current, "Proposed value": proposed,
        "Source link": source, "Confidence": conf,
        "Old strategy": strategy(a.get("Lyric_Industry__c"), a.get("Lyric_Sub_Industry__c"), a["_rev"]),
        "New strategy": "", "Action": action,
    })


for i in cc_ids:
    add(byid[i], "Coca-Cola universe", cc_ids[i], "", "Parked: Coca-Cola")

notcc = [a for a in A if a["Id"] not in cc_ids]
Pn = [a for a in P if a["Id"] not in cc_ids]

# ---------------------------------------------------------------- 1. missing fields
def missing(rows):
    return {
        "revenue": sum(1 for a in rows if not a["_rev"]),
        "country": sum(1 for a in rows if not a.get("BillingCountry")),
        "website": sum(1 for a in rows if not a.get("Website")),
        "lyric_industry": sum(1 for a in rows if not a.get("Lyric_Industry__c")),
        "sub_industry": sum(1 for a in rows if not a.get("Lyric_Sub_Industry__c")),
        "industry_or_sub_missing": sum(1 for a in rows if not a.get("Lyric_Industry__c") or not a.get("Lyric_Sub_Industry__c")),
    }


C["missing_all"] = missing(A)
C["missing_prospects"] = missing(P)
C["missing_prospects_excl_cc"] = missing(Pn)
for a in Pn:
    if not a.get("Lyric_Industry__c") or not a.get("Lyric_Sub_Industry__c"):
        add(a, "Lyric_Industry__c / Lyric_Sub_Industry__c",
            f"{a.get('Lyric_Industry__c') or '(blank)'} / {a.get('Lyric_Sub_Industry__c') or '(blank)'}",
            "to propose in wave (Fill rule)", "Needs research")
    if not a["_rev"]:
        add(a, "AnnualRevenue", "(blank)", "", "Needs research")

# ---------------------------------------------------------------- 2. industry pairs
invalid_pair, industry_only, sub_only = [], [], []
for a in notcc:
    ind, sub = a.get("Lyric_Industry__c"), a.get("Lyric_Sub_Industry__c")
    if ind and sub and ind not in SUB_TO_IND.get(sub, []):
        invalid_pair.append(a)
        add(a, "Hygiene: invalid Industry/Sub-Industry pair", f"{ind} / {sub}",
            f"Sub-Industry '{sub}' is only valid under {SUB_TO_IND.get(sub)}", "Review")
C["invalid_pair"] = len(invalid_pair)

# heuristic 'looks wrong' candidates (review in waves, never applied from this)
RULES = [
    ("name says pharma/bio, industry not Pharma", re.compile(r"pharma|biotech|therapeutic|biolog|vaccin", re.I),
     lambda a: a.get("Lyric_Industry__c") not in ("Pharma & Life Sciences", "Out of ICP")),
    ("name says logistics/freight, industry not Logistics", re.compile(r"logistic|freight|shipping|transport|trucking", re.I),
     lambda a: a.get("Lyric_Industry__c") not in ("Logistics & 3PL", "Out of ICP")),
    ("name says oil/energy/power, industry not Energy", re.compile(r"\boil\b|petrol|energ|\bpower\b|utilit|\bgas\b", re.I),
     lambda a: a.get("Lyric_Industry__c") not in ("Energy & Utilities", "Out of ICP")),
    ("name says bank/insurance/consulting/university/hospital, still in ICP",
     re.compile(r"\bbank|insurance|consult|universit|hospital|capital partners|advisors?\b|\blaw\b|attorneys", re.I),
     lambda a: a.get("Lyric_Industry__c") not in ("Out of ICP",)),
    ("name says foods/beverage, industry not CP/Process/Food Distribution/Grocery",
     re.compile(r"\bfoods?\b|beverage|brew|dairy|bakery|snack", re.I),
     lambda a: a.get("Lyric_Sub_Industry__c") not in ("Food & Beverages", "Food & Ingredients", "Food Distribution",
                                                    "Grocery & Food Retail", "Restaurants/QSR")),
    ("standard Industry = Retail but Lyric Industry not Retail & Distribution", None,
     lambda a: a.get("Industry") == "Retail" and a.get("Lyric_Industry__c") not in ("Retail & Distribution", None)),
]
looks_wrong = Counter()
for a in Pn:
    if a["_wave"] not in ("1", "2", "3") and not a["_openopp"]:
        continue
    for label, rx, cond in RULES:
        if (rx is None or rx.search(a["Name"] or "")) and cond(a):
            looks_wrong[label] += 1
            add(a, "Industry check candidate: " + label,
                f"{a.get('Lyric_Industry__c')} / {a.get('Lyric_Sub_Industry__c')}", "", "Review", conf="")
C["industry_looks_wrong_candidates_w1to3"] = dict(looks_wrong)

# ---------------------------------------------------------------- 3. subsidiaries with parent-level revenue
rev_groups = defaultdict(list)
for a in notcc:
    if a["_rev"] >= 1e8:
        rev_groups[round(a["_rev"])].append(a)
same_rev = {k: v for k, v in rev_groups.items() if len(v) > 1}
same_rev_accts = [a for v in same_rev.values() for a in v]
C["same_revenue_groups"] = len(same_rev)
C["same_revenue_accounts"] = len(same_rev_accts)


def first_word(a):
    w = norm_name(a["Name"]).split()
    return w[0] if w and len(w[0]) >= 4 else None


def related(a, b):
    if a.get("ParentId") == b["Id"] or b.get("ParentId") == a["Id"]:
        return True
    ra, rb = root_label(a["_dom"]), root_label(b["_dom"])
    if ra and ra == rb and len(ra) > 2 and ra not in GENERIC_LABELS:
        return True
    fa, fb = first_word(a), first_word(b)
    return bool(fa and fa == fb)


rel_ids, unrel_ids = set(), set()
for k, v in same_rev.items():
    for a in v:
        if any(related(a, b) for b in v if b["Id"] != a["Id"]):
            rel_ids.add(a["Id"])
        else:
            unrel_ids.add(a["Id"])
C["same_revenue_related_accounts"] = len(rel_ids)
C["same_revenue_unrelated_accounts"] = len(unrel_ids)
C["same_revenue_unrelated_groups"] = sum(1 for v in same_rev.values() if all(a["Id"] in unrel_ids for a in v))
for k, v in same_rev.items():
    names = "; ".join(x["Name"] for x in v[:6]) + (" ..." if len(v) > 6 else "")
    for a in v:
        if a["Id"] in rel_ids:
            add(a, "AnnualRevenue (same revenue as a related account - likely parent revenue)", f"{k:.0f}",
                f"shared with: {names}", "Needs research")
        else:
            add(a, "Hygiene: same revenue to the dollar as unrelated companies (bulk estimate)", f"{k:.0f}",
                f"shared with: {names}", "Hygiene: report")

child_ge_parent = []
for a in notcc:
    p = byid.get(a.get("ParentId") or "")
    if p and p["_rev"] and a["_rev"] and a["_rev"] >= 0.9 * p["_rev"]:
        child_ge_parent.append(a)
        add(a, "AnnualRevenue (child >= 90% of parent)", f"{a['_rev']:.0f} (parent {p['Name']} {p['_rev']:.0f})",
            "unit's own revenue, or clear + 'Unit of parent, no own revenue'", "Needs research")
C["child_revenue_ge_parent"] = len(child_ge_parent)

# ---------------------------------------------------------------- 4. country format and region
GEO_WORDS = r"(usa|u\.s\.|us|canada|mexico|brazil|brasil|uk|u\.k\.|united kingdom|germany|deutschland|france|italia|italy|" \
            r"spain|espa[ñn]a|india|china|japan|korea|australia|singapore|uae|middle east|emea|apac|asia|europe|" \
            r"latam|latin america|north america|africa|nordic|benelux|netherlands|nederland|belgium|switzerland|" \
            r"austria|poland|turkey|t[üu]rkiye|philippines|indonesia|vietnam|thailand|malaysia|chile|argentina|" \
            r"colombia|peru|south africa|nigeria|egypt|saudi|international|global|americas|ireland|sweden|norway|" \
            r"denmark|finland|portugal|greece|israel|new zealand|hong kong|taiwan)"
GEO_RX = re.compile(r"(\s[-–|(,]\s*|\s)" + GEO_WORDS + r"\)?\s*$", re.I)

fmt = Counter()
nonstd = []
for a in notcc:
    c = a.get("BillingCountry")
    if not c:
        continue
    n = norm_country(c)
    if n != c:
        nonstd.append(a)
        fmt[c] += 1
        if a["Type"] == "Prospect" or a["_openopp"]:
            add(a, "BillingCountry (format)", c, n, "Apply", "Country code mapping", "High")
C["country_nonstandard"] = len(nonstd)
C["country_nonstandard_values"] = dict(fmt.most_common(25))
C["region_unclassified_with_country"] = sum(1 for a in notcc if a.get("BillingCountry") and a.get("Account_Region__c") == "Unclassified")

tld_mismatch = []
for a in notcc:
    if not a["_dom"] or not a.get("BillingCountry"):
        continue
    _, tld = split_domain(a["_dom"])
    exp = CCTLD_COUNTRY.get(tld)
    if exp and norm_country(a["BillingCountry"]) != exp:
        tld_mismatch.append(a)
        if a["_wave"] in ("1", "2", "3") or a["_openopp"]:
            add(a, "BillingCountry vs website country", a["BillingCountry"], f"website TLD suggests {exp}", "Needs research")
C["country_vs_tld_mismatch"] = len(tld_mismatch)
C["region_distribution_prospects"] = dict(Counter(a.get("Account_Region__c") for a in Pn))

# ---------------------------------------------------------------- 5. duplicates and parent/child
dom_groups = defaultdict(list)
for a in notcc:
    if a["_dom"]:
        dom_groups[a["_dom"]].append(a)
dup_dom = {d: v for d, v in dom_groups.items() if len(v) > 1}
C["dup_domain_groups"] = len(dup_dom)
C["dup_domain_accounts"] = sum(len(v) for v in dup_dom.values())
for d, v in dup_dom.items():
    names = "; ".join(f"{x['Name']} ({x['Type']})" for x in v[:6])
    for a in v:
        add(a, "Hygiene: Duplicates (same website domain)", d, f"group: {names}", "Duplicate")

name_groups = defaultdict(list)
for a in notcc:
    nn = norm_name(a["Name"])
    if nn:
        name_groups[nn].append(a)
dup_name = {n: v for n, v in name_groups.items() if len(v) > 1}
C["dup_name_groups"] = len(dup_name)
C["dup_name_accounts"] = sum(len(v) for v in dup_name.values())
for n, v in dup_name.items():
    names = "; ".join(f"{x['Name']} ({x['Type']})" for x in v[:6])
    for a in v:
        add(a, "Hygiene: Duplicates (same name after removing Inc/LLC/...)", n, f"group: {names}", "Duplicate")

# likely parent/child with no ParentId: name = <other account name> + geo/division words, or same root domain label
by_norm = {}
for a in notcc:
    by_norm.setdefault(norm_name(a["Name"]), a)
root_groups = defaultdict(list)
for a in notcc:
    r = root_label(a["_dom"])
    if r and len(r) > 2 and r not in GENERIC_LABELS:
        root_groups[r].append(a)

likely_child = {}
for a in notcc:
    if a.get("ParentId"):
        continue
    nm = a["Name"] or ""
    m = GEO_RX.search(nm)
    base = None
    if m:
        base = norm_name(nm[:m.start()])
    if not base:
        parts = re.split(r"\s+[-–|]\s+", nm)
        if len(parts) > 1:
            base = norm_name(parts[0])
    cand = by_norm.get(base) if base else None
    if cand and cand["Id"] != a["Id"]:
        likely_child[a["Id"]] = (cand, "name = parent name + country/division")
        continue
    r = root_label(a["_dom"])
    grp = root_groups.get(r, [])
    if len(grp) > 1 and a["_rev"]:
        bigger = [x for x in grp if x["Id"] != a["Id"] and x["_rev"] > a["_rev"] and not x.get("ParentId")]
        if bigger:
            p = max(bigger, key=lambda x: x["_rev"])
            if a["_dom"] != p["_dom"]:
                likely_child[a["Id"]] = (p, f"same domain root '{r}' as a larger account")
C["likely_child_no_parent"] = len(likely_child)
C["likely_child_no_parent_5bplus"] = sum(1 for i in likely_child if byid[i]["_rev"] >= 5e9)
C["geo_name_no_parent"] = sum(1 for a in notcc if not a.get("ParentId") and GEO_RX.search(a["Name"] or ""))
C["geo_name_no_parent_5bplus"] = sum(1 for a in notcc if not a.get("ParentId") and a["_rev"] >= 5e9 and GEO_RX.search(a["Name"] or ""))
for i, (p, why) in likely_child.items():
    a = byid[i]
    add(a, "ParentId (likely child, no parent)", "(blank)", f"{p['Name']} ({p['Id']})", "Review",
        "Salesforce: " + why, "Low")
for a in notcc:
    if not a.get("ParentId") and GEO_RX.search(a["Name"] or "") and a["Id"] not in likely_child:
        add(a, "Hygiene: Hierarchy (country/division in name, no parent)", a["Name"], "", "Hygiene: report")

C["accounts_with_parent"] = sum(1 for a in A if a.get("ParentId"))
# parent that is itself a child
C["parent_is_child"] = sum(1 for a in A if a.get("ParentId") and byid.get(a["ParentId"], {}).get("ParentId"))

# ---------------------------------------------------------------- 6. retail under $5B
retail_small = [a for a in Pn if a.get("Lyric_Sub_Industry__c") in RETAIL_SUBS and a["_rev"] and a["_rev"] < 5e9]
C["retail_prospects_under_5b"] = len(retail_small)
C["retail_prospects_under_5b_by_sub"] = dict(Counter(a["Lyric_Sub_Industry__c"] for a in retail_small))
C["retail_prospects_under_5b_incl_cc"] = sum(1 for a in P if a.get("Lyric_Sub_Industry__c") in RETAIL_SUBS and a["_rev"] and a["_rev"] < 5e9)
C["retail_prospects_under_5b_by_tier"] = dict(Counter(a["_tier"] for a in retail_small))
C["retail_prospects_no_revenue"] = sum(1 for a in Pn if a.get("Lyric_Sub_Industry__c") in RETAIL_SUBS and not a["_rev"])

# ---------------------------------------------------------------- distributions
C["prospects_by_tier"] = dict(Counter(a["_tier"] for a in Pn))
C["prospects_by_industry"] = dict(Counter(a.get("Lyric_Industry__c") or "(blank)" for a in Pn))
C["prospects_by_region"] = dict(Counter(a.get("Account_Region__c") for a in Pn))
C["prospects_by_strategy_now"] = dict(Counter(strategy(a.get("Lyric_Industry__c"), a.get("Lyric_Sub_Industry__c"), a["_rev"]) or "(blank)" for a in Pn))
tix = defaultdict(Counter)
for a in Pn:
    tix[a["_tier"]][a.get("Lyric_Industry__c") or "(blank)"] += 1
C["prospects_tier_x_industry"] = {k: dict(v) for k, v in tix.items()}
tir = defaultdict(Counter)
for a in Pn:
    tir[a["_tier"]][a.get("Account_Region__c")] += 1
C["prospects_tier_x_region"] = {k: dict(v) for k, v in tir.items()}

# baseline comparison (3 Dec numbers)
C["baseline"] = {
    "accounts": (10377, len(A)),
    "no_revenue": (196, sum(1 for a in A if not a["_rev"])),
    "no_lyric_industry": (152, sum(1 for a in A if not a.get("Lyric_Industry__c"))),
    "out_of_icp": (204, sum(1 for a in A if a.get("Lyric_Industry__c") == "Out of ICP")),
    "with_parent": (81, C["accounts_with_parent"]),
    "retail_prospects_under_5b": (1249, C["retail_prospects_under_5b_incl_cc"]),
}
C["baseline_prospects_variant"] = {
    "no_revenue": sum(1 for a in P if not a["_rev"]),
    "no_lyric_industry": sum(1 for a in P if not a.get("Lyric_Industry__c")),
    "out_of_icp": sum(1 for a in P if a.get("Lyric_Industry__c") == "Out of ICP"),
    "retail_prospects_under_5b_incl_no_revenue": sum(1 for a in P if a.get("Lyric_Sub_Industry__c") in RETAIL_SUBS and (a["_rev"] or 0) < 5e9),
}

# ---------------------------------------------------------------- open opportunity accounts (rule 2)
oo = [byid[i] for i in open_opp_acc if i in byid]
C["open_opp_accounts"] = len(oo)
C["open_opp_accounts_missing_ind_or_sub"] = sum(1 for a in oo if not a.get("Lyric_Industry__c") or not a.get("Lyric_Sub_Industry__c"))
ooi = [a for a in oo if a.get("Lyric_Industry__c") == "Out of ICP"]
C["open_opp_out_of_icp"] = [a["Name"] for a in ooi]
for a in ooi:
    add(a, "Hygiene: Out of ICP with an open opportunity", "Out of ICP", "", "Hygiene: report")
C["open_opp_accounts_by_type"] = dict(Counter(a["Type"] or "(blank)" for a in oo))
C["open_opp_accounts_parked_cc"] = sum(1 for a in oo if a["Id"] in cc_ids)

# ---------------------------------------------------------------- Hygiene checks 3-15
# 3. Account type
C["h3_empty_type"] = sum(1 for a in A if not a["Type"])
for a in A:
    if not a["Type"]:
        add(a, "Hygiene: Account Type (empty)", "(blank)", "", "Hygiene: report")
pros_won = [a for a in P if a["Id"] in won_acc]
C["h3_prospect_with_closed_won"] = len(pros_won)
for a in pros_won:
    add(a, "Hygiene: Account Type (Prospect with closed-won opp)", "Prospect", "", "Hygiene: report")
with open(os.path.join(DATA_DIR, "customers_no_mssa.txt")) as fh:
    no_mssa = set(fh.read().split())
C["h3_customer_no_active_mssa"] = len(no_mssa)
C["h3_customer_no_active_mssa_excl_cc"] = len([i for i in no_mssa if i not in cc_ids])
for i in no_mssa:
    if i in byid and i not in cc_ids:
        add(byid[i], "Hygiene: Account Type (Customer, no active MSSA)", "Customer", "", "Hygiene: report")
comp_names = {c.lower() for c in ["Kinaxis", "o9 Solutions", "Blue Yonder", "Anaplan", "Logility", "OMP", "RELEX",
                                  "ToolsGroup", "Optilogic", "AIMMS", "River Logic", "Aera Technology", "e2open",
                                  "John Galt Solutions", "GAINSystems", "Slimstock", "Coupa", "Palantir", "SAS",
                                  "Manhattan Associates", "Board", "Daybreak", "KetteQ", "Pigment", "Auger", "Omnifold"]}
CONSULT = re.compile(r"deloitte|accenture|kpmg|pwc|pricewaterhouse|ernst\s*&?\s*young|\bey\b|capgemini|mckinsey|\bbain\b|"
                     r"boston consulting|\bbcg\b|grant thornton|infosys|wipro|tata consultancy|\btcs\b|cognizant|"
                     r"genpact|tiger analytics|consult|advisory|system integrator|slalom|bearingpoint|kearney|"
                     r"oliver wyman|chainalytics|guidehouse|protiviti", re.I)
mistyped = []
for a in P:
    n = (a["Name"] or "").lower()
    if n in comp_names or norm_name(a["Name"]) in {norm_name(x) for x in comp_names}:
        mistyped.append((a, "competitor"))
    elif CONSULT.search(a["Name"] or ""):
        mistyped.append((a, "consultancy / SI"))
C["h3_partner_consultancy_competitor_as_prospect"] = len(mistyped)
for a, why in mistyped:
    add(a, f"Hygiene: Account Type ({why} typed as Prospect)", "Prospect", "", "Hygiene: report")

# 4. names and basics
test_rx = re.compile(r"\btest\b|\bsample\b|\bdummy\b|do not use|\bdelete\b|\bxxx\b|\(sample\)", re.I)
tests = [a for a in A if test_rx.search(a["Name"] or "")]
caps = [a for a in A if re.sub(r"[^A-Za-z]", "", a["Name"] or "").isupper() and len(re.sub(r"[^A-Za-z]", "", a["Name"] or "")) > 5
        and " " in (a["Name"] or "").strip()]
C["h4_test_records"] = len(tests)
C["h4_all_caps_names"] = len(caps)
C["h4_missing_website"] = sum(1 for a in A if not a.get("Website"))
C["h4_country_nonstandard"] = C["country_nonstandard"]
for a in tests:
    add(a, "Hygiene: Names (test record)", a["Name"], "", "Hygiene: report")
for a in caps:
    add(a, "Hygiene: Names (all capitals)", a["Name"], "", "Hygiene: report")
for a in A:
    if not a.get("Website") and a["Id"] not in cc_ids:
        add(a, "Hygiene: Names and basics (missing website)", "(blank)", "", "Needs research" if a["Type"] == "Prospect" else "Hygiene: report")

# 6. ownership
inactive_owner = [a for a in A if g(a, "Owner.IsActive") is False]
C["h6_inactive_owner_all"] = len(inactive_owner)
C["h6_inactive_owner_prospect_1bplus"] = sum(1 for a in inactive_owner if a["Type"] == "Prospect" and a["_rev"] >= 1e9)
C["h6_inactive_owner_by_user"] = dict(Counter(g(a, "Owner.Name") for a in inactive_owner))
C["h6_owned_by_left_users"] = sum(1 for a in A if g(a, "Owner.Name") in LEFT_USERS)
gs_inactive = [a for a in A if a.get("Account_Growth_Strategist__c") and g(a, "Account_Growth_Strategist__r.IsActive") is False]
C["h6_inactive_growth_strategist"] = len(gs_inactive)
C["h6_patrick_growth_strategist"] = sum(1 for a in A if g(a, "Account_Growth_Strategist__r.Name") == "Patrick Searles")
for a in inactive_owner:
    add(a, "Hygiene: Ownership (inactive owner)", g(a, "Owner.Name"), "", "Hygiene: report")
for a in gs_inactive:
    add(a, "Hygiene: Ownership (inactive growth strategist)", g(a, "Account_Growth_Strategist__r.Name"), "", "Hygiene: report")
cust_on_gs = [a for a in A if a["Type"] == "Customer" and a.get("Account_Growth_Strategist__c")]
C["h6_customers_with_growth_strategist"] = len(cust_on_gs)
for a in cust_on_gs:
    add(a, "Hygiene: Ownership (Customer on a growth strategist list)", g(a, "Account_Growth_Strategist__r.Name"), "", "Hygiene: report")

# 7. book size
cut = TODAY - timedelta(days=90)
book = defaultdict(lambda: {"accounts": 0, "revenue": 0.0, "active": 0, "passive": 0, "whale_orca": 0, "owner_active": None})
for a in P:
    o = g(a, "Owner.Name") or "(none)"
    b = book[o]
    b["owner_active"] = g(a, "Owner.IsActive")
    b["accounts"] += 1
    b["revenue"] += a["_rev"]
    la = parse_date(a.get("LastActivityDate"))
    if a["_openopp"] or (la and la >= cut):
        b["active"] += 1
    else:
        b["passive"] += 1
    if a["_tier"] in ("Whale", "Orca"):
        b["whale_orca"] += 1
with open(os.path.join(P1, "book_size_by_owner.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Owner", "Owner active", "Prospect accounts", "Total revenue of accounts (USD bn)", "Whale+Orca",
                "Active (open opp or activity <=90d)", "Passive"])
    for o, b in sorted(book.items(), key=lambda kv: -kv[1]["accounts"]):
        w.writerow([o, b["owner_active"], b["accounts"], f"{b['revenue']/1e9:.1f}", b["whale_orca"], b["active"], b["passive"]])
C["h7_owners_with_prospects"] = len(book)

# 8. open pool candidates
pool = [a for a in Pn if a["_tier"] in ("Whale", "Orca") and not a.get("LastActivityDate") and a["Id"] not in all_opp_acc]
C["h8_whale_orca_no_activity_no_opp"] = len(pool)
for a in pool:
    add(a, "Hygiene: Whale/Orca, no activity ever and no opportunity (open pool candidate)", g(a, "Owner.Name"), "", "Hygiene: report")

# 9/10. target lists
tl = Counter()
on_list = set()
for a in A:
    if a.get("Target_List__c"):
        for v in a["Target_List__c"].split(";"):
            tl[v] += 1
        on_list.add(a["Id"])
C["h9_target_list_values"] = dict(tl)
bad_on_list = []
for i in on_list:
    a = byid[i]
    why = []
    if a["Type"] == "Customer":
        why.append("Customer")
    if a.get("Lyric_Industry__c") == "Out of ICP":
        why.append("Out of ICP")
    if a.get("Lyric_Sub_Industry__c") in RETAIL_SUBS and a["_rev"] and a["_rev"] < 5e9:
        why.append("retail under $5B")
    if a["_dom"] in dup_dom:
        why.append("duplicate domain")
    if why:
        bad_on_list.append(a)
        add(a, "Hygiene: Target list member that should not be on it", a["Target_List__c"], ", ".join(why), "Hygiene: report")
C["h9_bad_list_members"] = len(bad_on_list)
camp_acc = set()
for m in camp:
    acc = m.get("AccountId") or g(m, "Contact.AccountId") or g(m, "Lead.Matched_Account__c")
    if acc:
        camp_acc.add(acc)
C["q3_modeling_campaign_members"] = len(camp)
C["q3_modeling_campaign_accounts"] = len(camp_acc)
C["q3_modeling_campaign_members_no_account"] = sum(1 for m in camp if not (m.get("AccountId") or g(m, "Contact.AccountId") or g(m, "Lead.Matched_Account__c")))
wo_no_list = [a for a in Pn if a["_tier"] in ("Whale", "Orca") and a["Id"] not in on_list]
C["h10_whale_orca_on_no_list"] = len(wo_no_list)
C["h10_whale_orca_on_no_list_nor_q3_campaign"] = sum(1 for a in wo_no_list if a["Id"] not in camp_acc)

# 11. solution landscape
key = Counter((r["Account__c"], r["Competitor__c"], r["Use_Case__c"]) for r in sl)
dups = {k: n for k, n in key.items() if n > 1}
C["h11_sl_rows"] = len(sl)
C["h11_sl_accounts"] = len({r["Account__c"] for r in sl})
C["h11_sl_duplicate_keys"] = len(dups)
C["h11_sl_duplicate_accounts"] = len({k[0] for k in dups})
C["h11_sl_no_use_case"] = sum(1 for r in sl if not r.get("Use_Case__c"))
past = [r for r in sl if r.get("Renewal_Date_if_known__c") and parse_date(r["Renewal_Date_if_known__c"]) < TODAY]
C["h11_sl_renewal_past_rows"] = len(past)
C["h11_sl_renewal_past_accounts"] = len({r["Account__c"] for r in past})
C["h11_sl_with_renewal_date"] = sum(1 for r in sl if r.get("Renewal_Date_if_known__c"))
C["h11_sl_by_competitor_accounts"] = dict(Counter(n for n in {(r["Account__c"], g(r, "Competitor__r.Name")) for r in sl} for n in [n[1]]).most_common(15))
mod_acc = {r["Account__c"] for r in sl if g(r, "Competitor__r.Name") in MODELING_TOOLS}
C["h11_accounts_with_modeling_tool_row"] = len(mod_acc)
C["h11_sl_by_type"] = dict(Counter(g(r, "Account__r.Type") for r in sl))
for k in dups:
    a = byid.get(k[0])
    if a:
        add(a, "Hygiene: Solution Landscape duplicate row", f"competitor {k[1]} / {k[2]}", "", "Hygiene: report")
for r in past:
    a = byid.get(r["Account__c"])
    if a:
        add(a, "Hygiene: Solution Landscape renewal date in the past",
            f"{g(r,'Competitor__r.Name')} / {r['Use_Case__c']} / {r['Renewal_Date_if_known__c']}", "", "Hygiene: report")

# 12. SL vs competitor mentions
sl_pairs = {(r["Account__c"], r["Competitor__c"]) for r in sl}
cm_pairs = defaultdict(set)
IGNORE = {"No Competitor / None / NA", "Unknown"}
for m in cm:
    acc = g(m, "Opportunity__r.AccountId")
    if acc and g(m, "Competitor__r.Name") not in IGNORE:
        cm_pairs[acc].add(m["Competitor__c"])
sl_by_acc = defaultdict(set)
for acc, comp in sl_pairs:
    sl_by_acc[acc].add(comp)
disagree = [acc for acc in cm_pairs if cm_pairs[acc] - sl_by_acc.get(acc, set())]
C["h12_accounts_with_cm"] = len(cm_pairs)
C["h12_accounts_cm_not_in_sl"] = len(disagree)
C["h12_cm_incumbent_rows"] = sum(1 for m in cm if m.get("Role_in_Deal__c") == "Incumbent")
for acc in disagree:
    a = byid.get(acc)
    if a:
        missing_c = cm_pairs[acc] - sl_by_acc.get(acc, set())
        names = {m["Competitor__c"]: g(m, "Competitor__r.Name") for m in cm}
        add(a, "Hygiene: Competitor on opportunity but not in Solution Landscape",
            "; ".join(sorted(names[c] for c in missing_c)), "", "Hygiene: report")

# 13. open opp completeness (per opportunity, reported at account level)
opp_has_cm = {g(m, "Opportunity__c") or m["Opportunity__c"] for m in cm if g(m, "Competitor__r.Name") not in ("Unknown",)}
h13 = Counter()
h13_acc = defaultdict(set)
for acc, ol in open_opp_acc.items():
    a = byid.get(acc)
    if not a:
        continue
    if not a.get("Lyric_Industry__c") or not a.get("Lyric_Sub_Industry__c"):
        h13_acc["industry"].add(acc)
    if not a["_rev"]:
        h13_acc["revenue"].add(acc)
    if g(a, "Owner.IsActive") is False:
        h13_acc["active owner"].add(acc)
    for o in ol:
        if o["Id"] not in opp_has_cm:
            h13["opps without competitor"] += 1
            h13_acc["competitor on the deal"].add(acc)
        if parse_date(o.get("CloseDate")) and parse_date(o["CloseDate"]) < TODAY:
            h13["opps with close date in the past"] += 1
            h13_acc["close date in the future"].add(acc)
        if not (o.get("NextStep") or "").strip():
            h13["opps without next step"] += 1
            h13_acc["next step"].add(acc)
        if o.get("Owner") and g(o, "Owner.IsActive") is False:
            h13["opps owned by inactive user"] += 1
C["h13_open_opps"] = sum(len(v) for v in open_opp_acc.values())
C["h13_opp_level"] = dict(h13)
C["h13_accounts_missing"] = {k: len(v) for k, v in h13_acc.items()}
for k, ids in h13_acc.items():
    for acc in ids:
        add(byid[acc], f"Hygiene: Open opportunity missing {k}", "", "", "Hygiene: report")

# 14. buying committee contacts
with open(os.path.join(DATA_DIR, "openopp_no_sc.txt")) as fh:
    no_sc = set(fh.read().split())
with open(os.path.join(DATA_DIR, "openopp_no_it.txt")) as fh:
    no_it = set(fh.read().split())
C["h14_open_opp_no_sc_leader"] = len(no_sc)
C["h14_open_opp_no_it_contact"] = len(no_it)
C["h14_open_opp_neither"] = len(no_sc & no_it)
for i in no_sc:
    if i in byid:
        add(byid[i], "Hygiene: Open opp, no supply chain leader contact (CSCO/SVP/VP/Head of Supply Chain)", "", "", "Hygiene: report")
for i in no_it:
    if i in byid:
        add(byid[i], "Hygiene: Open opp, no CIO or IT contact", "", "", "Hygiene: report")

# 15. whales/orcas with zero contacts
wo0 = load_records("wo_nocontacts.json")
C["h15_whale_orca_zero_contacts_all_types"] = len(wo0)
C["h15_whale_orca_zero_contacts_prospects"] = sum(1 for r in wo0 if byid.get(r["Id"], {}).get("Type") == "Prospect" and r["Id"] not in cc_ids)
for r in wo0:
    if r["Id"] in byid and r["Id"] not in cc_ids:
        add(byid[r["Id"]], "Hygiene: Whale/Orca with zero contacts", "", "", "Hygiene: report")

# 5 (hygiene) out of ICP + open opp already added
# ---------------------------------------------------------------- write findings
# Parked rows win: drop every non-parked row for Coca-Cola accounts
findings = [f for f in findings if f["Id"] not in cc_ids or f["Action"] == "Parked: Coca-Cola"]
with open(os.path.join(P1, "phase1_findings.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=FIND_COLS)
    w.writeheader()
    for f in sorted(findings, key=lambda x: (x["Wave"], x["Name"].lower(), x["Field"])):
        w.writerow(f)
C["findings_rows"] = len(findings)
C["findings_by_action"] = dict(Counter(f["Action"] for f in findings))
C["findings_by_field"] = dict(Counter(re.sub(r"\(.*", "", f["Field"]).strip() for f in findings).most_common())

with open(os.path.join(P1, "counts.json"), "w") as fh:
    json.dump(C, fh, indent=1, default=str)
print(json.dumps(C, indent=1, default=str))
