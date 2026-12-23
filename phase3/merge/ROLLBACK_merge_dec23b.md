# Merges 23 Dec 2026 (second set)

merge_dec23b.apex (confirmed by Floris: dissolved / merged):
| Loser | Survivor | Notes |
|---|---|---|
| Sumitomo Rubber USA 001bV000017G5qWQAS ($8.10B, srigroup.co.jp, no contacts/opps) | Sumitomo Rubber Industries 001bV00001VpwzYQAR (its parent, $8.06B Reported) | US unit dissolved; no Sumitomo Rubber North America account exists. |
| BradyPLUS 001bV000015aO8DQAU ($1.23B, bradyplus.com, 1 contact: Eric Cohen, waxie.com) | Imperial Dade 001bV000017Fw66QAC ($1.65B, imperialdade.com, 6 contacts) | Merged Mar 2026 (Kelso / Bain Capital). Contact moves to Imperial Dade. |

merge_fluminense.apex (run only if approved):
| Companhia Fluminense de Refrigerantes 001bV000018yJ8VQAU (cocacola.com, $43.00B, BillingCountry Malawi, 1 contact "nnn jjj" jason@cocacola.com) | The Coca-Cola Company 001bV000015YHw4QAG | Record carries TCCC's website, revenue and contact; the bottler itself was absorbed into Coca-Cola FEMSA in 2013. ParentId copy removed from the Apex so TCCC does not get FEMSA as parent. |

Undo: losers stay in the recycle bin for 15 days.

## Update 23 Dec: deletes instead of merges (approved by Floris)
- Companhia Fluminense de Refrigerantes | Coca-Cola 001bV000018yJ8VQAU: DELETED (with its contact 003bV0000161OR2QAM "nnn jjj", jason@cocacola.com, owner Senthil Kalairaja). Last values: Prospect, owner Floris Bakker, parent Coca-Cola FEMSA 001bV000015aNvwQAE, AnnualRevenue 43004000000, website cocacola.com, BillingCountry Malawi, Consumer Products / Food & Beverages, Ownership Subsidiary. merge_fluminense.apex is obsolete.
- Sumitomo Rubber USA 001bV000017G5qWQAS: DELETED (no contacts, opps or children). Last values: Prospect, owner Floris Bakker, parent Sumitomo Rubber Industries 001bV00001VpwzYQAR, AnnualRevenue 8097636949, website srigroup.co.jp, United States, Discrete Manufacturing.
- merge_dec23b.apex now only needed for BradyPLUS -> Imperial Dade (the Sumitomo pair is skipped automatically once the record is deleted).
Restore: Recycle Bin within 15 days (undelete brings back the account and its contact).
