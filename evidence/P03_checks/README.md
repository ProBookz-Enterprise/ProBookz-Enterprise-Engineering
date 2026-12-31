# P03 checks

**Source:** the P02 commit `2240e1a65a0db4705a2d8f2c7addc8fc09997055` plus the P03 files, Git tree `0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd`. `evidence/P03_local/SUMMARY.txt` shows the tree of the submitted commit.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22, Chromium, PostgreSQL 16.16 (main), 17.12 and 18.4. Date: 2026-12-31. Made-up data in throwaway databases.
**Database login of the API:** a normal login without superuser rights, so row security was active in all runs.

| File | What it shows |
| --- | --- |
| `dotnet_test.txt` | 218 tests on three PostgreSQL versions; 71 are skipped, not passed, without a database. That run does not count for acceptance |
| `build.txt`, `web_build.txt` | Build and package check |
| `review_findings_before.txt` | The 10 new tests for the P02 review on the build before the corrections: all fail |
| `finance_cases/` | 35 finance cases and 4 cutoffs. `finance_cases.py` calculates the expected result by itself, step by step, without code of the app, and compares it with the reports of the running app. `P03_FINANCE_CASES.xlsx` is the same for finance, with formulas and columns for Yes or No. **Not signed** |
| `workbook_pg16.txt`, `sales_vat_results.csv`, `run_workbook_cases_p03.py` | The P00 workbook cases, 43 of 43 runs |
| `decision_and_defect_results.json` | P7 and negative tax: what the app does now |
| `migration.txt` | Fresh install, upgrade from P02, back and again; fresh and upgraded structure compared on PostgreSQL 16.16 |
| `upgrade_compare.txt`, `upgrade_compare_p03.py` | 880 answers of P02 and P03 for the same data |
| `component_probe.txt`, `component_probe_before_after.txt` | P00 component probes, and what differs from P02 |
| `history_probe.txt` | P00 history probes |
| `ui_results_p01_checks.json`, `ui_results_p02_checks.json` | The 43 and 51 browser checks of P01 and P02 on the P03 app. `ui_check_p02_for_p03.cjs` is the P02 script with one step changed: the rules are switched on in Service rules |
| `../P03_screenshots/ui_results.json`, `ui_check_p03.cjs` | 30 new browser checks, 13 of them for the P02 review |
| `speed.txt`, `speed.py`, `speed_openings.py` | Answer times with 5,000 and 60,000 made-up entries and an opening list of 2,000 rows, one user |
| `strings_inventory.txt` | Texts still inside screens |

All results are from the final source. One exception: going back from P03 to P02 and up again ran on the first P03 build; the migration files are the same.

**Commands** (in the folder of the app; `PROBOOKZ_TEST_DB` holds the connection to a throwaway PostgreSQL server):

```
dotnet build api --no-incremental
dotnet test api --no-build
dotnet list api package --vulnerable --include-transitive
cd web; npm ci; npm run typecheck; npm run build; npm audit
python finance_cases.py <api url> <output folder>
python run_workbook_cases_p03.py <api url> <folder with the Set 04 Golden_Fixtures> <output folder>
python upgrade_compare_p03.py <P02 api url> <P03 api url> <upgraded database>
node ui_check_p03.cjs <web url> <api url> <output folder>
```

The scripts of the component and history probes are the ones in `../P02_checks`.
