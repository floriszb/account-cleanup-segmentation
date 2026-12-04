"""Shared loaders and definitions for the account segmentation cleanup.

All inputs are raw Salesforce query results saved as JSON in DATA_DIR
(pulled read-only through the Salesforce MCP connector).
"""
import base64
import glob
import json
import os
import re
from collections import defaultdict
from datetime import date, datetime

DATA_DIR = os.environ.get("DATA_DIR", "/tmp/claude-0/s/669807506238/scratchpad/data")
TODAY = date(2026, 12, 4)

RETAIL_SUBS = {
    "Grocery & Food Retail",
    "Fashion, Apparel & Footwear",
    "Hardlines & Home Improvement",
    "E-commerce & Marketplace",
    "Restaurants/QSR",
}

LYRIC_INDUSTRIES = [
    "Consumer Products", "Retail & Distribution", "Pharma & Life Sciences",
    "Process Manufacturing", "Discrete Manufacturing", "High-tech & Electronics",
    "Logistics & 3PL", "Energy & Utilities", "Telecommunications", "Out of ICP",
]

# Sub-Industry -> controlling Industry, decoded from the PicklistValueInfo.ValidFor
# bitmaps in the org (4 Dec 2026). Each sub-industry is valid under exactly one industry.
_VALIDFOR = {
    "Semiconductors": "BAAA", "Packaging & Paper": "EAAA", "Parcel & Post": "AgAA",
    "Food & Ingredients": "EAAA", "Contract & Outsourced Manufacturing": "CAAA",
    "Oil & Gas": "AQAA", "Out of ICP": "AEAA", "Aerospace & Defense": "CAAA",
    "Asset-Based Carriers": "AgAA", "Wireless/Mobile Network": "AIAA",
    "Electronics Manufacturing": "BAAA", "Industrial & Heavy Equipment": "CAAA",
    "Grocery & Food Retail": "QAAA", "Metals & Mining": "EAAA",
    "Home & Personal Care & Beauty": "gAAA", "Medical Devices & Supply": "IAAA",
    "Freight Forwarding & 3PL": "AgAA", "Data Center & AI Infrastructure": "BAAA",
    "Wireline/Cable & Broadband": "AIAA", "Auto & Auto Suppliers": "CAAA",
    "Cement & Building Materials": "EAAA", "Technology & IT": "BAAA",
    "Hardlines & Home Improvement": "QAAA", "Distributors": "QAAA",
    "Food & Beverages": "gAAA", "Fashion, Apparel & Footwear": "QAAA",
    "Restaurants/QSR": "QAAA", "Pharmaceutical & Biotech": "IAAA",
    "Chemicals & Materials": "EAAA", "Food Distribution": "QAAA",
    "E-commerce & Marketplace": "QAAA", "Renewables": "AQAA",
    "ISP / Internet Services": "AIAA", "Professional & Industrial Tools": "CAAA",
    "Consumer Electronics": "gAAA", "Home & Furnishings": "gAAA",
    "Conventional Power & Utilities": "AQAA", "Consumer Health": "gAAA",
    "Vaccines": "IAAA",
}


def _decode(vf):
    raw = base64.b64decode(vf)
    out = []
    for i, ind in enumerate(LYRIC_INDUSTRIES):
        if raw[i // 8] & (0x80 >> (i % 8)):
            out.append(ind)
    return out


SUB_TO_IND = {s: _decode(v) for s, v in _VALIDFOR.items()}

LEFT_USERS = {"Gunther Martin", "Richie Estrella", "Patrick Searles"}

MODELING_TOOLS = {"Coupa (formerly LLamasoft)", "Optilogic", "AIMMS"}  # AnyLogic: no Competitor record


def load_records(pattern):
    recs = []
    for f in sorted(glob.glob(os.path.join(DATA_DIR, pattern))):
        with open(f) as fh:
            recs.extend(json.load(fh)["records"])
    return recs


def g(rec, path):
    cur = rec
    for p in path.split("."):
        if cur is None:
            return None
        cur = cur.get(p)
    return cur


def tier(rev):
    if not rev:
        return "Unclassified"
    if rev < 1e9:
        return "Plankton"
    if rev < 5e9:
        return "Swordfish"
    if rev < 1e10:
        return "Orca"
    return "Whale"


def strategy(industry, sub, rev):
    """Proposed Strategy__c formula, evaluated in Python."""
    if industry == "Out of ICP":
        return "Out of scope"
    if sub in RETAIL_SUBS and rev and rev < 5e9:
        return "No focus"
    t = tier(rev)
    return {"Whale": "Surround", "Orca": "Surround", "Swordfish": "Replace",
            "Plankton": "None"}.get(t, "")


def norm_domain(url):
    if not url:
        return ""
    u = url.strip().lower()
    u = re.sub(r"^[a-z]+://", "", u)
    u = u.split("/")[0].split("?")[0].split("#")[0]
    u = re.sub(r"^www\d?\.", "", u)
    return u.strip(".")


# second-level-domain helpers -------------------------------------------------
_MULTI_TLDS = {"co.uk", "com.br", "com.au", "co.jp", "com.mx", "co.in", "com.cn", "co.kr",
               "com.tr", "co.za", "com.ar", "com.sg", "com.hk", "co.nz", "com.tw", "com.co",
               "co.id", "com.my", "com.pe", "com.ph", "com.vn", "co.th", "ac.uk", "org.uk"}


def split_domain(d):
    parts = d.split(".")
    if len(parts) >= 3 and ".".join(parts[-2:]) in _MULTI_TLDS:
        return ".".join(parts[:-2]), ".".join(parts[-2:])
    if len(parts) >= 2:
        return ".".join(parts[:-1]), parts[-1]
    return d, ""


def root_label(d):
    """'shop.amazon.co.uk' -> 'amazon'"""
    host, _ = split_domain(d)
    return host.split(".")[-1] if host else ""


CCTLD_COUNTRY = {
    "de": "Germany", "fr": "France", "uk": "United Kingdom", "co.uk": "United Kingdom",
    "nl": "Netherlands", "it": "Italy", "es": "Spain", "ch": "Switzerland", "se": "Sweden",
    "dk": "Denmark", "no": "Norway", "fi": "Finland", "be": "Belgium", "at": "Austria",
    "pl": "Poland", "ie": "Ireland", "pt": "Portugal", "jp": "Japan", "co.jp": "Japan",
    "cn": "China", "com.cn": "China", "kr": "South Korea", "co.kr": "South Korea",
    "in": "India", "co.in": "India", "au": "Australia", "com.au": "Australia",
    "br": "Brazil", "com.br": "Brazil", "mx": "Mexico", "com.mx": "Mexico", "ca": "Canada",
    "tr": "Turkey", "com.tr": "Turkey", "za": "South Africa", "co.za": "South Africa",
    "ae": "United Arab Emirates", "sa": "Saudi Arabia", "sg": "Singapore", "com.sg": "Singapore",
    "tw": "Taiwan", "com.tw": "Taiwan", "hk": "Hong Kong", "com.hk": "Hong Kong",
    "nz": "New Zealand", "co.nz": "New Zealand", "ar": "Argentina", "com.ar": "Argentina",
    "cl": "Chile", "co": "Colombia", "com.co": "Colombia", "pe": "Peru", "com.pe": "Peru",
    "id": "Indonesia", "co.id": "Indonesia", "my": "Malaysia", "com.my": "Malaysia",
    "th": "Thailand", "co.th": "Thailand", "vn": "Vietnam", "com.vn": "Vietnam",
    "ph": "Philippines", "com.ph": "Philippines", "cz": "Czechia", "hu": "Hungary",
    "ro": "Romania", "gr": "Greece", "il": "Israel", "ru": "Russia", "lu": "Luxembourg",
}

# Country normalisation: code or variant -> full English name.
COUNTRY_CODES = {
    "US": "United States", "USA": "United States", "U.S.": "United States", "U.S.A.": "United States",
    "United states": "United States", "United States of America": "United States",
    "CA": "Canada", "MX": "Mexico", "BR": "Brazil", "AR": "Argentina", "CL": "Chile", "CO": "Colombia",
    "PE": "Peru", "EC": "Ecuador", "UY": "Uruguay", "PY": "Paraguay", "BO": "Bolivia", "VE": "Venezuela",
    "CR": "Costa Rica", "PA": "Panama", "GT": "Guatemala", "HN": "Honduras", "SV": "El Salvador",
    "DO": "Dominican Republic", "TT": "Trinidad and Tobago", "BM": "Bermuda",
    "GB": "United Kingdom", "UK": "United Kingdom", "IE": "Ireland", "NL": "Netherlands",
    "The Netherlands": "Netherlands", "DE": "Germany", "FR": "France", "MC": "Monaco", "ES": "Spain",
    "IT": "Italy", "BE": "Belgium", "LU": "Luxembourg", "SE": "Sweden", "NO": "Norway", "DK": "Denmark",
    "FI": "Finland", "IS": "Iceland", "CH": "Switzerland", "LI": "Liechtenstein", "AT": "Austria",
    "PT": "Portugal", "GR": "Greece", "PL": "Poland", "CZ": "Czechia", "Czech Republic": "Czechia",
    "SK": "Slovakia", "HU": "Hungary", "RO": "Romania", "BG": "Bulgaria", "HR": "Croatia",
    "SI": "Slovenia", "RS": "Serbia", "BA": "Bosnia and Herzegovina", "UA": "Ukraine", "EE": "Estonia",
    "LV": "Latvia", "LT": "Lithuania", "ZA": "South Africa", "NG": "Nigeria", "KE": "Kenya",
    "MW": "Malawi", "MU": "Mauritius", "MA": "Morocco", "EG": "Egypt", "TR": "Turkey",
    "Türkiye": "Turkey", "IL": "Israel", "JO": "Jordan", "IR": "Iran", "AE": "United Arab Emirates",
    "UAE": "United Arab Emirates", "SA": "Saudi Arabia", "QA": "Qatar", "KW": "Kuwait", "OM": "Oman",
    "KR": "South Korea", "Korea, Republic of": "South Korea", "Korea": "South Korea", "CN": "China",
    "JP": "Japan", "IN": "India", "SG": "Singapore", "AU": "Australia", "NZ": "New Zealand",
    "HK": "Hong Kong", "TW": "Taiwan", "BD": "Bangladesh", "MY": "Malaysia", "TH": "Thailand",
    "ID": "Indonesia", "PH": "Philippines", "VN": "Vietnam", "Viet Nam": "Vietnam", "PK": "Pakistan",
    "LK": "Sri Lanka", "RU": "Russia", "Russian Federation": "Russia", "BH": "Bahrain", "BS": "Bahamas",
    "KY": "Cayman Islands", "JM": "Jamaica", "PR": "Puerto Rico", "GH": "Ghana", "TZ": "Tanzania",
    "CY": "Cyprus", "MT": "Malta", "KZ": "Kazakhstan", "UZ": "Uzbekistan",
}

STANDARD_COUNTRIES = set(COUNTRY_CODES.values()) | {
    "Brazil", "United Kingdom", "Puerto Rico", "Bahrain", "Ghana", "Tanzania", "Cyprus", "Malta",
}


def norm_country(c):
    if not c:
        return ""
    c = c.strip()
    return COUNTRY_CODES.get(c, COUNTRY_CODES.get(c.upper(), c))


def load_accounts():
    accs = load_records("acc_*.json")
    for a in accs:
        a["_dom"] = norm_domain(a.get("Website"))
        a["_rev"] = a.get("AnnualRevenue") or 0
        a["_tier"] = tier(a["_rev"])
    return accs


def parse_date(s):
    if not s:
        return None
    return datetime.strptime(s[:10], "%Y-%m-%d").date()
