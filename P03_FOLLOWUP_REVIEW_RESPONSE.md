# Response to the review of the P03 follow-up

Review outcome: **PASS WITH ACCEPTED LIMITATIONS**, development continues. No finance approval. Production: NOT GRANTED. P04 gets its own review.

The reviewed commits stay as they are. This is one new commit on top of `8e89e33f887544abe4ede55c10e8fbe751b195d3`.

| | |
| --- | --- |
| Source | Git tree `f2f62ed30af5a6d66e4cb853fabfba7f6408b2dc`. Commit and results on the developer's computer: `evidence/P04_followup2_local/SUMMARY.txt` |
| Repomix | `evidence/repomix-P04-followup2.xml`, 131 files, SHA-256 `66b073d6dbfad93a662b489a2451bd3c0477837c9c845e06ba9459c6c83e45f4` |
| Checks | `evidence/P04_followup2_checks/README.md` |

"Done" means corrected and tested by us. Independent verification is pending.

## 1. The new finding (section 3, GAP-027, High)

**The risk was real.** We reproduced it: an answer stored by a version that did not keep the role was shown again after the role was lowered.

Now nobody gets such an answer, whatever the present role is, because nobody can tell for whom it was made. The server says "saved already, look in the list" (`access_unknown`) and does not run the request again.

| The reviewer asked for | Test |
| --- | --- |
| A request stored before roles were kept | `An_answer_saved_before_roles_were_kept_is_never_shown_again`: bulk entry, invoice and payment, stored in the old form |
| The role is lowered afterwards | Same test: manager becomes staff |
| The page is still open to the person | Same test checks it |
| The old answer is not shown | Same test: a marked secret in the answer never appears, also not for the old role |
| The transaction is not run again | Same test: number of rows and balance of the customer stay the same |
| Plan and other changes of access | `Every_other_change_of_access_stops_a_repeat_too`: another staff file, an ended subscription, a smaller plan. `A_repeat_needs_the_same_access_as_the_first_request`: role changed, access removed |

**Found on the way.** After a refusal of this kind the web app forgot its key. If the person pressed Save once more, the payment was saved twice. The app keeps the key now, for up to 10 minutes. A browser check showed two payments before and one now.

## 2. Other points

| Section | Point | Answer | Status |
| --- | --- | --- | --- |
| 3 | Not an unconditional protection against duplicates | Written like this in the register and in the README of the app. Without a key, and after 30 days, a repeat is saved | GAP-027, limits stay |
| 4 | Keep the test of the invoice details | Kept. An invoice moved to another customer after a payment stays a question for finance | GAP-068 done, GAP-081 open |
| 5 | Historical figures | No policy was added. The labels stay | GAP-082 open |
| 6 | Finance cases and customer decisions | All 35 cases are unsigned. Nothing was decided | GAP-001, 002, 063, 065, 081, 082, 085 open, ST-04 pending |
| 7 | Upgrade, speed and timing were not repeated | Not repeated now either, for the same reason. They are planned for the next integrated validation on the final source | Planned |
| 8 | Repomix checksum | Waiting for the reviewer: `Get-FileHash evidence\repomix-P04-followup2.xml` | GAP-057 stays |
| 9 | "0 Critical" is only the developer's number | The register says so at the top. GAP-012 waits for the P04 review | Done |
| 10 | No rewrite | None was made | GAP-029, 030 open |
| 11 | Publication permission | Not on file. The project coordination must settle it | GAP-051 open |

## 3. One more correction (GAP-100, Low)

Two older tests had the day 2026-12-20 typed in. One of them fails from January 2027 on. The app was right, the test was not. **If somebody repeats the tests of the earlier commits now, this one test fails.** It is corrected in this commit.

## 4. Not claimed

No finance or customer approval, no certified historical accounts, no protection against every duplicate, no independent run and no production readiness.
