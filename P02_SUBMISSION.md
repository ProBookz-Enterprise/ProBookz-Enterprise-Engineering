# P02 submission: master data and opening balances

**Recommended outcome: PASS WITH ACCEPTED LIMITATIONS.** This is the developer's recommendation. The independent reviewer decides.

| | |
| --- | --- |
| Application repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Business-Management |
| Engineering repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Engineering |
| Exact tested app commit | `2240e1a65a0db4705a2d8f2c7addc8fc09997055` |
| Previous app commit (P01) | `afa3ca3299eacb3651ea311056aec1f3bbe853ea` |
| Previous engineering commit (P01), with the instructions used | `729c4da54b69fb132aa417ce51f9690d95d33ee8` |
| Repomix of the app source | `evidence/repomix-P02.xml`, 107 files, SHA-256 `94dddbb0a67aec745ef8e072c9f4aa577b19e9e7bff791328678e1f20d2747bc` |
| Authorization | Standing authorization of the project lead for P01 to P12. The independent P01 review (2026-12-30) says PASS WITH ACCEPTED LIMITATIONS, P02: CONTINUE. Its P02 points are in this commit, see `P01_REVIEW_RESPONSE.md` |
| Publication permission | Not confirmed (GAP-051) |

## 1. Where the results come from

| Result | Source that was tested | Place |
| --- | --- | --- |
| Build, 147 automated tests, package check, web build | The exact app commit above, on the developer's computer. The result counts only when `SUMMARY.txt` is there and names this commit | `evidence/P02_local/SUMMARY.txt` |
| Same build and tests on PostgreSQL 16.16, 17.12 and 18.4; regression; upgrade; browser checks; screenshots | The P01 commit plus the P02 files, in a separate Linux test environment. Git tree `96a8374fabd93037bff81a7b618ab6823e554742` | `evidence/P02_checks/`, `evidence/P02_screenshots/` |

`git rev-parse "HEAD^{tree}"` shows the tree of a commit. When it is the tree above, the submitted commit and the tested source are identical in every file.

All data is made up. No customer data and no secrets are in the source, the Repomix or the evidence.

## 2. What was done

| Work item | Result |
| --- | --- |
| W01 Parties | Customer groups. Credit limit, hold and group only for finance roles. A new way to settle with an agent, or a new card limit, no longer changes old balances |
| W02 Services and packages | Service list, prices by customer and group, commission by agent. Package changes are logged. An entry keeps its amounts and the rules that were used |
| W03 Opening books | Cash, bank, cards, loans, customers with advances, agents with both sides, partners and staff |
| W04 Settings | Every change is a version with person, reason and first day. Tax, bank, approval and default amounts need the owner or CFO. Missing settings are listed |
| W05 Relations | PRO and referrers have their own list, with many companies and customers. An entry can name the employee and the PRO. Archive with a reason, and restore |
| W06 Rules | Other spellings, amount steps, first days, draft, approve and stop. Conflicts are refused. **Switched off** until the customer confirms the rules |
| W07 Opening page | One date, one table per kind of account, paste from Excel, CSV file, preview, all or nothing, log, corrections with a reason. Issued invoices keep the business name, address, TRN and wording of their day |
| P01 review | The reference check compares each id with the old value of its own column and kind, and looks at the business of new rows. Expired access has its own test. Fresh install and upgrade were repeated on the final source |

The migration `MasterDataAndOpenings` adds six tables and new columns. It changes no existing row. No posting rule, VAT rule or report formula was changed.

## 3. Acceptance checks

| Check | Result | Evidence |
| --- | --- | --- |
| PB-V02-01 Parties, history, protected commission fields | PASS | Tests `Credit_openings_and_groups_are_protected`, `New_agent_settlement_keeps_old_balances`, `Changing_a_card_limit_does_not_change_the_debt`, `ReferenceChangeTests` (4), the reference and business separation tests of P01 with the new tables |
| PB-V02-02 Pricing decisions, snapshots | PASS for the logic, with made-up values. The rules of the customer are not confirmed (GAP-063). Discounts in the invoice form are not checked (GAP-064) | `P02_RULES_AND_OPENINGS.md`, sections 1 and 2. Tests `ServiceRulesTests`, `Rules_need_approval_and_protect_commission_fee_and_discount`, `Packages_are_checked_and_audited` |
| PB-V02-03 Opening balances reconcile once | PASS with made-up balances. Real balances: BLOCKED until the customer signs the totals (GAP-065) | `P02_RULES_AND_OPENINGS.md`, section 3. Test `Opening_balances_are_previewed_and_saved_once` |
| PB-V02-04 Settings with versions and approval | PASS, with provisional roles (PB-Q46) | Test `Settings_changes_are_versioned_and_money_settings_need_an_approver`, `settings-history.png`. "Signed" revisions: BLOCKED, there is no signed decision of the customer |
| PB-V02-05 PRO with many companies, archive | PASS. A statement per PRO does not exist yet (GAP-067) | Tests `One_pro_serves_many_companies_and_work_names_the_right_people`, `Archived_parties_stay_in_history_but_not_in_new_work` |
| PB-V02-06 Steps, conflicts, effective dates | PASS for the logic. Approved outcome: BLOCKED until PB-Q21 and PB-Q22 are answered | Decision table in `P02_RULES_AND_OPENINGS.md`, section 2 |
| PB-V02-07 Preview, same list twice, partial failure, profit and loss, issued invoices | PASS. One part stays open from P00: editing an issued invoice uses the VAT rate of today (GAP-019, P03) | Tests `Opening_balances_...`, `One_bad_row_or_a_changed_account_stops_the_whole_list`, `Corrections_need_a_reason_and_keep_old_and_new`, `An_issued_invoice_keeps_the_business_name_and_wording_of_its_day` |
| UI-01 to UI-11 | `P02_RULES_AND_OPENINGS.md`, section 5 | `evidence/P02_screenshots/ui_results.json`: 51 of 51 checks |
| ST-02 Comparison with old screens | NOT_RUN. No authorised captures were supplied (GAP-047) | Own design as the fallback |

## 4. Regression

| Check | Result |
| --- | --- |
| The 101 tests from P01 | All pass. Three were extended: the role table and the business separation test have the new pages, and the reference check knows the new fields and their columns |
| Workbook, 28 cases | 43 of 43 runs match, on PostgreSQL 16.16 and 18.4. The sales and VAT table is identical to P01 |
| Fresh install | PostgreSQL 16.16 and 18.4. Same structure as an upgraded database (columns, indexes, policies, triggers) |
| Upgrade of a P01 database with 55 businesses, 158 entries and 130 invoices | All rows of the 49 old tables unchanged. 880 answers compared before and after: 880 identical. Back to P01 and upgrade again also works |
| P01 browser checks | 43 of 43 |
| P00 component probes | Same answers as P01 |
| P00 history probes | Same, except two intended changes: a settings change is logged, and the customer form refuses a new opening balance |
| Speed | About the same as P01; still slow with many entries (GAP-030). Measured on the first P02 build (tree `49297f9f2024772ef77681723f7da37e8efb4440`). The later correction works only when saving, and this was not measured again |

## 5. Limitations and open decisions

- **Not confirmed by the customer:** PB-Q21, PB-Q22, PB-Q37, PB-Q39, PB-Q46 and PB-Q62. The provisional decisions are in `CUSTOMER_REGISTER.md`, section 0a.
- **Affected operations that wait:** automatic rules in real businesses, and real opening balances.
- **Open from earlier phases:** 2 Critical gaps (GAP-012 workflow part, GAP-013) and 11 High gaps (GAP-002, 011, 014, 018, 019, 020, 027, 029, 030, 031, 051). P02 adds two High approval items (GAP-063, GAP-065), and the P01 review one High item for P12 (GAP-071, production database login).
- **No production use** of the affected money, approval and backup functions.
- No import of .xlsx files; paste and CSV work (GAP-066).
- The browser checks ran only in the separate test environment, with Chromium. No screen-reader test, no test with many users at the same time and no Azure deployment was made.
- Most screens still have English text inside (GAP-040).
- Resolved gaps are corrected and tested by us. Their independent verification is pending.

## 6. Documents

`GAP_REGISTER.md` (73 gaps: 33 resolved, 38 open, 2 deferred; also as CSV; with the status of the independent reviewer), `P01_REVIEW_RESPONSE.md`, `CUSTOMER_REGISTER.md`, `P02_RULES_AND_OPENINGS.md`, `evidence/P02_checks/README.md`.
