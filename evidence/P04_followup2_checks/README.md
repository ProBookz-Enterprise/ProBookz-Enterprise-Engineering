# Checks of the second P04 follow-up

**Source:** the reviewed follow-up commit `8e89e33f887544abe4ede55c10e8fbe751b195d3` (tree `c2e02efb8e8de141a55d8dc4dd91e6620c929f92`) plus 5 changed files, Git tree `f2f62ed30af5a6d66e4cb853fabfba7f6408b2dc`.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22, Chromium, PostgreSQL 16.16, 17.10 and 18.4. Date: 2027-01-01. Made-up data.

| File | What it shows |
| --- | --- |
| `review_finding_before.txt` | The new test for the finding of the reviewer fails on the first follow-up: the old answer is shown |
| `ui_check_p04c_before.txt`, `ui_check_p04c.cjs`, `ui_results_p04c_checks.json` | Browser: Save pressed again after the refusal. With the earlier web code two payments, now one |
| `january_failure.txt` | The first follow-up tested on 2027-01-01: 257 of 258. One test had December 2026 typed in (GAP-100) |
| `dotnet_test.txt` | 260 of 260 on three PostgreSQL versions, after the last change |
| `build.txt` | Clean copy: 0 warnings |
| `ui_results_p01_checks.json` to `ui_results_p04b_checks.json` | Older browser checks again: 43, 51, 30, 93 and 7, all passed |
| `workbook_pg18.txt`, `finance_cases_results.csv` | Workbook 43 of 43 runs. Finance cases: 32 match, 3 refused as expected |

The workbook and finance runs were made just before the last edit, which changed only two date lines of a test file.
**Not repeated:** upgrade, speed and timing trials, because no migration, table or calculation changed. They belong to the next integrated validation.
