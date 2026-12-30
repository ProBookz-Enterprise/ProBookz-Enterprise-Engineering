# P01 checks

**Source:** a clean clone of the application repository at `f789e2ae9ffb704caa7beb565a20a0506cde120e` plus the P01 files, Git tree `f6cd0e097785e5403311144e208ba7586e5d9ef7`. `evidence/P01_local/SUMMARY.txt` shows the tree of the submitted commit. Four files are older: `before_fix.txt`, `after_fix.txt`, `migration.txt` and `upgrade_compare.txt` come from 2026-12-29, from the supplied ZIP plus the first P01 files. The migration did not change since.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, Chromium, PostgreSQL 16.16 (main), 17.12 and 18.7. Date: 2026-12-30. Made-up data in throwaway databases.
**Database login of the API:** a normal login without superuser rights, so row security was active in all runs.

| File | What it shows |
| --- | --- |
| `dotnet_test.txt` | 101 tests on three PostgreSQL versions; 23 are skipped, not passed, without a database |
| `build.txt`, `web_build.txt` | Build and package check |
| `before_fix.txt`, `after_fix.txt` | Same questions to the supplied app and the P01 app (`before_after_probe.py`) |
| `migration.txt`, `upgrade_compare.txt` | Upgrade, back and again; answers before and after (`upgrade_compare.py`) |
| `workbook_pg16.txt`, `workbook_pg18.txt`, `sales_vat_results.csv` | P00 workbook cases |
| `component_probe_baseline.txt`, `component_probe_p01.txt` | P00 component probes before and after. The script was changed in two places, so that a refused request does not stop it |
| `history_probe_p01.txt`, `ui_probe.txt` | P00 history and screen probes |
| `p00_exact_commit.txt` | The P00 build, tests, workbook and probes again, on a clean clone of the P00 commit |
| `speed.txt`, `speed.py` | Answer times with 5,000 to 120,000 made-up entries, one user, PostgreSQL 16.16 |
| `strings_inventory.txt` | Texts still inside screens (`npm run strings`) |
| `ui_check.cjs`, `../P01_screenshots/ui_results.json` | Browser checks: 43 passed, 0 failed; the 9 INFO lines are notes |

To repeat the browser checks: start the API and `npm run dev`, then `node ui_check.cjs http://localhost:5173 http://localhost:5080 shots`. It needs Playwright, `psql` and a throwaway database.
