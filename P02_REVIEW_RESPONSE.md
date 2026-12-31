# Response to the independent P02 review

Review outcome: PASS WITH ACCEPTED LIMITATIONS. P03: CONTINUE. "Done" means corrected and tested by us in the P03 commit. Independent verification is pending.

The reviewer found the points by reading the source. We wrote 10 new tests and ran them on the build before the corrections: all 10 failed (`evidence/P03_checks/review_findings_before.txt`). On the corrected source all 10 pass, on PostgreSQL 16.16, 17.12 and 18.4.

## 1. Findings of section 14

| Finding | What was true | What we did | Tests | Status | Gap |
| --- | --- | --- | --- | --- | --- |
| Service charge against the resolved rule (High) | True. Bulk entry, the entry form and the invoice form accepted another charge, and the invoice form also another discount | One check for quick entry, bulk entry, work items, entry form and invoice form. Another amount needs the owner, a manager or the CFO with a reason of at least 10 letters. Rule and reason stay on the entry. Unchanged old prices can be saved again | `The_price_of_the_rule_holds_on_every_route`, `A_changed_price_is_checked_and_an_old_one_stays` | Done. Provisional: a package and a quotation keep their own price | GAP-064 |
| Visibility of the rule answer (High) | True. Every role got price, discount, commission, fee and rule ids, also for a PRO | Finance roles get everything, staff the amounts for the job, a PRO commission and fee only. The same for the rule saved on an entry. While the rules are off, only finance roles get an answer. Plan and business are checked as before | `A_role_gets_only_the_rule_values_it_works_with` | Done. The customer confirms the role table (PB-Q46) | GAP-094 |
| Activation without confirmed authority (High) | True. One tick in Settings was enough | Switching on asks who confirmed, when, and where it is written. The log keeps this with the exact list of rules and a fingerprint. A rule approved later needs the same. An imported backup starts with the rules off. The rules stay off | `Rules_are_switched_on_only_with_a_recorded_confirmation` | Control done. The confirmation itself is open | GAP-095, 063 |
| Opening balances and other write paths (Medium) | You named it as a risk. It is a real defect: a card limit saved at the same moment removed the opening debt (300 became 0), one name was saved twice, and a second correction replaced the first | These changes wait for each other, per business. A correction must name the amounts that the person saw | `A_new_card_limit_and_an_opening_balance_at_the_same_moment_keep_the_debt`, `The_same_new_name_and_an_archive_at_the_same_moment_give_one_clear_result`, `A_correction_belongs_to_the_amount_on_the_screen` | Done | GAP-096 |
| Version 0 in settings (Medium) | True. Version 0, or no version, was accepted. No older program needs it | The present version is always needed, also for planned changes | `An_old_missing_or_zero_version_never_overwrites_the_settings` | Done | GAP-097 |
| Planned settings changes in conflict (Medium) | True. A change approved as 5 to 6 was applied over another value | It does not start. It is shown as "Not started" with both values, and the owner or CFO approves again or cancels. The history keeps asked, approved, applied and changed later | `A_planned_change_never_starts_over_another_value`, `Planned_changes_follow_each_other_and_a_cancelled_one_stops_the_next` | Done | GAP-098 |
| Opening date and older entries | True, with a warning on the page | Not changed. Finance must decide. No real opening balance is entered | | Open, PB-Q37 | GAP-065 |
| Speed on the final source (Medium) | True for P02 | Measured on the final P03 source, with an opening list of 2,000 rows. Several users, memory and number of queries come in P11 | `speed.txt`, `speed_openings.py` | Part done, open | GAP-030 |
| Independent checksum of the Repomix (Low) | Not done yet | `Get-FileHash evidence\repomix-P03.xml`, compare with `P03_SUBMISSION.md` | | Waiting for the reviewer | GAP-057 |

## 2. Other points

| Review section | Request | Answer | Status | Gap |
| --- | --- | --- | --- | --- |
| 3 | No PRO commission formula, statement later | No formula was made | Open | GAP-067 |
| 3 | Settlement with archived parties stays possible, documents do not change | Kept from P02. Since P03 an issued document also keeps the customer's name, TRN and address | Done | GAP-068 |
| 4 | The amount steps and the fine case are not a policy of the customer | Written in the register | Open, PB-Q21, PB-Q22 | GAP-063 |
| 5 | The correction of an opening balance is not a final accounting rule | Written in the customer register, section 0b | Open, PB-Q39 | GAP-065 |
| 6, 8 | Present settings must not change saved transactions | Old invoices keep the VAT rate. Card limit and agent settings no longer change old balances (tests of P02 kept). Two settings change what a report counts, on purpose: only finally approved entries, and VAT on expenses (assumption A50) | Done | GAP-019, 058, 059 |
| 7 | Keep the reference tests | All are in the 218 tests | Done | GAP-069, 070 |
| 8 | Describe the changes as bounded financial integrity corrections | Corrected in `P03_SUBMISSION.md`, section 2, for P02 and P03 | Done | |
| 8 | Independent expected results | 35 cases with a second calculation outside the app, and the workbook. Finance has not signed them | Part done | GAP-085 |
| 9 | Acceptance only with a real database | 218 of 218 on three PostgreSQL versions. A run without a database skips 71 tests and does not count | Done | |
| 10 | Tenant protection for every new table | The new table has row security; the P01 test checks every table. Foreign keys and the production login stay open | Part done | GAP-044, 045, 071 |
| 11 | Move calculations out of the API step by step | The effects, the amount rules and the state changes are outside the API. Openings, rules, settings and invoices still use the database from the API project | Part done, open | GAP-029 |
| 12 | ST-02 stays NOT_RUN | No authorised screens were supplied. Nothing is called accepted | NOT_RUN | GAP-047 |
| 14 | Reviewer status for every gap | Updated with your P02 words | Done | All |
| 15 | GAP-051 is needed now, not only in P12 | Target changed. Written permission is not on file. We ask for a private review until then | Open | GAP-051 |
| 16 | P7, negative VAT, rounding, credit | Provisional behaviour or refusal, see `P03_FINANCE_MATRIX.md`, section 4 | Open where finance decides | GAP-001, 002, 077 |

## 3. Not claimed

No customer decision, no finance signature, no real opening balance, no independent run and no production readiness.
