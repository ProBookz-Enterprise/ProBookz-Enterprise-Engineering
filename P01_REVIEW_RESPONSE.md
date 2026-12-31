# Response to the independent P01 review

Review outcome: PASS WITH ACCEPTED LIMITATIONS. P02: CONTINUE. "Done" means corrected and tested by us in the P02 commit. Independent verification is pending.

| Review section | Request | What we did | Status | Gap |
| --- | --- | --- | --- | --- |
| 3 | Check references by column and kind of target | Each id is compared with the old value of its own column and kind. The weakness was real: the new tests fail on the check before the correction (`evidence/P02_checks/reference_check_before.txt`) | Done | GAP-069 |
| 3 | Tell unchanged old references from new ones | An unchanged wrong id of an old row can stay while the row is edited. It cannot move, and it cannot come back after a correction | Done | GAP-069, 046 |
| 3 | Look at the business of new rows | Only new rows of the same kind and business count. A row cannot be moved to another business | Done | GAP-070 |
| 3 | Test: id moved between fields | `An_id_cannot_move_to_another_column` | Done | GAP-069 |
| 3 | Test: wrong kind | `The_kind_of_account_must_fit_the_id` | Done | GAP-069 |
| 3 | Test: new rows of another business | `New_rows_count_only_for_their_own_business` | Done | GAP-070 |
| 3 | Test: old rows with wrong references | `An_old_row_with_a_wrong_reference_can_be_edited_but_not_made_worse` | Done | GAP-069 |
| 4 | Keep PB-Q17, 46, 48, 57 open. Staff can work out the profit | All stay open. The visible amounts are assumption A27; nothing was hidden | Open | GAP-042 |
| 4 | Full approval workflow in P04 | Your list is in the gap. It stays Critical and open | Open | GAP-012 |
| 6 | Restricted database login, runtime rights, readiness | The present controls stay. The API login was refused all 12 forbidden actions (`runtime_login_check.txt`). Production setup is P12 | Part done, open | GAP-071, 045 |
| 6 | Fresh install and upgrade on the final source | Repeated on the final P02 source, with PostgreSQL 16.16 and 18.4 for the fresh install and 16.16 for the upgrade | Done | GAP-072 |
| 6 | Audit log in later phases | Openings, rules, packages and settings write person, business, old and new value. Approve all is still P04, backup P12 | P02 part done | GAP-014, 020 |
| 7 | Search must follow the access rights | P02 adds no search category and no role. The P01 search test runs again | Done for P02 | |
| 7 | ST-02 stays NOT_RUN | No authorised screens were supplied | NOT_RUN | GAP-047 |
| 8 | Localization | The new pages use the text file. No language was added | Open | GAP-040, 041 |
| 9 | Use a real database for acceptance | All 147 tests ran on PostgreSQL. A run without a database shows 41 skipped tests and does not count | Done | |
| 9 | Keep the workbook results | 43 of 43 runs match, on two PostgreSQL versions | Done | |
| 10 | Reviewer disposition per gap | New field "Independent reviewer status" in the register, in your words | Done | All |
| 11 | Architecture step by step | Rules, openings and settings have one service each. Older features are not moved | Open | GAP-029 |
| 12 | Speed | Your list is in the gap. One user only so far | Open | GAP-030 |
| 13 | Evidence for expired access | Test `Expired_access_is_refused`: token, refresh cookie, invitation, password link, subscription | Done | GAP-073 |
| 13 | Checksum of the Repomix | `Get-FileHash evidence\repomix-P02.xml`, compare with `P02_SUBMISSION.md` | Waiting for the reviewer | GAP-057 |
| 14 | Source ownership and publication permission | Not confirmed. It stays open | Open | GAP-051 |
| 15 | No production use of the affected money functions | Stated in the submission | Noted | GAP-012, 013 |

## New gaps from this review

GAP-069 and GAP-070 (High, resolved), GAP-071 (High, open, P12; it holds both database items of section 13), GAP-072 and GAP-073 (Medium, resolved). The screen comparison and the checksum stay in GAP-047 and GAP-057.
