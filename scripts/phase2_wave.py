"""Phase 2: turn web-research results into a proposal CSV for one wave.

Usage: python3 scripts/phase2_wave.py <wave> <research_dir>
Reads <research_dir>/out_*.csv (one row per account, from the research agents)
and writes phase2/wave<wave>_proposals.csv in the agreed column format.

Rules
- Only fields we may write: AnnualRevenue (+ Revenue_Data_Source__c), BillingCountry,
  Lyric_Industry__c, Lyric_Sub_Industry__c, ParentId.
- Confidence H/M/L from the research maps to High/Medium/Low.
- Action: High -> Apply, Medium/Low -> Review, nothing found -> Needs research.
  Accounts with an open opportunity are always Review. Parked Coca-Cola accounts are skipped.
- Revenue is proposed only when it differs from the current value by more than 10%.
- A parent is proposed only if the parent company already exists as an account
  (matched on normalised name); otherwise Needs research (we never create accounts).
"""
import csv, glob, os, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from common import load_accounts, load_records, strategy, tier, norm_country, SUB_TO_IND

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WAVE, RDIR = sys.argv[1], sys.argv[2]
CONF = {"H": "High", "M": "Medium", "L": "Low"}
WEAK_HOSTS = r"wikipedia\.|linkedin\.|seekingalpha\.|nasdaq\.com|finviz\.|macrotrends\.|stockanalysis\.|companiesmarketcap\.|zoominfo\.|growjo\.|craft\.co|rocketreach\.|zippia\.|prtimes\.|cbinsights\."
APPROX = r"\b(nearly|approaching|more than|surpass\w*|lower bound|floor|projection|projected|forecast|expected|run-rate|over \$)"

accs = load_accounts()
byid = {a["Id"]: a for a in accs}
open_opp = {o["AccountId"] for o in load_records("opp.json") if not o["IsClosed"]}
parked = {r["Id"] for r in csv.DictReader(open(os.path.join(ROOT, "phase1/coca_cola_universe.csv")))
          if r["Status"] == "Parked: Coca-Cola"}

SUFFIX = re.compile(r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|llc|plc|ag|sa|se|nv|bv|"
                    r"gmbh|spa|s\.a|ab|asa|oyj|holdings?|group|the|limited|participacoes|nv|kk|co ltd)\b\.?", re.I)


def nn(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\([^)]*\)", " ", s).replace(".", "")
    s = re.sub(r"[^\w\s&]", " ", s)
    return re.sub(r"\s+", " ", SUFFIX.sub(" ", s)).strip()


by_norm = defaultdict(list)
for a in accs:
    by_norm[nn(a["Name"])].append(a)


def find_parent(name, self_id):
    """Return (account, note). Prefer a prospect/customer with a revenue figure."""
    cands = [a for a in by_norm.get(nn(name), []) if a["Id"] != self_id]
    if not cands:
        return None, "parent not in Salesforce"
    cands.sort(key=lambda a: (-(a["_rev"] or 0)))
    note = "" if len(cands) == 1 else f"{len(cands)} accounts match; picked the largest"
    return cands[0], note


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


GROUPS = (("revenue_usd_bn", "revenue_url", "revenue_conf", ("revenue_fy",), False),
          ("hq_country", "country_url", "country_conf", (), True),
          ("lyric_industry", "industry_url", "industry_conf", ("lyric_sub_industry",), True),
          ("parent_name", "parent_url", "parent_conf", ("is_unit",), True))


def clean(r):
    """'Do not guess'. Revenue counts with any source link (Low = estimate site).
    Country, industry and parent count only with a source link AND High/Medium
    confidence; agents filled Low values from memory when the search budget ran out."""
    for val, url, conf, extra, need_hm in GROUPS:
        ok = (r.get(url) or "").strip().startswith("http")
        if need_hm and (r.get(conf) or "").strip().upper() not in ("H", "M"):
            ok = False
        if not ok:
            r[val] = ""
            for e in extra:
                if e != "revenue_fy":
                    r[e] = ""
    return r


# Round 1 files sit in RDIR, later rounds in RDIR/r2, RDIR/r3, ... A later round
# overrides a field group only where it found a sourced value.
files = sorted(glob.glob(os.path.join(RDIR, "out_*.csv"))) + sorted(glob.glob(os.path.join(RDIR, "r*", "out_*.csv")))
merged = {}
for f in files:
    for r in csv.DictReader(open(f)):
        r = clean(r)
        if r["Id"] not in merged:
            merged[r["Id"]] = r
            continue
        m = merged[r["Id"]]
        for val, url, conf, extra, _ in GROUPS:
            if (r.get(val) or "").strip():
                for k in (val, url, conf) + extra:
                    m[k] = r.get(k, "")
        if (r.get("is_unit") or "").strip():
            m["is_unit"] = r["is_unit"]
        if (r.get("note") or "").strip():
            m["note"] = ((m.get("note") or "") + " | " + r["note"]).strip(" |")  # keep every round's note
rows = list(merged.values())
# Never put the parent's HQ country on a subsidiary
for r in rows:
    if re.search(r"(group|parent)('s)? (hq|headquarters|base)|country (is|= ?) ?(the )?(group|parent)", r.get("note") or "", re.I):
        r["hq_country"] = ""
# Never put group revenue on a unit: drop revenue where the note says the figure is a total
for r in rows:
    if (r.get("is_unit") or "").upper() == "Y" and re.search(r"revenue is [^;.]*\btotal\b", r.get("note") or "", re.I):
        r["revenue_usd_bn"] = ""
        r["note"] = (r.get("note") or "") + " [group total dropped: unit]"

out, C = [], Counter()
for r in rows:
    a = byid.get(r["Id"])
    if not a or a["Id"] in parked:
        continue
    C["accounts"] += 1
    note = (r.get("note") or "").strip()
    if "junk" in note.lower():
        C["junk"] += 1
    oo = a["Id"] in open_opp
    ind, sub, rev = a.get("Lyric_Industry__c"), a.get("Lyric_Sub_Industry__c"), a["_rev"]
    old_strat = strategy(ind, sub, rev)

    # values after all proposed changes, for the New strategy column
    n_ind, n_sub, n_rev = ind, sub, rev
    props = []  # (field, current, proposed, url, conf, action, note)

    # the record's website points elsewhere -> identity unclear -> never Apply
    # also: agent says a source link was guessed or needs checking
    web_mismatch = bool(re.search(r"website|guess|verify|without opening", note, re.I))
    if web_mismatch:
        C["website_identity_unclear"] += 1

    def act(conf, url=""):
        if oo or web_mismatch or re.search(r"not found|not verified|unverified|unconfirmed", note, re.I):
            return "Review"
        if conf == "High" and re.search(WEAK_HOSTS, url or "", re.I):
            return "Review"  # High needs the company's own site or a filing, not a reprint/aggregator
        return {"High": "Apply"}.get(conf, "Review")

    defunct = bool(re.search(r"\bdefunct\b|liquidat|ceased operations|wound down|wind-down|bankrupt", note, re.I))

    # revenue ---------------------------------------------------------------
    rb = fnum(r.get("revenue_usd_bn"))
    rc = CONF.get((r.get("revenue_conf") or "").strip().upper(), "Low")
    _yrs = [int(y) for y in re.findall(r"(20\d\d)", r.get("revenue_fy") or "")]
    if rb and _yrs and max(_yrs) < 2023:  # a figure older than 2023 is not current: treat as not found
        note = f"[stale figure FY{max(_yrs)} ({rb:.2f}bn) not used] " + note
        rb = None
        C["revenue_stale_dropped"] += 1
    if rb and rb > 0 and defunct:
        props.append(("AnnualRevenue", f"{rev:.0f}" if rev else "", "", r.get("revenue_url"), "Low", "Review",
                      "company looks defunct per research; no revenue change proposed - see cleanup list. " + note))
        rb = None
    if rb and rb > 0:
        new = round(rb * 1e9)
        if not rev or abs(new - rev) / rev > 0.10:
            n_rev = new
            fy = r.get("revenue_fy") or ""
            ra = act(rc, r.get("revenue_url"))
            yrs = [int(y) for y in re.findall(r"(20\d\d)", (r.get("revenue_fy") or ""))]
            if ra == "Apply" and (not yrs or max(yrs) < 2024):
                ra, note = "Review", note + " [fiscal year missing or before 2024]"
                C["revenue_stale_to_review"] += 1
            if ra == "Apply" and re.search(APPROX, note, re.I):
                ra, note = "Review", note + " [approximate or lower-bound figure]"
                C["revenue_approx_to_review"] += 1
            fx = bool(re.search(r"\b(EUR|GBP|JPY|INR|SGD|RMB|CNY|CAD|SEK|ZAR|KRW|CHF|AUD|DKK|NOK|BRL|MXN|HKD|TWD)\b", note))
            near = any(abs(new - b) / b < 0.15 for b in (1e9, 5e9, 1e10))
            extra = ""
            if fx and near and ra == "Apply":
                ra, extra = "Review", " [converted at an approximate rate and within 15% of a tier line: check the rate]"
                C["revenue_fx_near_boundary"] += 1
            props.append(("AnnualRevenue", f"{rev:.0f}" if rev else "", str(new), r.get("revenue_url"), rc,
                          ra, f"FY {fy}; tier {tier(rev)} -> {tier(new)}. {note}".strip() + extra))
            props.append(("Revenue_Data_Source__c", a.get("Revenue_Data_Source__c") or "",
                          "Estimate" if rc == "Low" else "Reported", r.get("revenue_url"), rc, ra,
                          "goes with the revenue change"))
            C["revenue_change"] += 1
            if tier(new) != tier(rev):
                C["revenue_tier_change"] += 1
                if new < 5e9:
                    C["revenue_drops_below_5bn"] += 1
    elif (r.get("is_unit") or "").upper() == "Y" or re.search(r"group revenue|group-level|group only|only group|group figure|parent revenue|parent's revenue|parent-level|group total", note, re.I):
        if rev:
            # The unit publishes no revenue of its own, so the figure it carries is (almost always)
            # its group's. Proposal: clear it; the unit's weight then shows through Parent Tier.
            n_rev = 0
            props.append(("AnnualRevenue (clear: unit carries group revenue)", f"{rev:.0f}", "", "", "Medium", "Review",
                          "unit of a larger group with no published revenue of its own; the current figure is the group's "
                          "(or unsupported). Clear it and link the unit to its parent; Parent Tier shows the group's size. " + note))
            props.append(("Revenue_Data_Source__c", a.get("Revenue_Data_Source__c") or "", "Unknown", "", "Medium", "Review",
                          "goes with clearing the revenue"))
            C["revenue_clear_unit"] += 1
        else:
            props.append(("AnnualRevenue", "", "", "", "Low", "Needs research",
                          "only group revenue found; unit's own revenue not published. " + note))
            C["revenue_needs_research"] += 1

    # country ---------------------------------------------------------------
    hc = norm_country((r.get("hq_country") or "").strip())
    cc = CONF.get((r.get("country_conf") or "").strip().upper(), "Low")
    if hc and hc != norm_country(a.get("BillingCountry")):
        props.append(("BillingCountry", a.get("BillingCountry") or "", hc, r.get("country_url"), cc, act(cc, r.get("country_url")), ""))
        C["country_change"] += 1

    # industry --------------------------------------------------------------
    li, ls = (r.get("lyric_industry") or "").strip(), (r.get("lyric_sub_industry") or "").strip()
    ic = CONF.get((r.get("industry_conf") or "").strip().upper(), "Low")
    if li and ls and (li, ls) != (ind, sub):
        if li not in SUB_TO_IND.get(ls, []):
            C["industry_pair_invalid"] += 1
        else:
            n_ind, n_sub = li, ls
            pr_act = act(ic, r.get("industry_url"))
            props.append(("Lyric_Industry__c / Lyric_Sub_Industry__c", f"{ind} / {sub}", f"{li} / {ls}",
                          r.get("industry_url"), ic, pr_act, ""))
            C["industry_change"] += 1

    # parent ----------------------------------------------------------------
    if (r.get("is_unit") or "").upper() == "Y" and (r.get("parent_name") or "").strip():
        pn = r["parent_name"].strip()
        pc = CONF.get((r.get("parent_conf") or "").strip().upper(), "Low")
        cur = (a.get("Parent") or {}).get("Name") or ""
        p, pnote = find_parent(pn, a["Id"])
        if p and p["Id"] != a.get("ParentId"):
            props.append(("ParentId", cur, f"{p['Id']} ({p['Name']})", r.get("parent_url"), pc, act(pc, r.get("parent_url")),
                          (pnote + "; " if pnote else "") + f"research says parent: {pn}"))
            C["parent_change"] += 1
        elif not p and cur:
            props.append(("ParentId", cur, f"(research says: {pn})", r.get("parent_url"), pc, "Review",
                          f"account already has parent '{cur}'; research names '{pn}', which is not in Salesforce. Check which is right."))
        elif not p:
            props.append(("ParentId (create parent account)", cur, f"CREATE: {pn}", r.get("parent_url"), pc,
                          "Proposal: create parent",
                          f"parent '{pn}' has no account in Salesforce. D12: proposed new account, then link this unit to it."))
            C["parent_not_in_sf"] += 1

    new_strat = strategy(n_ind, n_sub, n_rev)
    if not n_rev and n_ind != "Out of ICP":
        pid = a.get("ParentId")
        for fld, cur, prop, *_ in props:
            if fld == "ParentId" and re.match(r"001\w{15}", prop or ""):
                pid = prop.split(" ")[0]
        if pid and pid in byid:
            pa = byid[pid]
            new_strat = strategy(pa.get("Lyric_Industry__c"), pa.get("Lyric_Sub_Industry__c"), pa["_rev"])
            new_strat = f"{new_strat} (from parent)" if new_strat else ""
        elif any(f.startswith("ParentId (create") for f, *_ in props):
            new_strat = "(from parent, once created)"
    if new_strat.replace(" (from parent)", "") != old_strat:
        C["strategy_change"] += 1
    if not props and not any((r.get(k) or "").strip() for k in ("revenue_usd_bn", "hq_country", "lyric_industry")):
        props.append(("(all)", "", "", "", "Low", "Needs research", note or "nothing found"))
        C["nothing_found"] += 1
    for fld, cur, prop, url, conf, action, pnote in props:
        wv = WAVE
        if WAVE == "D9":  # per-account wave for the bulk-estimate research
            wv = {"Swordfish": "3", "Plankton": "4"}.get(a["_tier"], "1")
            if wv == "3" and ind == "Consumer Products":
                wv = "2"
        out.append([a["Id"], a["Name"], a.get("Type") or "", "Yes" if oo else "No", wv, fld, cur, prop,
                    url or "", conf, old_strat, new_strat, action, pnote])
        C["rows_" + action] += 1

os.makedirs(os.path.join(ROOT, "phase2"), exist_ok=True)
path = os.path.join(ROOT, f"phase2/wave{WAVE}_proposals.csv")
with open(path, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Id", "Name", "Type", "Has open opp", "Wave", "Field", "Current value", "Proposed value",
                "Source link", "Confidence", "Old strategy", "New strategy", "Action", "Note"])
    w.writerows(out)
C["rows"] = len(out)
print(path)
print(dict(sorted(C.items())))
