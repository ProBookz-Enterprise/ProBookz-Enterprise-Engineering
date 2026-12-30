# Response to the independent P00 review

Review outcome: PASS WITH ACCEPTED LIMITATIONS. P01 authorized. "Done" means corrected and tested by us. Independent verification is pending.

| Review section | Request | What we did | Status | Gap |
| --- | --- | --- | --- | --- |
| 1, 4 | Repeat the checks on the exact commit | Build, 29 tests, 43 workbook runs and all probes on a clean clone of `f789e2ae`: same results | Done | GAP-054 |
| 3 | Complete the package-lock comparison | All 75 supplied files are the same in the commit, with `web/package-lock.json` | Done | GAP-054 |
| 3 | Ignore rules, remove tracked build output | Root `.gitignore`; 64 `bin` and `obj` files untracked. No TypeScript build file was tracked. History is not rewritten | Done | GAP-008 |
| 3, 11 | Source ownership and publication permission | Not confirmed. Kept separate | Open | GAP-051 |
| 4 | Standard database and SDK | PostgreSQL 17 supported, 16 and 18 tested. .NET SDK 10.0 in `api/global.json` | Done | GAP-009 |
| 4 | EF Core and tool versions | One version, 10.0.16, for both | Done | GAP-005, 006 |
| 4 | High dependency advisory | Fixed. The package check finds none | Done | GAP-004 |
| 4 | Analyzer failures | Cause found and removed. 0 build warnings | Done | GAP-056 |
| 5 | Financial gaps | All kept, for P03 and P04. No rule invented | Open | GAP-002, 013, 018, 019, 027, 032 |
| 6 | Documentation | README and `docs/ARCHITECTURE.md` corrected | Done | GAP-028 |
| 8 | Architecture boundaries | Assessment and order of work in `ARCHITECTURE_ASSESSMENT.md` | Assessed; move open | GAP-029 |
| 8.4 | Speed tests from now on | First measurement up to 120,000 entries | Measured; correction open | GAP-030 |
| 9 | Foreign cash book | Refused in every form | Done | GAP-015 |
| 9 | Salary and IBAN | Hidden from staff and PRO | Done | GAP-016 |
| 9 | Row security | Active on 43 tables | Done | GAP-017 |
| 9 | Approved entries, P01 part | Only a role that may give the approval can change the entry | P01 part done, P04 open | GAP-012 |
| 9 | Profit in staff answers | Separate finding. Not sent to staff and PRO | Done | GAP-042 |
| 9 | Severity and targets | Taken over for all 14 gaps | Done | Register |
| 9 | No production use of affected functions | Stated in the submission | Noted | All open Critical and High |
| 10 | Links and extra fields | Links, commit, business and technical impact added | Done | Register |
| 10 | Repomix exclusion and checksum | All 96 files are in. The checksum can be recomputed with one command | Done | GAP-057 |
| 10, 11 | ST-01 scope baseline | Stays OPEN. SC-01 to SC-05 are not built | Open | GAP-052 |
| 12 | UI | Broken links corrected. Staff get their own reminders from the server; the screen for them is P09. No other redesign | P01 part done | GAP-024, 026 |
