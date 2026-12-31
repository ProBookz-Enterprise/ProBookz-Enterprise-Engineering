# P04 submission: sales entry, approvals, credit and quotations

**Recommended outcome: PASS WITH ACCEPTED LIMITATIONS.** This is the developer's recommendation. The independent reviewer decides. The customer has not approved the workflow, and nobody from operations or finance has seen the demonstration yet.

| | |
| --- | --- |
| Application repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Business-Management |
| Engineering repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Engineering |
| Exact tested app commit | `ca0562de0381ed564f06bdf61d62a550a5a87ac8` |
| Previous app commit (P03) | See the line "P03 commit" in `evidence/P04_local/SUMMARY.txt` |
| Repomix of the app source | `evidence/repomix-P04.xml`, 130 files, SHA-256 `46cc10ed6b6b3a00a766d94c394e69617e574064e2b7956830f9f5f937ccf413` |
| Authorization | Standing authorization of the project lead for P01 to P12, and the independent P02 review (PASS WITH ACCEPTED LIMITATIONS). P03 is not reviewed yet |
| P02 review | Answered in P03 (`P02_REVIEW_RESPONSE.md`). Section 2 below says what it means for P04 |
| Publication permission | Not confirmed (GAP-051). The reviewer calls it an immediate dependency |

## 1. Where the results come from

| Result | Source that was tested | Place |
| --- | --- | --- |
| Build, 249 automated tests, package check, web build | The exact app commit above, on the developer's computer. The result counts only when `SUMMARY.txt` is there and names this commit | `evidence/P04_local/SUMMARY.txt` |
| Same build and tests on PostgreSQL 16.16, 17.10 and 18.4; browser checks; regression; upgrade; times | The corrected P03 source (tree `0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd`) plus the P04 files, in a separate Linux test environment. Git tree `8c4d2950b9c99269ccd302573a81e8f5ffb194cf` | `evidence/P04_checks/`, `evidence/P04_screenshots/` |

`git rev-parse "HEAD^{tree}"` shows the tree of a commit. When it is the tree above, the submitted commit and the tested source are identical in every file.

This is the second P04 package. The first one was built before the P02 review arrived. P04 was moved onto the corrected P03, and every check below was repeated on the final source. P03 is not reviewed yet. If its review finds a problem, the correction is carried into P04 and the tests are repeated.

All data is made up. No customer data and no secrets are in the source, the Repomix or the evidence.

## 2. What was done

| Work item | Result |
| --- | --- |
| W01 Entry ways | Quick entry, bulk entry, invoice and converted quotation give the same effects. Bulk entry checks every row and names the problem. No row is dropped |
| W02 States | Pending, first approval, final approval, rejected, with rights and reasons. The final approval locks. A change after the first approval cancels it |
| W03 Credit | Warning, exact limit, block and hold on every route. Passing needs a role and a reason and is in the audit log |
| W04 Totals and numbers | The server calculates. Numbers stay unique with many saves at once. Earlier versions of an invoice are kept and cannot be changed |
| W05 Bulk entry | Keyboard, paste, CSV with a template, preview, saving the good rows, list of batches with file and results. Archiving never touches money |
| W06 Data pool | 3 months, 12 months, all, 100 rows a page, totals of all rows found. A decision counts for exactly the rows that were on the screen |
| W07 Quotations | Never post. Convert once, close with a reason, open again. Employee, due date and expiry for each line |

The migration `SalesControls` adds two tables and new columns. The update changes no existing amount.

**What this means for the figures.** These are bounded financial integrity corrections, so P04 does touch financial behaviour: wrong bulk rows are refused, an approval is lost when its facts change, the VAT of an entry follows a corrected price, a rejected line is no longer charged on the invoice, credit limits stop more cases, and a new VAT rate on an old quotation needs a yes. The posting formula, the VAT formula and the report formulas are the same as in P03, and no finance rule was decided.

**Points of the P02 review in P04.**

| Point | In P04 |
| --- | --- |
| The price of a rule holds on every route, with negative tests | Bulk entry (check and save) and the data pool use the same check as the other forms. Staff are refused, a manager needs a reason. Tests `With_rules_on_bulk_entry_checks_the_service_charge_too`, `With_rules_on_an_invoice_discount_needs_the_rule_or_a_reason` |
| Rule and reason are kept | On the entry, and since P04 in the audit log for quotations too (GAP-099) |
| New tables are protected | The two new tables have row security and indexes. Foreign keys stay open for the whole app (GAP-044). Test `Bulk_batches_belong_to_one_business` tries it from another business |
| Speed on the final source, bulk entry too | Section 4 and `speed.txt` |
| A run without a database does not count | It skips 87 tests. `SUMMARY.txt` must say `Skipped: 0` |
| Workflow of approvals (GAP-012, 014) | Built. The policy waits for the customer (PB-Q17) |

## 3. Acceptance checks

| Requirement | Result | Evidence |
| --- | --- | --- |
| PB-V04-01 Equal rows, equal effects; no row disappears | PASS | `P04_ENTRY_MATRIX.md`; tests `The_same_job_posts_the_same_on_every_route`, `No_row_disappears_silently` |
| PB-V04-02 Authorized changes of state | PASS for the provisional roles. Approval of the policy: BLOCKED (PB-Q17) | Tests `Approved_entries_are_protected_and_reopened_with_a_reason`, `Two_people_and_the_report_gate`; screenshots `approvals-1` to `approvals-4` |
| PB-V04-03 Credit thresholds and overrides | PASS for the provisional rules. Approval of thresholds and roles: BLOCKED (PB-Q19) | Tests `Credit_has_a_state_for_every_side_of_the_limit`, `A_block_can_be_passed_only_with_a_role_and_a_reason` |
| PB-V04-04 Totals, numbers, repeat-safe, versions | PASS | Tests `Numbers_are_unique_when_many_save_at_the_same_moment`, `An_approved_invoice_is_locked_and_keeps_its_earlier_versions`; `invoice-60-lines.pdf` |
| PB-V04-05 Bulk entry with 200 rows | PASS for the function | Test `Two_hundred_rows_lose_nothing_and_post_nothing_twice`; browser check "bulk 200 rows" |
| PB-V04-06 Data pool | PASS for the function | Tests `A_decision_counts_for_exactly_the_rows_that_were_seen`, `The_data_pool_pages_totals_and_exports_the_same_rows` |
| PB-V04-07 Quotation | PASS for the function. Package steps and an end date: open (GAP-090, 091) | Tests `A_quotation_never_posts_and_can_be_closed_with_its_history`, `Two_lines_finish_alone_and_due_is_not_expiry` |
| ST-02 Comparison with old screens | NOT_RUN. No authorised captures were supplied (GAP-047) | |
| ST-03 Productivity | Measured with a scripted browser only, three trials. Acceptance: BLOCKED, there is no approved target and no trial with a person (GAP-088) | Section 4 |
| ST-04 Representative data | Made-up data only. Real data: NOT_RUN | `CUSTOMER_REGISTER.md`, section 3a |
| Witness from operations and finance | NOT_RUN. Nobody was named yet | `CUSTOMER_REGISTER.md`, section 3a |

## 4. Times (ST-03)

A script filled the forms as fast as the page allowed. **This is the time of the machine, not of a person.** No row is a pass or a fail.

| Job | P03, three trials | Median | P04, three trials | Median |
| --- | --- | --- | --- | --- |
| one job in Quick entry | 1.0 s, 0.3 s, 0.2 s | 0.3 s | 0.3 s, 0.3 s, 0.2 s | 0.3 s |
| 20 jobs typed in Bulk entry | 3.1 s, 3.5 s, 3.6 s | 3.5 s | 3.2 s, 3.2 s, 3.2 s | 3.2 s |
| first approval of 200 entries | 0.5 s, 0.6 s, 0.9 s | 0.6 s | 1.0 s, 0.6 s, 0.6 s | 0.6 s |
| 200 jobs in Bulk entry | 259.9 s, 265.6 s, 266.1 s | 265.6 s | 1.8 s, 1.4 s, 1.6 s | 1.6 s |

P03 had no import, so there 200 jobs had to be typed. In P04 they came from a file: choose the file and save.

## 5. Regression

| Check | Result |
| --- | --- |
| Tests | 249 of 249 on three PostgreSQL versions. All 218 tests of P03 are kept, with 31 new ones. Three older tests were adapted because the behaviour changed on purpose: reasons, locked entries, and the end of "approve all" |
| Workbook | 43 of 43 runs match, on PostgreSQL 16.16 and 18.4 |
| Finance cases of P03 | 32 match, 3 are refused as expected, as in P03 |
| Fresh install and upgrade | Same structure. All rows of the 56 old tables unchanged. Back to P03 and upgrade again also works |
| Upgrade of a P03 database with 95 businesses, 189 entries and 137 invoices | 1,520 answers compared: 1,520 identical. (In one earlier run a list had the same amounts in another order, GAP-093) |
| Browser checks | New 93 of 93. P01 43 of 43, P02 51 of 51, P03 30 of 30 |
| P00 probes | Same as P03, except clearer messages and the audit lines of approvals |
| Speed | With 60,000 entries about the same as P03. The data pool needs about a quarter of a second for a page. Bulk entry with 1,000 rows and 100 rules switched on: check 0.5 s, save 2.3 s. One user, no load test |

## 6. Limitations and open decisions

- **Not decided by the customer:** who approves, one person or two, credit thresholds, meaning of the dates, repeat rule, package steps (PB-Q14 to Q17, Q19, Q57, Q60, Q61). See `CUSTOMER_REGISTER.md`, section 0c. Every provisional rule can be changed in one place.
- **Open High gaps:** GAP-002, 020, 029, 030, 051, 063, 065, 071, 082, 085. No Critical gap is open; the correction of GAP-012 still needs the independent check.
- **No production use** of the money, approval and backup functions.
- No credit note yet (GAP-081). No .xlsx import (GAP-066). Service rules stay switched off until the customer confirms them in writing (GAP-063), and no real opening balance is entered (GAP-065).
- Going back to P03 removes the saved batches and earlier invoice versions and turns closed quotations into cancelled ones.
- No load test with many users, no screen-reader test and no cloud deployment was made.
- Resolved gaps are corrected and tested by us. Their independent verification is pending.

## 7. Documents

`GAP_REGISTER.md` (99 gaps: 58 resolved, 39 open, 2 deferred; also as CSV), `CUSTOMER_REGISTER.md`, `P04_ENTRY_MATRIX.md`, `evidence/P04_checks/README.md`.
