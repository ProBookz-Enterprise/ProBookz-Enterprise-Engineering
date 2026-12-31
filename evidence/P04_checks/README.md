# P04 checks

**Source:** the corrected P03 source (tree `0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd`) plus the P04 files, Git tree `8c4d2950b9c99269ccd302573a81e8f5ffb194cf`. This is the second P04 package; every check was run again on this source. `evidence/P04_local/SUMMARY.txt` shows the tree of the submitted commit.
**Environment:** Ubuntu 24.04, .NET SDK 10.0.116, Node 22, Chromium, PostgreSQL 18.4 (main), 17.10 and 16.16. Date: 2026-12-31. Made-up data in throwaway databases. P03 used PostgreSQL 17.12; that file was not available this time.
**Database login of the API:** a normal login without superuser rights, so row security was active in all runs.

| File | What it shows |
| --- | --- |
| `dotnet_test.txt` | 249 tests on three PostgreSQL versions. Without a database 87 are skipped, so such a run does not count |
| `build.txt`, `web_build.txt` | Build and package check |
| `../P04_screenshots/`, `ui_check_p04.cjs`, `lib.cjs` | 93 new browser checks with staff, manager, CFO and owner, pictures, and a printed invoice with 60 lines |
| `timing.csv`, `timing_p04.cjs` | ST-03: three trials for each job, P03 and P04, scripted browser. Machine time, not the time of a person |
| `ui_results_p01_checks.json`, `ui_results_p02_checks.json`, `ui_results_p03_checks.json` | The 43, 51 and 30 browser checks of P01 to P03 on the P04 app |
| `workbook_pg16.txt`, `workbook_pg18.txt`, `sales_vat_results.csv` | The P00 workbook cases, 43 of 43 runs |
| `decision_and_defect_results.json` | P7 and negative tax: what the app does now |
| `finance_cases/` | The 35 finance cases of P03 on the P04 app |
| `migration.txt`, `upgrade_digest.py`, `structure.sql` | Fresh install, upgrade from P03, back and again; a digest of every old table; fresh and upgraded structure compared |
| `upgrade_compare.txt`, `upgrade_compare_p04.py` | 1,520 answers of P03 and P04 for the same data |
| `component_probe.txt`, `history_probe.txt`, and `..._before_after.txt` | P00 probes, and what differs from P03 |
| `runtime_login_check.txt` | What the database login of the API cannot do |
| `speed.txt`, `speed.py`, `speed_bulk_rules.py` | Answer times with 5,000 and 60,000 made-up entries, and bulk entry with the service rules on. One user |
| `strings_inventory.txt` | Texts still inside screens |

**Older scripts were changed only where P04 changed the app on purpose:** a reason is sent with reject, cancel and delete; "approve all" became the review of an exact list; nobody can edit an entry with the final approval (P01 check); a wrong bulk row shows its message at the row (P03 check).
