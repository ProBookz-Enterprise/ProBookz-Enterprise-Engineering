# Response to the independent P03 review

Review outcome: **PASS WITH ACCEPTED LIMITATIONS**, as bounded engineering acceptance. Financial acceptance: **PENDING**. Production: **NOT GRANTED**. P04: CONTINUE.

P03 itself is not changed. P03 commit `b20ccc4716c60130c5429d219a2471d7e2e57e63` and P04 commit `ca0562de0381ed564f06bdf61d62a550a5a87ac8` stay as submitted. The corrections are one new commit on top of P04.

| | |
| --- | --- |
| Source of the follow-up | Git tree `c2e02efb8e8de141a55d8dc4dd91e6620c929f92`. The commit and its results on the developer's computer are in `evidence/P04_followup_local/SUMMARY.txt` |
| Repomix | `evidence/repomix-P04-followup.xml`, 131 files, SHA-256 `b5e0cb47913b3cb8f74227515cc37ac79f59dbb548a50f8eaacef234085b072f` |
| Checks | `evidence/P04_followup_checks/README.md` |

"Done" means corrected and tested by us. Independent verification is pending. No finance rule was decided.

We checked every finding against the submitted P04 source first and wrote tests. Three defects were found and corrected: two about repeated requests, one about the customer details of an invoice. The other findings are limits that are now described, tested and kept open.

## 1. Findings of section 12

| Finding | What is true in P04 | What we did | Status | Gap |
| --- | --- | --- | --- | --- |
| Repeat protection needs covered routes and a key (Medium) | True. Without a key, the same row twice gives two entries. After 30 days the key is forgotten. **Two defects:** the lists of cheques, bills, cash books and card statements ignored the key; and a person whose role was lowered still got the stored answer of the old role (nothing was saved again) | The lists are covered. The present role and plan are checked before a stored answer is given, and another role gets "access_changed". A failure in the middle of a save leaves no entry and no key. Every POST route without this protection is in a list with the reason; a new route fails the test until somebody decides. **This is a bounded protection and not a guarantee against every duplicate** | Done, limits stay | GAP-027 |
| Old dates are worked out from present values (High) | True. There is no stored history of an old day | No history was invented. The finance check calls itself a provisional analytical view. Profit and loss, Partners and VAT show a note for a period that has ended | Label done. Open | GAP-082 |
| A later rejection changes earlier periods (High) | True. The entry leaves the old date too. The finance check lists the rejection. A deleted entry is only in the audit log | Tested and described. Which day must count is a decision of finance (PB-Q13, PB-Q20) | Open | GAP-082, 001 |
| No approved policy for immutable reversals (High) | True. Cancelling, rejecting and deleting keep the row and the log, but there is no reversal document | Not invented. The question is in the customer register, section 0d. We also found: an invoice with a payment can go to another customer. The payment stays with the person who paid and nothing is lost (tested), but nobody is asked | Open | GAP-081 |
| Old invalid values can stay (Medium) | True for old entries whose amounts are not touched. New or changed ones are refused | Described in the register. Cleaning old data belongs to the migration and needs finance | Open, P08 to P10 | GAP-002 |
| Changing the customer can refresh old invoice details (Medium) | Partly. Editing without another customer never refreshes them. Another customer brings that customer's details, which is right. **Defect:** going back to the first customer took the details of today | The details saved with the earlier version are used. Every step stays readable | Done | GAP-068 |
| One money effect on all paths (Medium) | Balances, credit check, statements, profit and loss, VAT and finance check use the same basic functions. Totals of single columns are still added up on their own | Listed in the register. No large change now | Open | GAP-029 |
| Checksum of the full Repomix (Low) | Not verified by the reviewer yet | `Get-FileHash evidence\repomix-P03.xml`, compare with `P03_SUBMISSION.md`. The new file is in the table above | Waiting for the reviewer | GAP-057 |

## 2. Repeated requests in detail (W04)

| Case | Result | Test |
| --- | --- | --- |
| No key | Saved again. The web app always sends a key; another program must do it itself | `Without_a_key_a_repeat_is_a_second_entry` |
| Same key within 30 days | Stored answer, nothing saved | `The_same_key_saves_once`, `Ten_clicks_at_the_same_moment_save_once` |
| Same key after 30 days | Saved again | `A_key_protects_for_30_days_and_not_longer` |
| Same key, other content, person or business | Refused, or a request of its own in the other business | `A_key_belongs_to_one_request_one_person_and_one_business` |
| Same key after the role changed or the access was removed | Refused | `A_repeat_needs_the_same_access_as_the_first_request` |
| Refused request, or a failure in the middle | No entry and no key; the retry is saved once | `A_refused_request_leaves_no_key_and_no_data`, `A_failure_late_in_the_request_leaves_nothing` |
| Routes | Lists that hold money are covered; the exceptions have a reason | `Lists_that_hold_money_are_saved_once_too`, `Every_saving_route_has_the_protection_or_is_on_this_list` |

## 3. Other points

| Work item | Request | Answer | Status |
| --- | --- | --- | --- |
| W02 | Finance confirms the agent fee; no automatic netting | The two agent balances are not set off against each other by the app. The question is PB-D04 | Open |
| W03 | The refusal of a negative VAT is not a tax policy | Written like this in both registers. PB-V03-03 is not accepted without conditions | Open, GAP-001, 002 |
| W04 | Keep the concurrency test of GAP-013 | It stays in the test suite and passed again on three PostgreSQL versions | Done |
| W05 | The matrix must be readable without code | `P03_FINANCE_CASES_EXPLAINED.md`: every case with a business explanation, amounts, expected and actual effects, difference, rule, who decides, approval status. All 35 are PENDING | Prepared. Signature open, GAP-085 |
| W06 | One regression for several lines, part of the work finished, both approvals, later rejection, old cutoff, nothing counted twice, no silent change | `An_old_date_is_worked_out_from_today_and_says_so`, together with `Dates_stay_apart_and_a_cutoff_can_be_repeated` | Done for the present behaviour. The policy is open |
| 10 | P02 corrections GAP-094 to 098 | Status "further verification pending". GAP-063 and 065 stay open; a recorded confirmation does not replace the customer | Open |
| 11 | Reviewer status for each named gap | Updated in the gap register. No gap was removed or renumbered, and the original evidence is unchanged | Done |
| 13 | ST-02 and ST-04 | ST-02 NOT_RUN, no authorised screens. ST-04 pending, no real data and no signature | Open, GAP-047, 085 |
| 14 | Publication permission | Not on file. A public repository is not a permission. We ask for the written permission of the source owner, or a private review | Open, GAP-051 |

## 4. P04 priorities of the review

These were already part of the submitted P04: the same result on every route, invoice and quotation steps, approval rights, locked approved entries, approval history, rejecting and correcting, changes by two people at once, and duplicates. See `P04_SUBMISSION.md`, section 3. P04 is not reviewed yet.

## 5. Not claimed

No finance or customer approval, no certified historical accounts, no reversal policy, no protection against every duplicate, no independent run and no production readiness.
