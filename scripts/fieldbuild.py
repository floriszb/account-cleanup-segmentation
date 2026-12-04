"""Generate the CustomField metadata (xmlRep envelopes) for the approved field spec.

Writes fieldbuild/NN_<Object>.<Field>.xml in build order and fieldbuild/plan.json.
Nothing is sent to Salesforce by this script.
"""
import json, os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "fieldbuild")
os.makedirs(OUT, exist_ok=True)
NS = 'xmlns="http://soap.sforce.com/2006/04/metadata"'


def env(inner):
    return f'<CustomObject {NS}><fields>{inner}</fields></CustomObject>'


def base(name, label, desc, help_):
    return (f"<fullName>{name}</fullName><label>{escape(label)}</label>"
            f"<description>{escape(desc)}</description><inlineHelpText>{escape(help_)}</inlineHelpText>")


def picklist_values(vals):
    return "".join(f"<value><fullName>{escape(v)}</fullName><default>false</default><label>{escape(l)}</label></value>"
                   for v, l in vals)


RETAIL = ["Grocery & Food Retail", "Fashion, Apparel & Footwear", "Hardlines & Home Improvement",
          "E-commerce & Marketplace", "Restaurants/QSR"]
retail_or = ",".join(f'ISPICKVAL(Lyric_Sub_Industry__c,"{s}")' for s in RETAIL)
STRATEGY = (f'IF(ISPICKVAL(Lyric_Industry__c,"Out of ICP"),"Out of scope",'
            f'IF(AND(OR({retail_or}),AnnualRevenue>0,AnnualRevenue<5000000000),"No focus",'
            f'IF(OR(ISBLANK(AnnualRevenue),AnnualRevenue=0),"",'
            f'IF(AnnualRevenue>=5000000000,"Surround",'
            f'IF(AnnualRevenue>=1000000000,"Replace","None")))))')

plan = []


def add(obj, name, inner, action="create", note=""):
    n = len(plan) + 1
    fn = f"{n:02d}_{obj}.{name}.xml"
    open(os.path.join(OUT, fn), "w").write(env(inner))
    plan.append({"step": n, "action": action, "type": "CustomField", "fullName": f"{obj}.{name}", "file": fn, "note": note})


SL = "Solution_Landscape__c"
# 1. Solution Landscape inputs ------------------------------------------------
add(SL, "Source__c", base("Source__c", "Source", "Where this tool fact came from. Drives trust in the roll-ups.",
    "How we know this account runs this tool.") +
    "<type>Picklist</type><required>false</required><valueSet><restricted>true</restricted><valueSetDefinition><sorted>false</sorted>" +
    picklist_values([(v, v) for v in ["HubSpot flag (checked)", "Web research", "Clay scan", "Opportunity", "Rep confirmed"]]) +
    "</valueSetDefinition></valueSet>")
add(SL, "Confirmed__c", base("Confirmed__c", "Confirmed", "Only confirmed rows count in the Account roll-ups (modeling/planning use cases, Has LlamaSoft/Optilogic, next renewal).",
    "Tick when the tool is confirmed (rep, opportunity or a sourced research hit).") +
    "<type>Checkbox</type><defaultValue>false</defaultValue>")
add(SL, "Is_Modeling_Tool__c", base("Is_Modeling_Tool__c", "Is Modeling Tool", "Set by the Solution Landscape flow from Competitor Counts As Modeling Tool. Do not edit by hand.",
    "Set automatically from the competitor.") + "<type>Checkbox</type><defaultValue>false</defaultValue>")
add(SL, "Tool_Name__c", base("Tool_Name__c", "Tool Name", "Copy of the competitor name, set by flow. Needed because roll-up filters cannot read the Competitor lookup.",
    "Set automatically from the competitor.") + "<type>Text</type><length>80</length><required>false</required>")
add(SL, "Archetype__c", base("Archetype__c", "Archetype", "Modeling, Planning or Frontier, set by flow from Use Case. Needed because roll-up filters cannot match use-case values that contain commas.",
    "Set automatically from the use case.") + "<type>Text</type><length>20</length><required>false</required>")
# 2. Competitor flag ----------------------------------------------------------
add("Competitor__c", "Counts_As_Modeling_Tool__c", base("Counts_As_Modeling_Tool__c", "Counts As Modeling Tool",
    "Ticked for real modeling tools (Coupa/LlamaSoft, Optilogic, AIMMS, AnyLogic). Excel and in-house builds stay unticked even though their domain is Modeling.",
    "Tick only for supply chain modeling software.") + "<type>Checkbox</type><defaultValue>false</defaultValue>")
# 3. Picklist value additions (read-modify-write of existing fields) ----------
plan.append({"step": len(plan) + 1, "action": "update", "type": "CustomField", "fullName": f"{SL}.Use_Case__c",
             "file": None, "note": "add value 'Unknown' to the existing restricted picklist (read-modify-write)"})
plan.append({"step": len(plan) + 1, "action": "update", "type": "CustomField", "fullName": "Account.Target_List__c",
             "file": None, "note": "add values: Modeling outbound; Q3 Modeling Campaign; Modeling Audience 2026-09; CPG Swordfish; LlamaSoft expiring"})
# 4. Account fields -------------------------------------------------------------
A = "Account"
add(A, "Strategy__c", base("Strategy__c", "Strategy", "Sales strategy from tier and retail rule (Sean's memo): Whale/Orca Surround, Swordfish Replace, Plankton None, retail under $5B No focus, Out of ICP Out of scope.",
    "Calculated. Fix revenue or industry to change it.") +
    f"<type>Text</type><formula><![CDATA[{STRATEGY}]]></formula><formulaTreatBlanksAs>BlankAsBlank</formulaTreatBlanksAs>")
add(A, "Parent_Tier__c", base("Parent_Tier__c", "Parent Tier", "Tier of the parent account (one level up), so units inherit their group's weight in list views.",
    "Calculated from the parent account.") +
    "<type>Text</type><formula><![CDATA[Parent.Account_Tier__c]]></formula><formulaTreatBlanksAs>BlankAsBlank</formulaTreatBlanksAs>")


def count(name, label, desc, filters):
    fi = "".join(f"<summaryFilterItems><field>{SL}.{f}</field><operation>equals</operation><value>{escape(v)}</value></summaryFilterItems>" for f, v in filters)
    add(A, name, base(name, label, desc, "Calculated from confirmed Solution Landscape rows.") +
        f"<type>Summary</type><summaryOperation>count</summaryOperation><summaryForeignKey>{SL}.Account__c</summaryForeignKey>{fi}")


count("Modeling_Use_Cases__c", "Modeling Use Cases", "Confirmed Solution Landscape rows whose use case is a Modeling use case.",
      [("Confirmed__c", "True"), ("Archetype__c", "Modeling")])
count("Planning_Use_Cases__c", "Planning Use Cases", "Confirmed Solution Landscape rows whose use case is a Planning use case.",
      [("Confirmed__c", "True"), ("Archetype__c", "Planning")])
count("LlamaSoft_Rows__c", "LlamaSoft Rows", "Hidden helper for Has LlamaSoft: confirmed rows for Coupa (formerly LLamasoft).",
      [("Confirmed__c", "True"), ("Tool_Name__c", "Coupa (formerly LLamasoft)")])
count("Optilogic_Rows__c", "Optilogic Rows", "Hidden helper for Has Optilogic: confirmed rows for Optilogic.",
      [("Confirmed__c", "True"), ("Tool_Name__c", "Optilogic")])
add(A, "Has_LlamaSoft__c", base("Has_LlamaSoft__c", "Has LlamaSoft", "TRUE when the account has a confirmed Coupa (formerly LLamasoft) row.",
    "Calculated from confirmed Solution Landscape rows.") +
    "<type>Checkbox</type><formula><![CDATA[LlamaSoft_Rows__c > 0]]></formula><formulaTreatBlanksAs>BlankAsZero</formulaTreatBlanksAs>")
add(A, "Has_Optilogic__c", base("Has_Optilogic__c", "Has Optilogic", "TRUE when the account has a confirmed Optilogic row.",
    "Calculated from confirmed Solution Landscape rows.") +
    "<type>Checkbox</type><formula><![CDATA[Optilogic_Rows__c > 0]]></formula><formulaTreatBlanksAs>BlankAsZero</formulaTreatBlanksAs>")
add(A, "Next_Tool_Renewal__c", base("Next_Tool_Renewal__c", "Next Tool Renewal", "Earliest renewal date across confirmed Solution Landscape rows. Can be in the past; filter reports on a future date.",
    "Earliest known renewal of a confirmed tool.") +
    f"<type>Summary</type><summaryOperation>min</summaryOperation><summarizedField>{SL}.Renewal_Date_if_known__c</summarizedField>"
    f"<summaryForeignKey>{SL}.Account__c</summaryForeignKey><summaryFilterItems><field>{SL}.Confirmed__c</field><operation>equals</operation><value>True</value></summaryFilterItems>")
add(A, "Target_List_Reviewed__c", base("Target_List_Reviewed__c", "Target List Reviewed", "Date the account's target lists were last reviewed.",
    "Set when you review this account's target lists.") + "<type>Date</type><required>false</required>")

json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=1)
for p in plan:
    print(p["step"], p["action"], p["fullName"], p["note"])
