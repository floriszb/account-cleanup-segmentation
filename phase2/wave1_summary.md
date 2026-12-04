# Wave 1 proposals: first research pass (4 Dec 2026)

**STOP. Nothing has been written to Salesforce.** To apply rows, set `Action = Apply` on the rows you approve in `phase2/wave1_proposals.csv` and send it back. Phase 3 then builds Data Loader files and a rollback file from those rows only.

## What was researched

The pass covered 850 Wave 1 prospects (≥$5B, Coca-Cola parked): the ones the desk screen flagged, plus those whose revenue is a shared bulk estimate or a round-billion placeholder. It used web search and fetches only, with no Clay credits.

**The pass is incomplete.** Web search allows 200 searches per turn, shared across all agents, and that ran out after about 15–55 companies per batch. The agents then used Wikipedia pages where they could. **482 of the 850 accounts got nothing usable** and are marked `Needs research`.

Rules applied to the agents' output (`scripts/phase2_wave.py`):
- A revenue value needs a source link.
- A country, industry or parent needs a source link **and** High or Medium confidence. When the search budget ran out, the agents filled some values from memory; all of those were dropped.
- Revenue is proposed only when it differs from Salesforce by more than 10%. The research never puts group revenue on a unit.
- A parent is proposed only if the parent already exists as a Salesforce account. No accounts are created.
- Apply only for High confidence. These always go to Review instead:
  - accounts with an open opp;
  - accounts whose website points to another company (20, e.g. Cleveland-Cliffs → arcelormittal.com, Phillips 66 → dcpmidstream.com);
  - currency-converted revenue within 15% of a tier line.
- Revenue_Data_Source__c is set to `Reported` for a High or Medium source and `Estimate` for a Low one.

## Proposal file: `phase2/wave1_proposals.csv` (1,002 rows)

| Field | Apply (High) | Review | Needs research |
|---|---|---|---|
| AnnualRevenue (+ Revenue_Data_Source__c) | 20 | 44 | 165 (unit with only group revenue published) |
| ParentId | 24 | 66 | 49 (parent has no account in Salesforce) |
| Lyric Industry / Sub-Industry | 1 | 69 | |
| BillingCountry | 3 | 15 | |
| Nothing found | | | 482 |

**Tier changes from revenue (16):**
- Whale → Orca: Sanofi Pasteur, Diageo NA, Lineage, Pepkor, Gucci, Shaw.
- Orca/Whale → Swordfish: Panasonic (India unit), Sonepar Deutschland, Lactalis Iberia, Ahlstrom-Munksjö, Triumph Group, Posti, Thales Australia, Cooley.
- Orca → Whale: Primark, KIOXIA.

**Strategy changes (9):**
- Surround → Replace: Posti, Ahlstrom-Munksjö, Panasonic, Sonepar Deutschland, Triumph, Thales Australia, Lactalis Iberia.
- Surround → Out of scope: UK Ministry of Defence, Cognizant Life Sciences Manufacturing.

**Parents ready to apply:** Opel and Fiat Professional France → Stellantis; Kaufland → Schwarz Group; Sam's Club → Walmart; Berry Global → Amcor; DAF → PACCAR; Collins Aerospace and Raytheon → RTX; McKesson Canada → McKesson; and others.

**Records that look like the wrong company or a duplicate** (Review; worth a look by hand):
- "United Technologies" ×2 (now RTX; one has the Pratt & Whitney website)
- "Mobile Internet Service" (= Hyundai Mobis)
- Two "Philips" records (one with the Signify website)
- Cleveland-Cliffs carrying ArcelorMittal's website and revenue
- Collins Aerospace ×2
- Junk: "Test", "Student", "Self", "Recipes", a LinkedIn group

## To finish Wave 1 I need one of these

1. **Clay** for the 482 + 165 open accounts. All of them are Whale/Orca, which your research order allows. Rough cost: 1 credit per company lookup, about 650 of the 2,000 budget. Clay gives a revenue estimate, HQ and parent; Clay revenue is an estimate, so it would come in as Low/Review.
2. **More web research passes.** If the search limit resets per turn, I can run it in 200-search rounds, about 4–5 more. If the limit is per session, only you can raise it (`CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` in the environment). I have not changed any settings.
3. **Stop here for Wave 1.** Apply what is approved and leave the rest as Needs research.

Raw research (one row per account, with every agent's notes) is in `phase2/research_raw/`.
