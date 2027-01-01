# Evidence of P04.1

Source: tree `3069f777e8538d72046d1fc377b320f7fec6818a`. Baseline: `20d47a04f9c8fe902dd25f550add5086d6388e77`. Made-up data only.

| Folder | What it has |
| --- | --- |
| `screens/` | 134 pictures in pairs (`-before` is P04, `-after` is P04.1), same data, same person, same address. `INDEX.csv` has address, role, language, size and source of each |
| `more_screens/` | Errors, loading, dialog, phone menu, smaller plan, ended session, and the printed invoice of 60 lines from both versions |
| `checks/` | The scripts. New: `ui_check_p041.cjs`, `capture.cjs`. The others are in the folders of the earlier phases |
| `results/` | Results before and after; `journeys.json` (requests and answers of both versions), `figures_and_requests.json` (amounts of 128 screens) |
| `logs/` | Backend build and tests, web build |
| `boundary/` | Changed files, protected files, full difference, list of API calls |
| `local/` | Result of `Check-P041.ps1` on the submitted commit |

The older scripts for P02, P03, P04b, P04c and P04d were used without a change.
