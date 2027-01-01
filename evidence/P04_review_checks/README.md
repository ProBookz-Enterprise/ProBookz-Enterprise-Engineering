# Checks of the P04 review correction

**Source:** commit `1d02f0a378ed5280fb717ab315574121a6e0151c` (tree `f2f62ed30af5a6d66e4cb853fabfba7f6408b2dc`) plus 19 changed files, Git tree `22e4fb29b80a16499dc6d9a685f84769eea791f0`.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22, Chromium, PostgreSQL 16.16, 17.10 and 18.4. Date: 2027-01-01. Made-up data.

| File | What it shows |
| --- | --- |
| `review_findings_before.txt` | The new tests on the old source: 18 of 24 fail. One of them, the batch test, fails only because the message has other words now; the batch already needed the versions. The tests for the credit limit, a change during the approval and the locked routes passed before too |
| `dotnet_test.txt` | 284 of 284 on three PostgreSQL versions |
| `build.txt` | 0 warnings |
| `ui_check_p04d.cjs`, `ui_results_p04d_checks.json` | New browser check, 15 of 15. Pictures: `evidence/P04_review_screenshots` |
| `ui_results_p01_checks.json` to `ui_results_p04c_checks.json` | Older browser checks again: 43, 51, 30, 93, 7 and 4, all passed |
| `workbook_pg18.txt`, `finance_cases_results.csv` | Workbook 43 of 43 runs. Finance cases: 32 match, 3 refused as expected |

Older tests and check scripts decided without a version. They send it now; what they check did not change, except one line: a row with only a date was expected to be skipped, and is now expected to be refused.
**Not repeated:** upgrade, speed and timing trials, because no migration or calculation changed. They belong to the next integrated validation.
