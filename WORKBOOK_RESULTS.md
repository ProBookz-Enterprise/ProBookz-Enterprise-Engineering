# P00-W03: workbook P1 to P7 and negative tax

**Result: 28 cases, 43 runs, 43 match and 0 differ.** P1 to P5 match in the supplied app. P6 matches in part. P7 and negative tax are still waiting for a decision.

A match means the app gives the same number as the supplied workbook. The workbook values are historical and finance has not approved them. The old live system was not tested.

- Source: `ProBookz_SaaS_Source_Baseline_v1.0.0.zip`. The ZIP names no Git commit, so this is **not** a run of commit `f789e2ae`.
- Link to the commit: 74 of the 75 source files in the submitted Repomix match this ZIP in text. `web/package-lock.json` was left out of the Repomix.
- Tools: Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, PostgreSQL 16.16 (the instructions name 17).
- Data: synthetic only, in a throwaway local database. Date: 2026-12-28.
- The app code was not changed.

## P1 to P7

| Issue | Cases run | Result in the supplied app | Status |
| --- | --- | --- | --- |
| P1 Business-funded work counted the service fee as cash out | T12, T13, T14, T16, T17, T23, T24, T26 | Match | Reported fixed; the fault did not appear here |
| P2 Customer-card work lost the service fee and VAT | T15, T18 | Match | Reported fixed; the fault did not appear here |
| P3 Agent-card payable included our service charge | T19, T20, T21, T22 | Match | Reported fixed; the fault did not appear here |
| P4 Agent fee was left out of what we owe the agent | T10, T11, T21, T22 | Match, the fee is included | Reported fixed; the fault did not appear here. Finance confirmation pending (PB-D04) |
| P5 Rejected rows stayed in balances | T27, plus one bulk row and one invoice line rejected | Match, every checked figure fell to 0 | Reported fixed; the fault did not appear here |
| P6 VAT taxable and fee figures were wrong | T12 to T26 | Output VAT and taxable match in all 15. **Government fees could not be compared**, because the app's VAT report has no such figure | Reported fixed; partly checked. Finance approval pending (PB-D08) |
| P7 Fixed referral commission posts on unfinished work | One synthetic case in three states | See below | **OPEN decision, PB-D05** |

T12 to T26 were run twice each: by Quick entry, and by invoice plus work item. The others ran by Bulk entry. The settled part of T10 also matched: after collecting 1,090 and paying 975, both balances were 0 and business cash was 115.00.

## P7: what the app does now

| State of the work | Fixed commission of 20 | 10% commission | Profit before commission | Net |
| --- | --- | --- | --- | --- |
| Not finished | 20.00 | 0.00 | 0.00 | -20.00 |
| Finished | 20.00 | 10.00 | 100.00 | 70.00 |
| Rejected | 0.00 | 0.00 | 0.00 | 0.00 |

Fixed commission counts before the work is done. Percentage commission waits. Source: `api/src/ProBookz.Application/Ledger/Ledger.cs:217`.

The workbook case "PRO R05" is named in Set 04, but its figures are not in the supplied CSV files. **R05 is NOT_RUN.**

**Decision needed from the owner and finance:** should fixed commission count when the work is saved, or when it is completed?

## Negative tax: what the app does now

| Entry | Service | Discount | Bulk entry | Quick entry and invoice |
| --- | --- | --- | --- | --- |
| Case 1 | 50 | 100 | Saved: VAT -2.50, customer -52.50 | Refused, error 400 |
| Case 2 | 0 | 40 | Saved: VAT -2.00, customer -42.00 | Refused, error 400 |

Case 1 is the same -52.50 as in the P00 submission. Quick entry shows that total on the screen, but the server refuses to save it. See GAP-002 and GAP-010. With one normal sale of 100 added, the VAT report showed output VAT 2.50 and taxable 100.00. So output VAT includes the negative row but the taxable figure does not. Source: `api/src/ProBookz.Application/Ledger/Ledger.cs:262`.

**Decision needed from the owner and finance:** should this entry be refused everywhere, or allowed as a credit with its own VAT rule? (PB-D05, PB-D08)

## Files

- `evidence/P00_workbook/sales_vat_results.csv`: all 43 runs, expected and observed
- `evidence/P00_workbook/decision_and_defect_results.json`: P5, P7, negative tax and T10
- `evidence/P00_workbook/run_workbook_cases.py`: the script, to repeat the run on your commit

## Review (leave blank until signed)

| Role | Name | Decision | Date |
| --- | --- | --- | --- |
| Project lead | | | |
| Finance reviewer | | | |
| Customer owner | | | |
