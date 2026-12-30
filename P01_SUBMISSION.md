# P01 submission: application shell, tenancy and permission foundation

**Recommended outcome: PASS WITH ACCEPTED LIMITATIONS.** This is the developer's recommendation. The independent reviewer decides.

| | |
| --- | --- |
| Application repository (public, as reported by the P00 reviewer; the publication permission is not confirmed, GAP-051) | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Business-Management |
| Engineering repository (public, as reported by the P00 reviewer; the publication permission is not confirmed, GAP-051) | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Engineering |
| Exact tested app commit | `afa3ca3299eacb3651ea311056aec1f3bbe853ea` |
| Previous app commit (P00) | `f789e2ae9ffb704caa7beb565a20a0506cde120e` |
| Repomix of the app source | `evidence/repomix-P01.xml`, 96 files, SHA-256 `b9c92f934242e7b3843383ae0ab5db8e8bcd6aeb23a800ceaa7c72d18c6fbc17` |
| Authorization | P00 was accepted with limitations by the independent review, and P01 is authorized. How each review point was handled: `P00_REVIEW_RESPONSE.md` |

## 1. Where the results come from

| Result | Source that was tested | Place |
| --- | --- | --- |
| Build, 101 automated tests, package check, web build | The exact app commit above, on the developer's computer. The result counts only when `SUMMARY.txt` is there and names this commit | `evidence/P01_local/SUMMARY.txt` |
| Same build and tests on PostgreSQL 16.16, 17.12 and 18.7; P00 regression; browser checks; screenshots | A clean clone of `f789e2ae` plus the P01 files, in a separate Linux test environment. Git tree `f6cd0e097785e5403311144e208ba7586e5d9ef7` | `evidence/P01_checks/`, `evidence/P01_screenshots/` |
| Exact-commit check that was open from P00 | A clean clone of `f789e2ae`. All P00 results were the same | `evidence/P01_checks/p00_exact_commit.txt` |

`git rev-parse "HEAD^{tree}"` shows the tree of a commit. When it is the tree above, the submitted commit and the tested source are identical in every file.

All data is made up. No customer data and no secrets are in the source, the Repomix or the evidence.

## 2. What was done

| Work item | Result |
| --- | --- |
| W01 Sign-in and business separation | User, membership, role and plan are checked in the database on every request. Every id sent by a user must belong to the same business. A changed password ends the other sessions |
| W02 Rights and administration | One provisional role table on the server. Pay data and profit are limited. PRO is limited. An approved entry can be changed only by a role that may give that approval. Invitations, role changes, removals, reset links and plan changes are logged. The platform admin cannot enter a business without an invitation |
| W03 Shell and configuration | Business and role are always visible. Switching business starts every screen again. All alert links work. Offline, refused and read-only states say what happened. Missing configuration stops the start with a clear message. Package and SDK versions are fixed. The build has 0 warnings |
| W04 Database | Migration `TenantRowSecurity`: row security on 43 tables, audit log that can only grow. `/health/ready` checks database, schema and row security |
| W05 Role-first shell | Menu, **+ New** and Ctrl+K search show only what role and plan allow. Keyboard and phone width work |
| W06 Language foundation | Text file, one place for amounts and dates, right-to-left layout base, test languages for development. English only |

No money rule, posting or calculation was changed.

## 3. Acceptance checks

| Check | Result | Evidence |
| --- | --- | --- |
| PB-V01-01 Two businesses cannot read or change each other's records; revoked access is refused | PASS | `AccessTests.cs`: list, open, change and delete on 16 kinds of record; 15 forms with foreign ids; removed member; changed password. `dotnet_test.txt` |
| PB-V01-02 Plan and role rules on the server | PASS, with a provisional role table (PB-Q46) | Tests `Approved_entries_can_only_be_changed_by_who_may_approve`, `Profit_is_sent_only_to_finance`, `Role_table` (6 roles, 51 pages), `Basic_plan_refuses_full_plan_modules`, `Every_route_except_sign_in_needs_a_signed_in_user` |
| PB-V01-03 Shell and configuration | PASS | `SHELL_MAPPING.md`, `ui_results.json`, screenshots |
| PB-V01-04 Migration, health and audit | PASS | `migration.txt`, `upgrade_compare.txt`, tests `Every_tenant_table_has_a_policy`, `PostgreSQL_hides_other_businesses_even_from_a_query_without_a_filter`, `Audit_log_can_only_be_added_to`, `Ready_only_when_row_security_works` |
| PB-V01-05 Role-first shell, search, New | PASS. Comparison with old screens (UI-06, ST-02) NOT_RUN, because no authorised screens were supplied (GAP-047) | `ui_results.json`: 43 of 43 checks |
| PB-V01-06 Language foundation | PASS for the foundation in the shell, sign-in and dashboard. Arabic, printed documents in Arabic and the texts of the other screens: BLOCKED or open (PB-Q49, GAP-040, GAP-041) | `strings_inventory.txt`, `layout-*` screenshots |

UI-01 to UI-11 are covered in `SHELL_MAPPING.md`.

## 4. Regression

| Check | Result |
| --- | --- |
| The 29 tests from P00 | All pass, unchanged (part of the 101) |
| Workbook, 28 cases | 43 of 43 runs match, on PostgreSQL 16.16 and 18.7. The sales and VAT table is identical to the run on the supplied source |
| Upgrade of a copy with 57 businesses (run on 2026-12-29, before the corrections from the review; the migration did not change since) | 912 answers compared before and after: 907 identical. The other 5 differ only in a corrected alert link |
| P00 component probes | Same as before, except the intended changes: foreign cash book refused, PRO refused, pay and profit hidden, staff cannot edit a finally approved row, bad request gives 400. The backup check has one row less for the same reason |
| P00 history probes | Same results. Those gaps belong to later phases |
| P00 screen probe | The five broken alert links and the expiry link now open the right page |

## 5. Limitations and open decisions

- **Not confirmed by the customer:** the role table (PB-Q46, PB-Q17), the plan split (PB-Q48), languages (PB-Q49) and search needs (PB-Q57). The provisional decisions are in `CUSTOMER_REGISTER.md`, section 0.
- **Not fixed, because they belong to later phases:** 2 Critical gaps, GAP-012 (approval workflow; who may change an approved entry is done) and GAP-013, and 10 High gaps, GAP-002, 011, 014, 018, 019, 020, 027, 029, 030 and 031.
- **No production use** of the affected money, approval and backup functions, as the review says.
- **Still pending from P00:** source ownership and publication permission (GAP-051, High), scope SC-01 to SC-05 and signatures (GAP-052), workbook case R05 and the fee part of P6 (GAP-053).
- **Row security works only with a normal database login.** With `postgres` the app still runs, but the second guard is off, and it warns about it.
- The browser checks ran only in the separate test environment, with Chromium. No screen-reader test, no test with many users at the same time and no Azure deployment was made.
- Staff no longer get the profit, but they still see the charges and commission they enter and could work it out (PB-Q46).
- Speed was measured once, with made-up entries: with 60,000 entries, about a year at 200 a day, the dashboard needs 0.6 seconds and receivables 0.8 seconds. With 120,000 they need 1.4 and 2.5 seconds (GAP-030).
- Resolved gaps are corrected and tested by us. Their independent verification is pending.

## 6. Documents

`GAP_REGISTER.md` (57 gaps: 23 resolved, 32 open, 2 deferred; also as CSV), `CUSTOMER_REGISTER.md`, `P00_REVIEW_RESPONSE.md`, `ARCHITECTURE_ASSESSMENT.md`, `SHELL_MAPPING.md`, `evidence/P01_checks/README.md`.
