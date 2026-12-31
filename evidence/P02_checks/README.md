# P02 checks

**Source:** the P01 commit `afa3ca3299eacb3651ea311056aec1f3bbe853ea` plus the P02 files, Git tree `96a8374fabd93037bff81a7b618ab6823e554742`. `evidence/P02_local/SUMMARY.txt` shows the tree of the submitted commit.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, Chromium, PostgreSQL 16.16 (main), 17.12 and 18.4. Date: 2026-12-30. Made-up data in throwaway databases.
**Database login of the API:** a normal login without superuser rights, so row security was active in all runs.

| File | What it shows |
| --- | --- |
| `dotnet_test.txt` | 147 tests on three PostgreSQL versions; 41 are skipped, not passed, without a database |
| `build.txt`, `web_build.txt` | Build and package check |
| `migration.txt` | Fresh install on two PostgreSQL versions. Upgrade from P01, back and again; a digest of every old table before and after. Comparison of the fresh and the upgraded structure |
| `reference_check_before.txt` | The four new reference tests fail on the check before the correction (P01 review, section 3). In `dotnet_test.txt` they pass |
| `runtime_login_check.txt`, `runtime_login_check.sh` | What the database login of the API cannot do (GAP-071) |
| `upgrade_compare.txt`, `upgrade_compare_p02.py` | 880 answers of P01 and P02 for the same data |
| `workbook_pg16.txt`, `workbook_pg18.txt`, `sales_vat_results.csv` | P00 workbook cases |
| `component_probe.txt`, `run_component_probes.py` | P00 component probes. Same answers as in P01 |
| `history_probe.txt`, `run_history_probes_p02.py` | P00 history probes. The script was changed in one place, because the customer form now refuses an opening balance. The two answers with error 500 are GAP-011, known since P00 |
| `ui_results_p01_checks.json`, `ui_check_p01.cjs` | The 43 browser checks of P01 on the P02 app |
| `../P02_screenshots/ui_results.json`, `ui_check_p02.cjs` | 51 new browser checks |
| `speed.txt` | Answer times with 5,000 to 120,000 made-up entries, one user, one run. Measured on the first P02 build, Git tree `49297f9f2024772ef77681723f7da37e8efb4440`; the later correction works only when saving |
| `strings_inventory.txt` | Texts still inside screens (`npm run strings`) |

In the first run three of the 51 browser checks failed. The page Service rules was too wide on a phone, and the page was corrected. The other two were mistakes in the check script, and the script was corrected. Then all checks were run again.

To repeat the browser checks: start the API and `npm run dev`, then `node ui_check_p02.cjs http://localhost:5173 http://localhost:5080 shots`. It needs Playwright, `psql` and a throwaway database.
