# Response to the independent P04 review

Review outcome: **PASS WITH ACCEPTED LIMITATIONS**. Operational and finance acceptance: PENDING. Production: NOT GRANTED.

The reviewed commits stay as they are. This is one new commit on top of `1d02f0a378ed5280fb717ab315574121a6e0151c`.

| | |
| --- | --- |
| Source | Git tree `22e4fb29b80a16499dc6d9a685f84769eea791f0`. Commit and results on the developer's computer: `evidence/P04_review_local/SUMMARY.txt` |
| Repomix | `evidence/repomix-P04-review.xml`, 132 files, SHA-256 `a0344e7b2c8fd85cc7b46ade4c7ee4936d504411f369a3dfc7b0dcc430d0f32b` |
| Checks | `evidence/P04_review_checks/README.md` |

"Done" means corrected and tested by us. Independent verification is pending.

## 1. The required correction (section 7, GAP-012 and GAP-014, High)

**The review was right, and the gap was mainly in the decisions about one entry.** For many rows together, the route already refused a row without a version. For one entry the version was optional. A second click without a version gave the final approval.

Now the server refuses each of these without the version that was on the screen: approve, reject, reopen, restore and delete of an entry, many rows together, cancelling an invoice or quotation, and approving or rejecting an adjustment. Without a version the answer is 400 (`version_missing`), with an old one 409. The check is in the service, so no route can leave it out. `ReviewRow.Version` can still be empty in the request, so that the person gets a clear message. An empty one is always refused.

| The reviewer asked for | Test in `ReviewP04Tests` |
| --- | --- |
| Missing version, old version | `One_entry_is_never_decided_without_or_with_an_old_version` (5 decisions), `One_wrong_row_refuses_the_whole_batch_and_leaves_no_trace` |
| A batch with one old row | `One_wrong_row_refuses_the_whole_batch_and_leaves_no_trace` |
| A batch with one row that is not allowed | Same test: manager and final approval, own first approval, entry with final approval, row of another business |
| A change during the approval | `A_change_during_the_approval_wins_or_loses_as_a_whole` (8 rounds, 20 entries) |
| No partial approval | Both tests above |
| No effect on money or log after a refusal | Entries, all account balances and number of audit lines are compared before and after |
| One row and many rows | Same service for both. Also `Cancelling_an_invoice_and_deciding_an_adjustment_need_the_version_too` |

## 2. All ways to change an approved entry (section 9, GAP-012)

| Way | Result |
| --- | --- |
| Direct edit, also of an invoice line | Refused after the final approval. After the first approval the change cancels it |
| Editing the invoice | Same |
| Work item | Money and agent are locked. Finishing the work stays possible |
| Bulk entry | Only adds. New rows wait for approval |
| Delete, restore, reject, reopen | Version, role and reason are checked (restoring needs no reason) |
| Switching approvals off and on | Only the owner or CFO can do it. **Defect found and corrected:** an approved entry changed while approvals were off kept the names of the people who had approved the old figures. The names are removed now, and the log says so |

Test: `An_approved_entry_keeps_its_figures_on_every_route`, `Switching_approvals_off_and_on_never_leaves_a_name_under_changed_figures`.

An edit by another program may still come without a version. The lock and the cancelled first approval protect the approval there. Payroll, leave and service rules are approved without a version. They are outside this correction: new **GAP-102**, Medium, P09.

Three states are kept apart: resolved by the developer (yes), source and evidence inspected by the reviewer (not yet for this commit), independently verified (no). The policy of the customer is pending.

## 3. Rows that are partly filled (section 2, GAP-003)

**Real defect, corrected now.** A row with only a customer, staff member, agent, cash book, employee or date was skipped without a word. Two more were found on the way:

- A row with customer, date and number, but no service and no amount, was saved as an entry of 0.00. Now it is a problem of that row.
- A row of a file without a date took the day of today. Now the date is asked for.

Only a blank row is skipped. Everything else is completed or removed by the person, and the saved batch counts it. Test: `A_bulk_row_with_one_field_comes_back_with_its_problem` (11 cases). Browser check: `ui_check_p04d.cjs`.

## 4. Credit limit and waiting entries (section 4, GAP-018)

**No defect found.** A waiting entry uses the limit as soon as it is saved, also when the reports count only approved entries. The approval adds nothing. Five people who save 300 each at the same moment against a limit of 1,000: three are saved. Test: `Waiting_entries_together_never_pass_the_credit_limit`. It passed before and after.

**Not decided by us:** the limit is lowered, or the customer is put on hold, after an entry was saved. The approval does not stop then. Customer register, PB-Q19 and assumption A55.

## 5. Other points

| Section | Point | Answer | Status |
| --- | --- | --- | --- |
| 2 | Keep the test that every route gives the same result | Kept | Done |
| 3 | The workflow is provisional | The registers say so | PB-Q17 open |
| 5, 10 | Old stored answers | Corrected in `1d02f0a3`, after the commit that was reviewed: `P03_FOLLOWUP_REVIEW_RESPONSE.md` | GAP-027, not reviewed yet |
| 5 | Reversal, credit note, earlier periods, customer changed after a payment | No policy was added. Earlier versions of an invoice are not an accounting ledger | GAP-081, 082 open |
| 6 | Time measurements | Machine times with different input methods. No claim about people | GAP-088 open, ST-03 incomplete |
| 7 | Two people | A setting, off. Not called mandatory | GAP-021 open |
| 8 | Packages and end date of a quotation | No policy was added | GAP-090, 091 open |
| 11 | Going back to the database before P04 is not lossless | Recorded: restore the backup instead | **GAP-101**, High, P12 |
| 12 | Repomix | New file for this commit | GAP-057 stays |
| 13 | Structure and loading of reports | No rewrite | GAP-029, 030 open |
| 14 | Demonstrations | ST-02 NOT_RUN, ST-03 BLOCKED, ST-04 BLOCKED. Needed people and data: customer register, sections 0e and 3a | Waiting for the customer |
| 16 | Permission to publish | Not on file | GAP-051 open |
| 17 | Points for P05 | Noted for P05 | Not started |

## 6. Not claimed

No approval by the customer, operations or finance, no human productivity, no independent run and no production readiness.
