# P04 follow-up checks (answer to the P03 review)

**Source:** submitted P04 commit `ca0562de0381ed564f06bdf61d62a550a5a87ac8` (tree `8c4d2950b9c99269ccd302573a81e8f5ffb194cf`) plus the 11 follow-up files, Git tree `c2e02efb8e8de141a55d8dc4dd91e6620c929f92`.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22, Chromium, PostgreSQL 16.16, 17.10 and 18.4. Date: 2026-12-31. Made-up data in throwaway databases. The API used a normal database login, so row security was active.

| File | What it shows |
| --- | --- |
| `review_findings_before.txt` | The first 8 new tests on the submitted P04 source: 4 failed. One of these 4 asks for the new label, which could not be there yet; the other 3 are defects |
| `dotnet_test.txt` | 258 of 258 tests on three PostgreSQL versions, after the last change |
| `build.txt` | Clean copy: build, package checks, web build |
| `ui_check_p04b.cjs`, `ui_results_p04b_checks.json`, `../P04_followup_screenshots/` | 7 new browser checks: the note on an ended period |
| `ui_results_p01_checks.json` to `ui_results_p04_checks.json` | The older browser checks again: 43, 51, 30 and 93, all passed |
| `workbook_pg18.txt` | Workbook cases: 43 of 43 runs match |
| `finance_cases/` | 35 finance cases: 32 match, 3 refused as expected. `explain_cases.py` writes `P03_FINANCE_CASES_EXPLAINED.md` from the results |
| `answers_compared.txt` | The submitted P04 app and the follow-up app on the same database: 1,280 answers of 80 businesses are identical |

**Not repeated:** fresh install and upgrade (no migration and no table changed), speed, and the timing trials. The results in `evidence/P04_checks` stay valid for the submitted P04 commit.
