# Cumulative Gap Register

**Updated with P04.1 (2027-01-01). 105 gaps: 59 Resolved, 44 Open, 2 Deferred, 0 Accepted.**
Still open or deferred: 0 Critical, 11 High, 23 Medium, 12 Low. These numbers are reported by the developer. 0 Critical does not mean that a reviewer has verified it.

- GAP-001 to GAP-032 come from P00. GAP-033 to GAP-055 were added in P01, GAP-056 and GAP-057 after the P00 review, GAP-058 to GAP-068 in P02, GAP-069 to GAP-073 after the P01 review, GAP-074 to GAP-085 in P03, GAP-094 to GAP-098 after the P02 review, GAP-086 to GAP-093 and GAP-099 in P04, GAP-100 after the P03 follow-up, GAP-101 and GAP-102 after the P04 review, and GAP-103 to GAP-105 in P04.1. No number was reused or removed.
- P02 changed GAP-023 (resolved), GAP-029, GAP-030, GAP-040, GAP-047 and one typing mistake in GAP-057. After the P01 review: GAP-012, GAP-015, GAP-017, GAP-029, GAP-030, GAP-045, GAP-051 and GAP-057.
- P03 resolved GAP-011, 013, 018, 019, 027, 031, 064, 068, 074, 075, 083 and 094 to 098, and changed GAP-001, 002, 014, 029, 030, 051, 057, 063 and 065. The P02 review arrived on 2026-12-31: `P02_REVIEW_RESPONSE.md`.
- P04 resolved GAP-003, 010, 012, 014, 079, 080, 086, 087 and 099, and changed GAP-021, 029, 030, 040, 047, 063, 064, 066, 076 and 081. The P03 review arrived later on the same day: `P03_REVIEW_RESPONSE.md`. It changed GAP-002, 027, 029, 057, 068, 081, 082 and 085 and the reviewer status of all gaps it names. Its findings belong to these existing gaps, so no new number was needed. P04 was reviewed on 2027-01-01.
- The review of this follow-up arrived on 2027-01-01: `P03_FOLLOWUP_REVIEW_RESPONSE.md`. It changed GAP-027 and the reviewer status of all gaps it names. GAP-100 was found by us and is new.
- The independent P04 review arrived on 2027-01-01: `P04_REVIEW_RESPONSE.md`. It changed GAP-003, 012, 014, 018 and the reviewer status of all gaps it names. GAP-101 comes from that review. GAP-102 was found by us.
- P04.1 (screens only) arrived on 2027-01-01 with the last P04 review. It opened GAP-057 again, as that review asked, changed GAP-040, 041, 047, 049 and 102, and added GAP-103 to 105. It closes no gap of an earlier phase.
- Three different things are kept apart: resolved by the developer, source and evidence inspected by the reviewer, and independently verified. No gap has reached the third one.
- **Independent reviewer status**: Text in quotes is from the P01 or P02 review. The words after "P03 review" are a short form of that review. "Correction evidenced" means that the reviewer inspected source and submitted evidence. The reviewer ran no tests, so no gap is independently reproduced, and no gap is formally accepted as a limitation of its own.
- **Resolved** means corrected and tested by us. It is not an independent acceptance: every resolved gap says "Independent verification: PENDING" until the reviewer confirms it.
- Severity and target of 14 gaps come from the independent P00 review, section 9. For the others, severity, owner and target are our proposals.
- **Commit** names the exact source: the P00 commit by its SHA, the later commits by their Git tree, because the tree is known before the commit exists. `git rev-parse "HEAD^{tree}"` shows it. P01 is commit `afa3ca3299eacb3651ea311056aec1f3bbe853ea`; P02 is `2240e1a65a0db4705a2d8f2c7addc8fc09997055`; `P03_SUBMISSION.md` has the SHA of P03 and `P04_SUBMISSION.md` the SHA of P04. "Sahir" is the person who runs the step on the real repository.
- Paths starting with `evidence/` are in this repository. Other paths are in the application repository.

## Overview

| ID | Gap | Category | Severity | From | Target | Status |
| --- | --- | --- | --- | --- | --- | --- |
| GAP-001 | Fixed commission counts before the work is finished | Financial correctness | Medium | P00 | P08 | Open |
| GAP-002 | VAT goes negative when the discount is above the service charge | Financial correctness | High | P00 | P08 | Open |
| GAP-003 | Bulk entry fails with a blank customer | Functional parity | Medium | P00 | P04 | Resolved |
| GAP-004 | A package has a known high severity vulnerability | Security and tenant isolation | High | P00 | P01 | Resolved |
| GAP-005 | Mixed EF Core versions | Engineering quality | Low | P00 | P01 | Resolved |
| GAP-006 | EF tools are older than the runtime | Engineering quality | Low | P00 | P01 | Resolved |
| GAP-007 | Development certificate is not trusted | Engineering quality | Low | P00 | P01 | Open |
| GAP-008 | Build files are saved in Git | Engineering quality | Medium | P00 | P01 | Resolved |
| GAP-009 | PostgreSQL version differs from the README | Engineering quality | Low | P00 | P01 | Resolved |
| GAP-010 | Quick entry offers to save a negative total, then refuses | UI/UX | Low | P00 | P04 | Resolved |
| GAP-011 | Cannot add a line to a saved invoice or quotation | Functional parity | High | P00 | P04 | Resolved |
| GAP-012 | Approved rows can be edited by staff | Security and tenant isolation | Critical | P00 | P01 (who may change), P04 (workflow) | Resolved |
| GAP-013 | One quotation can become several invoices | Financial correctness | Critical | P00 | P03, P04 | Resolved |
| GAP-014 | Approve all leaves no audit record | Security and tenant isolation | High | P00 | P04 | Resolved |
| GAP-015 | Bulk entry accepts another business's cash book | Security and tenant isolation | Critical | P00 | P01 | Resolved |
| GAP-016 | Pay data is visible to every staff login | Security and tenant isolation | High | P00 | P01 | Resolved |
| GAP-017 | No row-level security in the database | Security and tenant isolation | High | P00 | P01 | Resolved |
| GAP-018 | Bulk entry skips the negative-amount and credit checks | Financial correctness | High | P00 | P03 | Resolved |
| GAP-019 | Editing an issued invoice changes its VAT rate | Financial correctness | High | P00 | P03 | Resolved |
| GAP-020 | Backup leaves out uploaded files | Engineering quality | High | P00 | P07, P12 | Open |
| GAP-021 | One person can give both approvals | Security and tenant isolation | Medium | P00 | P04 | Open |
| GAP-022 | PRO login has wide rights | Security and tenant isolation | Medium | P00 | P01 | Resolved |
| GAP-023 | Settings changes are not logged | Security and tenant isolation | Medium | P00 | P02 | Resolved |
| GAP-024 | Five dashboard alert links are broken | UI/UX | Medium | P00 | P01 | Resolved |
| GAP-025 | Expiry link opens the list, not the company | UI/UX | Low | P00 | P01 (was P07) | Resolved |
| GAP-026 | Staff cannot see their reminders | UI/UX | Medium | P00 | P09 | Open |
| GAP-027 | Same bulk entry can be saved twice | Financial correctness | High | P00 | P03, P04 | Resolved |
| GAP-028 | Documents do not match the source | Engineering quality | Low | P00 | P01 | Resolved |
| GAP-029 | Business rules sit in the API layer | Clean Architecture | High | P00 | P01 onward, step by step | Open |
| GAP-030 | Reports load the whole business | Database and performance | High | P00 | P03 onward, P11 | Open |
| GAP-031 | No warning when two people edit one record | Engineering quality | High | P00 | P03, P04 | Resolved |
| GAP-032 | Two rounding rules are used | Financial correctness | Low | P00 | P08 | Open |
| GAP-033 | Removed people kept access until their token ended | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-034 | Switching business left the old business's figures on the dashboard | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-035 | Two browser tabs could mix two businesses | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-036 | Platform admin skipped the rules inside a business and left no trace | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-037 | Role changes, invitations and reset links were not in the audit log | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-038 | Private reminders were visible to everyone | Security and tenant isolation | Medium | P01 | P01 | Resolved |
| GAP-039 | A badly formed request gave error 500 | Functional parity | Medium | P01 | P01 | Resolved |
| GAP-040 | Most screens still have English text inside | UI/UX | Medium | P01 | P02 to P10 | Open |
| GAP-041 | Arabic and right-to-left are not released | Functional parity | Medium | P01 | P10 | Deferred |
| GAP-042 | Staff could see profit figures of entries | Security and tenant isolation | High | P01 | P01 | Resolved |
| GAP-043 | Signing out does not end the access token at once | Security and tenant isolation | Medium | P01 | P11 | Open |
| GAP-044 | The database has no foreign keys between business tables | Database and performance | Medium | P01 | P03 to P06 | Open |
| GAP-045 | Row security changes backup and hand work in the database | Deployment readiness | Medium | P01 | P12 | Open |
| GAP-046 | Old entries may still hold ids of another business | Security and tenant isolation | Medium | P01 | P10 | Open |
| GAP-047 | No approved reference screens for the shell and the P02 screens | UI/UX | Low | P01 | P04 | Deferred |
| GAP-048 | Basic plan in the code differs from the README | Functional parity | Medium | P01 | P10 | Open |
| GAP-049 | Accessibility is only partly checked | UI/UX | Medium | P01 | P11 | Open |
| GAP-050 | No automatic build and test on each push | Testing and regression | Medium | P01 | P11 | Open |
| GAP-051 | Source ownership and publication permission are not confirmed | Pending approvals | High | P00 | Now (project coordination), P12 | Open |
| GAP-052 | P00 scope baseline (ST-01) and signatures are missing | Pending approvals | Medium | P00 | P12 | Open |
| GAP-053 | Two workbook parts could not be compared | Testing and regression | Medium | P00 | P08 | Open |
| GAP-054 | P00 and P01 checks had run on the baseline ZIP, not on the Git commit | Testing and regression | Medium | P00 | P01 | Resolved |
| GAP-055 | Support can make a password link for any user | Security and tenant isolation | Medium | P01 | P10 | Open |
| GAP-056 | Code analyzer crashed on every build | Engineering quality | Low | P00 | P01 | Resolved |
| GAP-057 | P00 Repomix was not complete and its checksum was not verified by the reviewer | Testing and regression | Low | P00 | Next review (was P01) | Open |
| GAP-058 | Changing a card limit changed the debt of the card | Financial correctness | High | P02 | P02 | Resolved |
| GAP-059 | Changing how an agent settles changed old balances | Financial correctness | High | P02 | P02 | Resolved |
| GAP-060 | Opening balances could be changed in the normal forms | Financial correctness | High | P02 | P02 | Resolved |
| GAP-061 | Staff could change the credit limit and hold of a customer | Security and tenant isolation | Medium | P02 | P02 | Resolved |
| GAP-062 | Used parties could only stay in the lists for ever | Functional parity | Medium | P02 | P02 | Resolved |
| GAP-063 | Service rules are ready but switched off | Pending approvals | High | P02 | After the answer to PB-Q21 and PB-Q22 | Open |
| GAP-064 | Discount and charge in the invoice form are not checked by the rules | Functional parity | High | P02 | P03, P04 | Resolved |
| GAP-065 | Real opening balances are not reconciled or approved | Pending approvals | High | P02 | P10, P12 | Open |
| GAP-066 | Excel files cannot be imported directly | Functional parity | Low | P02 | P10 | Open |
| GAP-067 | No statement for a PRO or referrer | Functional parity | Medium | P02 | P05, P08 | Open |
| GAP-068 | An issued invoice shows the present name and TRN of the customer | Financial correctness | Medium | P02 | P03, P07 | Resolved |
| GAP-069 | Reference check compared an id with all old ids of the row | Security and tenant isolation | High | P01 | P02 | Resolved |
| GAP-070 | Reference check accepted a new row without looking at its business | Security and tenant isolation | High | P01 | P02 | Resolved |
| GAP-071 | Production must run with a restricted database login | Deployment readiness | High | P01 | P12 | Open |
| GAP-072 | Fresh install and upgrade were not repeated on the final P01 source | Testing and regression | Medium | P01 | P02 | Resolved |
| GAP-073 | No traceable test for expired access | Testing and regression | Medium | P01 | P02 | Resolved |
| GAP-074 | Changing the type of a used cash book changed old balances | Financial correctness | High | P03 | P03 | Resolved |
| GAP-075 | An agent's card without an agent: the debt was in no balance | Financial correctness | High | P03 | P03 | Resolved |
| GAP-076 | Commission or agent fee without an agent | Financial correctness | Medium | P03 | P04 | Open |
| GAP-077 | Rounding when VAT is inside the typed amounts | Financial correctness | Low | P03 | P08 | Open |
| GAP-078 | Work finished later changes the profit of an old month | Financial correctness | Medium | P03 | P08 | Open |
| GAP-079 | A rejected line stays in the printed invoice total | Financial correctness | Medium | P03 | P04 | Resolved |
| GAP-080 | Editing an entry does not calculate the VAT again | Financial correctness | Medium | P03 | P04 | Resolved |
| GAP-081 | No credit note or reversal document | Functional parity | Medium | P03 | P08 | Open |
| GAP-082 | Entries in a filed VAT period or an old month can still change | Financial correctness | High | P03 | P08 | Open |
| GAP-083 | The bills that a payment covers could not be changed | Functional parity | Medium | P03 | P03 | Resolved |
| GAP-084 | Old approvals have no date | Testing and regression | Low | P03 | P08 | Open |
| GAP-085 | The finance cases are not signed | Pending approvals | High | P03 | P08 | Open |
| GAP-086 | Converting an old quotation could change its total without a word | Financial correctness | Medium | P04 | P04 | Resolved |
| GAP-087 | The employee of a job was missing on two of the entry ways | Functional parity | Medium | P04 | P04 | Resolved |
| GAP-088 | No approved target for the speed of entry | Pending approvals | Medium | P04 | P11 | Open |
| GAP-089 | Work items show the first 500 only | Database and performance | Low | P04 | P11 | Open |
| GAP-090 | A quotation has no end date that the app checks | Functional parity | Low | P04 | P10 | Open |
| GAP-091 | Packages have no steps with dates or responsible people | Functional parity | Medium | P04 | P10 | Open |
| GAP-092 | The customer type "advance" is only a label | Financial correctness | Medium | P04 | P05 | Open |
| GAP-093 | Services with the same profit have no fixed order in Profit and loss | Engineering quality | Low | P04 | P08 | Open |
| GAP-094 | Rule answers showed more than a role needs | Security | High | P03 | P03 | Resolved |
| GAP-095 | Automatic rules could be switched on without a recorded confirmation | Pending approvals | High | P03 | P03 | Resolved |
| GAP-096 | Opening balances and other changes at the same moment | Financial correctness | Medium | P03 | P03 | Resolved |
| GAP-097 | Settings could be saved without the present version | Financial correctness | Medium | P03 | P03 | Resolved |
| GAP-098 | A planned settings change could start over another value | Financial correctness | Medium | P03 | P03 | Resolved |
| GAP-099 | The reason for another price was lost on a quotation | Financial correctness | Low | P04 | P04 | Resolved |
| GAP-100 | Two tests had December 2026 typed in | Engineering quality | Low | P04 | P04 | Resolved |
| GAP-101 | Going back to the database before P04 loses data | Database and performance | High | P04 | P12 | Open |
| GAP-102 | Approving payroll, leave and a service rule does not say which version was seen | Security and tenant isolation | Medium | P04 | When service rules are next authorized; payroll and leave P09 | Open |
| GAP-103 | "Skip to the content" is printed over invoice lines | UI/UX | Low | P04 | P04.1 | Resolved |
| GAP-104 | Small points of the look that are left | UI/UX | Low | P04.1 | P10 | Open |
| GAP-105 | The web app loads as one file | Engineering quality | Low | P04.1 | P12 | Open |

## By category

| Category | All | Not resolved |
| --- | --- | --- |
| Clean Architecture | 1 | 1 |
| Database and performance | 4 | 4 |
| Deployment readiness | 2 | 2 |
| Engineering quality | 12 | 4 |
| Financial correctness | 25 | 8 |
| Functional parity | 14 | 7 |
| Pending approvals | 7 | 6 |
| Security | 1 | 0 |
| Security and tenant isolation | 23 | 5 |
| Testing and regression | 7 | 4 |
| UI/UX | 9 | 5 |

## Details

### GAP-001: Fixed commission counts before the work is finished

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** Fixed referral commissions counted before job completion
- **Evidence:** `evidence/P00_workbook/decision_and_defect_results.json`. This is workbook issue P7
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Profit is reduced before the work is done. In the test, unfinished work showed a net of -20.00.
- **Provisional decision:** Keep the supplied behaviour. No rule is invented. Since P03 the profit and loss page says how much of the commission is on work that is not finished.
- **Proposed correction:** Apply one rule after the owner and finance decide (PB-D05). Keep the rule by date, so old figures do not change.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** Part done in P03: the amount is shown apart (test `Fixed_commission_on_open_work_is_shown_apart`, `evidence/P03_screenshots/profit-loss.png`). The rule itself waits for the owner (PB-D05).
- **Independent reviewer status:** Not named in the P01 review. P02 review, section 14: principal outstanding, P03. P03 review: financial decision pending (section 11). Stays open. P03 follow-up review: remains open, customer or finance decision pending (section 6). Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Application/Ledger/Ledger.cs:217`. **Requirement:** PB-R08-06

### GAP-002: VAT goes negative when the discount is above the service charge

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** VAT goes negative when discount exceeds service charge (Tested: Service charge 50, Discount 100 -> Customer total -52.50, VAT -2.50)
- **Evidence:** Manual P00 test (reported); `evidence/P00_workbook/decision_and_defect_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** High
- **Business and technical impact:** Bulk entry saves this row, so output VAT and the customer balance become too low. Quick entry and invoice refuse it with error 400.
- **Provisional decision:** Refuse it on every route until finance decides. Without VAT a discount above the charge can still be saved, because the customer's own files have such rows. Old rows stay as they are and can be corrected.
- **Proposed correction:** After finance decides (PB-D05, PB-D08), use one shared check for every entry route.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** Part done in P03: no route can save a negative VAT any more (tests Wrong_amounts_are_refused_on_every_route, Old_wrong_rows_can_still_be_approved_and_corrected; finance case F32). The tax rule waits for finance. After the P03 review: the refusal is a technical safety measure, not an approved tax rule. Old entries with a negative VAT can stay as they are while their amounts are not touched; the finance check lists them. Cleaning them is part of the migration in P10 and needs the decision of finance.
- **Independent reviewer status:** Not named in the P01 review. P02 review, section 14: principal outstanding, P03. P03 review: technical refusal evidenced, policy pending (sections 5 and 11); unchanged old invalid values, Medium, P08 to P10 (section 12). P03 follow-up review: remains open, customer or finance decision pending (section 6). Not independently reproduced.
- **Linked gaps:** GAP-018
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`. **Requirement:** PB-R03-05

### GAP-003: Bulk entry fails with a blank customer

- **Originating phase:** P00
- **Category:** Functional parity
- **Description:** Bulk Entry fails when Customer is left blank/walk-in: API throws BadHttpRequestException because empty customerId cannot be parsed as Guid. Frontend shows "Something went wrong. Please try again."
- **Evidence:** Manual P00 test (reported), `evidence/01_bulk_entry_error.png`; `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf Extended in the P04 review correction, Git tree 22e4fb29b80a16499dc6d9a685f84769eea791f0.
- **Severity:** Medium
- **Business and technical impact:** Staff cannot save a walk-in row and are not told why. The extra checks also got error 500, not 400, for any badly formed request.
- **Provisional decision:** A blank customer is refused. Walk-in customers use Quick entry until the customer answers (register item Walk-in).
- **Proposed correction:** Check for a blank customer before sending. Return error 400 with a clear message for bad input. Add walk-in only after the customer answers.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** A row without a customer is refused with "Choose the customer." and stays on the screen; the other rows can be saved. Tests: `No_row_disappears_silently`, `Two_hundred_rows_lose_nothing_and_post_nothing_twice`; browser check "bulk 200 rows". Independent verification: PENDING. If walk-in rows are wanted, that is a new rule (register item Walk-in). After the P04 review: the concern was right. A row with only a customer, staff member, agent, cash book, employee or date was skipped without a word, also from a file. Now only a blank row is skipped; one filled field makes it a row that must be completed or removed, and the saved batch counts it. Two related points were corrected: a row with a customer, a day and a number but no service and no amount was saved as an entry of 0.00, now it is a problem of that row; a row of a file without a date took the day of today, now the date is asked for. Test `A_bulk_row_with_one_field_comes_back_with_its_problem` (11 cases, 9 failed before); browser check `ui_check_p04d.cjs`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. P04 review: pass with limitations; a row with only identifiers, a date or other partial input must not disappear silently, Medium, to verify (section 2). Verified and corrected by us, that correction is not reviewed yet. Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:18`, `api/src/ProBookz.Api/Common/Common.cs:28`. **Requirement:** PB-R04-05

### GAP-004: A package has a known high severity vulnerability

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** Build warning NU1903: Package 'Microsoft.Bcl.Cryptography' 10.0.2 has a known high severity vulnerability (GHSA-jhxf-6qff-p2jg)
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`. The NuGet vulnerability list names versions 10.0.0 to 10.0.15 as affected (checked 2026-12-29)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** The app ships a package with a published security problem. Whether this app can be attacked through it was not checked.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Use version 10.0.16 or later, which is outside the affected range. Then run the tests and check that NU1903 is gone.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Fixed by exact package versions. `dotnet list package --vulnerable` reports no vulnerable package in all 5 projects (`evidence/P01_checks/build.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced; retain package regression". Not independently reproduced.
- **Independent P00 review:** High, target P01
- **Source at P00:** `api/src/ProBookz.Api/ProBookz.Api.csproj`. The package comes in through the JWT sign-in package. **Requirement:** PB-R11-01

### GAP-005: Mixed EF Core versions

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** EF Core version conflicts during build/test: Microsoft.EntityFrameworkCore 10.0.15 vs 10.0.16 (and Relational, Abstractions)
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** The build works, but the version used at run time is not obvious. This causes 3 of the 9 build warnings.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Set one EF Core version for all projects and run the tests again.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** One EF Core version (10.0.16) in `api/Directory.Packages.props`. The build shows no version conflict (`evidence/P01_checks/build.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced". Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Infrastructure/ProBookz.Infrastructure.csproj`. **Requirement:** PB-R00-02

### GAP-006: EF tools are older than the runtime

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** EF tools version 10.0.14 is older than runtime 10.0.16 during migration
- **Evidence:** Manual P00 test (reported)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** The migration ran. A later migration could behave differently on another computer.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Fix the tool version in the repository, so that everyone uses the same one.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** `api/.config/dotnet-tools.json` fixes dotnet-ef 10.0.16. The P01 migration was made and applied with it. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced". Not independently reproduced.
- **Source at P00:** Local tool on the test computer. **Requirement:** PB-R00-02

### GAP-007: Development certificate is not trusted

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** ASP.NET Core developer certificate is not trusted (warning during API startup)
- **Evidence:** Manual P00 test (reported)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Low
- **Business and technical impact:** Local only. HTTPS on the test computer shows a warning.
- **Provisional decision:** Add the setup step. No app change.
- **Proposed correction:** Add `dotnet dev-certs https --trust` to the setup steps. No app change.
- **Owner:** Sahir
- **Target phase:** P01
- **Status:** Open
- **Closure evidence:** The setup step is in README section 2. It was not run on a Windows computer yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.
- **Source at P00:** Local computer setup. **Requirement:** PB-R00-02

### GAP-008: Build files are saved in Git

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** Initial baseline commit included build artifacts (`obj/`, `bin/`) instead of ignoring them
- **Evidence:** `git ls-files` counted 64 tracked `bin` and `obj` files in commit `f789e2ae` (reported 2026-12-29)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** Reviews are noisy, and some files show a local Windows folder path.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Add a root `.gitignore` for `bin`, `obj` and `*.tsbuildinfo`, and untrack those files in P01. Not now, because that would change the tested commit.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** `Apply-P01.ps1` untracks the files and the new `.gitignore` keeps them out. Proof on the real commit: line "Tracked build files: 0" in `evidence/P01_local/SUMMARY.txt`. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced". Not independently reproduced.
- **Source at P00:** Repository files. **Requirement:** PB-R00-04

### GAP-009: PostgreSQL version differs from the README

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** PostgreSQL 18.4 used locally instead of README's PostgreSQL 17 (minor version difference)
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** A result could differ on another version. The extra checks passed on 16.16. Correction: 17 to 18 is a major version change, not a minor one.
- **Provisional decision:** PostgreSQL 17 is the supported version, as documented. 16 and 18 are tested as well. .NET SDK 10.0 is fixed in `api/global.json`.
- **Proposed correction:** The project lead chooses one version. Run the tests again on it.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** 101 automated tests passed on PostgreSQL 16.16, 17.12 and 18.7. The 43 workbook runs match on 16.16 and 18.7. README and `api/global.json` name the versions. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Multi-version validation evidenced". Not independently reproduced.
- **Source at P00:** `README.md`. **Requirement:** PB-R00-02

### GAP-010: Quick entry offers to save a negative total, then refuses

- **Originating phase:** P00
- **Category:** UI/UX
- **Description:** Quick Entry allows saving negative customer total and negative profit with only a red text warning (Discount > Service charge)
- **Evidence:** Manual P00 test (reported); `evidence/P00_workbook/decision_and_defect_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf
- **Severity:** Low
- **Business and technical impact:** Correction: the negative total is not saved in the supplied source. The screen shows the red text and asks "Save anyway?", but the server then refuses with "A discount can't be more than the service charge." This misleads staff. From the code, a loss caused by an agent fee can still be saved after the same question.
- **Provisional decision:** Keep the server refusal. Only the screen text is wrong.
- **Proposed correction:** Show the refusal on the screen before saving. Ask finance whether a loss from an agent fee needs approval.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** Quick entry says that the row cannot be saved and why, and switches Save off, before anything is sent. A loss without VAT is still possible after a question. Browser check "quick entry and work". Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced. The work of P03 and P04 was reviewed on 2027-01-01.
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:194`, `web/src/pages/Sales.tsx:343`. **Requirement:** PB-R04-05

### GAP-011: Cannot add a line to a saved invoice or quotation

- **Originating phase:** P00
- **Category:** Functional parity
- **Description:** Adding a new line to a saved invoice or quotation fails with error 500. Editing or removing existing lines works.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Users cannot extend a saved document. The server log says "Cross-tenant write blocked".
- **Provisional decision:** No change in P01. Users make a new document.
- **Proposed correction:** Save the new line as a new record with its business ID. Add a test that adds, edits and removes lines.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** A new line can be added to a saved invoice and quotation. The old error came back in our test of the P02 app and is gone in P03 (`evidence/P03_checks/history_probe.txt`, browser check "a line can be added to a saved invoice"). Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. P03 review: not named. Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:86`. **Requirement:** PB-R04-04

### GAP-012: Approved rows can be edited by staff

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** STAFF and PRO logins can edit a finally approved row. It stays approved.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf Extended in the P04 review correction, Git tree 22e4fb29b80a16499dc6d9a685f84769eea791f0.
- **Severity:** Critical
- **Business and technical impact:** Approved amounts can change without a new approval.
- **Provisional decision:** The final approval locks an entry for everybody. The owner or CFO reopens it with a reason, and then both approvals are needed again, or rejects it with a reason. A change of money, date, customer, service, agent, staff or cash book after the first approval cancels that approval. Finishing the work stays possible. An invoice follows its entries. All this waits for PB-Q17.
- **Proposed correction:** P01 part is done. P04, with the list of the P01 review: lock after the final approval, reopening by an authorized person with a reason, a change cancels the approval, a new approval, two different people (GAP-021), full history, and the same rule for simultaneous saves (GAP-031). PB-Q17 decides the details.
- **Owner:** Development
- **Target phase:** P01 (who may change), P04 (workflow)
- **Status:** Resolved
- **Closure evidence:** The list of the P01 review is built: lock after the final approval, reopening by an authorized person with a reason, a change cancels the approval, a new approval, two different people as a setting (GAP-021), full history on screen, and the same rule for simultaneous saves. The rule is checked inside SaveChanges, so no route can skip it. Tests: `Approved_entries_are_protected_and_reopened_with_a_reason`, `An_approval_covers_the_money_and_not_the_work`, `A_decision_counts_for_exactly_the_rows_that_were_seen`, `Two_people_and_the_report_gate`, `An_approved_invoice_is_locked_and_keeps_its_earlier_versions`; browser check "approvals" with staff, manager and CFO. Independent verification: PENDING. The policy itself is not approved by the customer (PB-Q17). After the P04 review: many rows together already needed the version of each row, but one row alone did not (approve, reject, reopen, restore, delete), nor did cancelling an invoice and deciding an adjustment. A second click without a version gave the final approval. Now the server refuses every such decision without a version (`version_missing`) and with an old one (409), and nothing is saved. Every way of changing an entry was tried: direct edit, invoice, work item, bulk entry, delete, restore, reject, reopen, and switching approvals off and on. That last one had a defect: an approved entry changed while approvals were off kept the names of the people who had approved the old figures. The names are removed now and the log says so. Editing without a version is still possible for other programs; there the lock and the cancelled first approval protect. Tests in `ReviewP04Tests`; before: `evidence/P04_review_checks/review_findings_before.txt`. State: resolved by the developer, independent verification PENDING, policy of the customer PENDING (PB-Q17).
- **Independent reviewer status:** P01 review, section 10: "PARTIALLY ADDRESSED, P04 remains open". P02 review, section 14: principal outstanding, P04. P03 review: to be completed in P04 (section 11). P03 follow-up review: to be assessed in the P04 review; no Critical gap reported by the developer does not mean no independently verified Critical gap (section 9). P04 review: source correction evidenced for most controls; the mandatory version is a required bounded correction, High; the authority policy of the customer is pending; closing it needs the check of every way to change an entry (sections 7 and 9). The correction is not reviewed yet. Not independently reproduced.
- **Independent P00 review:** Critical, target P01 (who may change), P04 (workflow) (we proposed High)
- **Linked gaps:** GAP-031, GAP-021
- **Source at P00:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:144`. **Requirement:** PB-R04-06

### GAP-013: One quotation can become several invoices

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** Six simultaneous conversions of one quotation created six invoices.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** Critical
- **Business and technical impact:** Customer can be billed more than once.
- **Provisional decision:** No change in P01. It is in the money phase.
- **Proposed correction:** Make the conversion a single atomic step and add a database rule: one invoice per quotation.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P03, P04
- **Status:** Resolved
- **Closure evidence:** Converting is one step with a lock, and the database allows one invoice per quotation. Six conversions at the same moment gave six invoices in P02 and one in P03 (test `A_quotation_gives_one_invoice_even_at_the_same_moment`, `evidence/P03_checks/component_probe_before_after.txt`). Extra invoices that already exist are not deleted; the office must cancel them. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "OPEN, P03/P04". P02 review, section 14: principal outstanding, P03/P04. P03 review: source correction evidenced, regression verification pending; keep the concurrency test permanently (sections 6 and 11). Not independently reproduced.
- **Independent P00 review:** Critical, target P03, P04 (we proposed High)
- **Linked gaps:** GAP-027
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:99`. **Requirement:** PB-R03-04

### GAP-014: Approve all leaves no audit record

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** Approve all changes rows without writing to the audit log. It also ignores the dates and filters on screen.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf Extended in the P04 review correction, Git tree 22e4fb29b80a16499dc6d9a685f84769eea791f0.
- **Severity:** High
- **Business and technical impact:** No record of who approved. The filter part was read in source, not run.
- **Provisional decision:** Many rows are decided together only as an exact list of rows with their versions, up to 1,000. The screen says how many entries and how much money first. PB-Q19 stays open.
- **Proposed correction:** Send the exact row IDs or the filters shown on screen, and write one audit entry per row. Scope needs PB-Q19.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** `/records/approve-all` is removed. `POST /records/review` takes the rows that were on the screen, refuses all of them if one changed, and writes one audit line with person and reason for each entry. Tests: `A_decision_counts_for_exactly_the_rows_that_were_seen`, `Approving_together_writes_who_and_when`; the history probe now shows 2 audit lines for 1 entry (before 0). Independent verification: PENDING. After the P04 review: the check of the version is now inside `ReviewService` for one row and for many. Tests: missing version, old version, one old row, one row the person may not decide, a row of another business, a change during the approval. A refused batch leaves the entries, all balances and the audit log exactly as they were (`One_wrong_row_refuses_the_whole_batch_and_leaves_no_trace`, `A_change_during_the_approval_wins_or_loses_as_a_whole`).
- **Independent reviewer status:** P01 review, section 10: "OPEN, P04". P02 review, section 14: principal outstanding, P04. P03 review: complete approval audit expected in P04 (section 11). P04 review: same bounded correction, High (section 7). The correction is not reviewed yet. Not independently reproduced.
- **Independent P00 review:** High, target P04
- **Source at P00:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:194`. **Requirement:** PB-R04-06

### GAP-015: Bulk entry accepts another business's cash book

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** Bulk entry accepts another business's cash book ID and saves it. The other business's balance did not change. The same was true for companies, employees, documents, departments and commission groups (found in P01).
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Critical
- **Business and technical impact:** Tenant boundary check is missing on this field.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Check that every ID in a request belongs to the current business. Add a two-business test for each field.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Every id sent by a user is checked in one place (`ReferenceGuard.cs`), for all screens. The P00 probe now gets "The selected cash book was not found." Tests: `Ids_of_another_business_are_refused_in_every_entry_form`, `ReferenceGuardTests`. The refinement asked for in the P01 review is done in P02 (GAP-069, GAP-070). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Original correction evidenced; additional reference-guard refinement required". The refinement of P02 is not reviewed yet. Not independently reproduced.
- **Independent P00 review:** Critical, target P01 (we proposed High)
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:169`. **Requirement:** PB-R01-01

### GAP-016: Pay data is visible to every staff login

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** Any staff login receives the staff list with salary and IBAN. The HR overview, the staff report, expenses and the cash book showed pay as well (found in P01).
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** Private pay data is exposed.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Remove salary and IBAN from the general staff list. Return them only to approved roles.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Staff and PRO get names and contacts only. Salary payments and advances are hidden from them in expenses and named only as "Staff payment" in the cash book. Test: `Pay_is_visible_to_finance_and_to_the_person_only`. Which roles may see pay is provisional (PB-Q46). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced; retain authorization regression". Not independently reproduced.
- **Independent P00 review:** High, target P01
- **Linked gaps:** GAP-042
- **Source at P00:** `api/src/ProBookz.Api/Features/ListEndpoints.cs:16`. **Requirement:** PB-R09-04

### GAP-017: No row-level security in the database

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** No database table has row-level security, but the architecture document says it is a second guard.
- **Evidence:** `evidence/P00_component_probes/environment_and_build.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** One missed filter has no second protection.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Add PostgreSQL row-level security to business tables, or correct the document if the lead chooses one guard only.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Migration `TenantRowSecurity` protects 43 tables; with P02 it is 49. Tests: `PostgreSQL_hides_other_businesses_even_from_a_query_without_a_filter`, `Every_tenant_table_has_a_policy`. It works only with a normal database login (GAP-045, GAP-071). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Implementation evidenced; deployment restrictions remain". Not independently reproduced.
- **Independent P00 review:** High, target P01
- **Source at P00:** `api/src/ProBookz.Infrastructure/AppDbContext.cs:134`. **Requirement:** PB-R01-04

### GAP-018: Bulk entry skips the negative-amount and credit checks

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** Bulk entry saves negative fees and charges. It also saves work for a customer who is over a BLOCK credit limit, which the invoice route refuses.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Wrong amounts and unapproved credit can enter the books. The discount part of the same problem is GAP-002.
- **Provisional decision:** Keep the supplied behaviour until finance confirms the rules.
- **Proposed correction:** Use one shared check for every entry route, after finance confirms the rules (PB-D06, PB-D08).
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** One check for every route (EntryRules, CreditService). Tests: Wrong_amounts_are_refused_on_every_route, The_credit_limit_holds_on_every_route. The amounts and the limit are now also checked on corrections, restored entries and invoice changes. Independent verification: PENDING. After the P04 review: no defect found for waiting entries. A waiting entry uses the limit as soon as it is saved, also when the reports count only approved entries, so the approvals add nothing. Five people saving 300 each at the same moment against a limit of 1,000: three are saved. Test `Waiting_entries_together_never_pass_the_credit_limit` (passed before and after). Not checked at the approval, because no rule exists: the limit was lowered or the customer was put on hold after the entry was saved (PB-Q19, assumption A55).
- **Independent reviewer status:** P01 review, section 10: "OPEN, P03". P02 review, section 14: principal outstanding, P03. P03 review: reported corrected; keep the negative tests (section 11). P04 review: pass with policy limitations; several waiting entries must not pass the credit limit together at the final approval, High, to verify (section 4). Verified by us, not reviewed yet. Not independently reproduced.
- **Independent P00 review:** High, target P03
- **Linked gaps:** GAP-002
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`. **Requirement:** PB-R03-04; PB-R04-03

### GAP-019: Editing an issued invoice changes its VAT rate

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** Editing only the note of an issued invoice changed its VAT rate from 5% to 10% after Settings changed.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Links to PB-Q09.
- **Provisional decision:** Keep the supplied behaviour until PB-Q09 is answered. Do not edit issued invoices after a VAT change.
- **Proposed correction:** Keep the rate that was used at issue. Change it only by an approved correction, after PB-Q09 is answered.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** An issued invoice keeps its VAT rate when it is edited. Test: `An_issued_invoice_keeps_its_vat_rate_and_customer_details`. Which rate a new invoice must use is still PB-Q09. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "OPEN, P03". P02 review, section 6: "remains open", P03. P03 review: source correction evidenced (section 11). Not independently reproduced.
- **Independent P00 review:** High, target P03
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:79`. **Requirement:** PB-R03-03

### GAP-020: Backup leaves out uploaded files

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** The backup file does not include uploaded documents.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** High
- **Business and technical impact:** Documents would be lost if this were the only backup.
- **Provisional decision:** Uploaded files are safe only in a full database backup. The README says so.
- **Proposed correction:** Include the files, or state clearly that they need a separate backup. Prove it with a restore test. Scope needs PB-Q52.
- **Owner:** Development
- **Target phase:** P07, P12
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** P01 review, section 10: "OPEN, P07/P12". Not independently reproduced.
- **Independent P00 review:** High, target P07, P12
- **Source at P00:** `api/src/ProBookz.Api/Features/DataEndpoints.cs:46`. **Requirement:** PB-R12-03

### GAP-021: One person can give both approvals

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** The same login can give both approvals.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Needs answer PB-Q17.
- **Provisional decision:** One person may give both approvals, as supplied. A new setting asks for two different people; it is off by default.
- **Proposed correction:** The customer decides (PB-Q17). Then switch the setting on, or leave it off. No more development is needed.
- **Owner:** Customer owner and finance
- **Target phase:** P04
- **Status:** Open
- **Closure evidence:** The setting "two different people" is built and tested (test `Two_people_and_the_report_gate`). It is off until PB-Q17 is answered.
- **Independent reviewer status:** Not named in the P01 review. P03 review: approval separation remains open (section 11). P04 review: remains open: two people is a setting and off, the customer must confirm it (section 7). Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:172`. **Requirement:** PB-R04-06

### GAP-022: PRO login has wide rights

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** A PRO login can bulk-enter work, create a customer with a 5000 opening balance and open a customer's file.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** Needs answers PB-Q17 and PB-Q46.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Write a permission matrix with the customer, then check it on the server for each action. Needs PB-Q17 and PB-Q46.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** PRO is limited to work items, documents, own HR, own reminders and the hub. Test: `Role_table`. The rule is provisional until PB-Q17 and PB-Q46 are answered. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced against provisional role matrix". Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Api/Features/ListEndpoints.cs:32`. **Requirement:** PB-R01-02

### GAP-023: Settings changes are not logged

- **Originating phase:** P00
- **Category:** Security and tenant isolation
- **Description:** Settings changes are not in the audit log.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** VAT and approval switches can change unseen.
- **Provisional decision:** Corrected in P02. Tax, bank, approval and default amounts need the owner or CFO; a manager can ask for the change (PB-Q46, provisional).
- **Proposed correction:** Add settings to the audited types, with old value, new value and user.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Every change is a numbered version with old and new value, person, reason and first day, and is in the audit log. Test: Settings_changes_are_versioned_and_money_settings_need_an_approver. `evidence/P02_checks/history_probe.txt`: 1 audit row for a settings change (0 before). Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P02 review. Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Infrastructure/AppDbContext.cs:139`. **Requirement:** PB-R02-04

### GAP-024: Five dashboard alert links are broken

- **Originating phase:** P00
- **Category:** UI/UX
- **Description:** Five dashboard alert links open "Page not found": cards, cheques, expiry, reminders and enquiries.
- **Evidence:** `evidence/P00_component_probes/ui_probe_results.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** The work-item alert uses `/work-items`, which is also missing from the routes (read, not run).
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Point each alert to an existing page and add a test that opens every alert link.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** All alert links open an existing page, and each person sees only alerts they can open. Test: `Every_link_from_the_API_opens_an_existing_screen`; the P00 UI probe was repeated (`evidence/P01_checks/ui_probe.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced". Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Application/Ledger/Ledger.Assets.cs:139`. **Requirement:** PB-R01-03

### GAP-025: Expiry link opens the list, not the company

- **Originating phase:** P00
- **Category:** UI/UX
- **Description:** A company link in Expiry opens the Companies list, not that company.
- **Evidence:** `evidence/P00_component_probes/ui_probe_results.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** The employee link has the same pattern (read, not run).
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Open the named company or employee from the link.
- **Owner:** Development
- **Target phase:** P01 (was P07)
- **Status:** Resolved
- **Closure evidence:** Done early, with GAP-024. The link opens the named company or employee (`evidence/P01_checks/ui_probe.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced". Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Application/Ledger/Ledger.Assets.cs:99`. **Requirement:** PB-R07-04

### GAP-026: Staff cannot see their reminders

- **Originating phase:** P00
- **Category:** UI/UX
- **Description:** Staff have no screen to see, answer or finish reminders sent to them.
- **Evidence:** source read only, not run
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** The server part exists.
- **Provisional decision:** No change in P01. The server part now shows staff only their own reminders and records the real name on a reply.
- **Proposed correction:** Add a reminder screen for staff that uses the existing server part.
- **Owner:** Development
- **Target phase:** P09
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.
- **Source at P00:** `web/src/App.tsx:56`. **Requirement:** PB-R09-05

### GAP-027: Same bulk entry can be saved twice

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** The same bulk row sent twice is saved twice.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd Extended in the P04 follow-up commit, Git tree c2e02efb8e8de141a55d8dc4dd91e6620c929f92. Extended in the second P04 follow-up commit, Git tree f2f62ed30af5a6d66e4cb853fabfba7f6408b2dc.
- **Severity:** High
- **Business and technical impact:** A retry can duplicate money.
- **Provisional decision:** A request with a key is saved once for 30 days. This is a bounded protection, not a guarantee against every duplicate.
- **Proposed correction:** Send a unique key with each submission and refuse a repeat.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P03, P04
- **Status:** Resolved
- **Closure evidence:** The web app sends a key with every saving request, and the server saves one key once, in the same transaction as the data. Tests: The_same_key_saves_once, Ten_clicks_at_the_same_moment_save_once, A_key_belongs_to_one_request_one_person_and_one_business, A_refused_request_leaves_no_key_and_no_data. Browser: lost answer, Save pressed again, one payment. Limits: another program that sends no key is not protected; the same rows typed again later on purpose are saved, because they can be real. Independent verification: PENDING. Limits checked after the P03 review, with tests in `ReviewP03Tests`: without a key the same row twice gives two entries (`Without_a_key_a_repeat_is_a_second_entry`); after 30 days the key is forgotten and the row is saved again (`A_key_protects_for_30_days_and_not_longer`); a failure in the middle of a save leaves no entry and no key (`A_failure_late_in_the_request_leaves_nothing`). Two defects were found and corrected: a person whose role was lowered still got the stored answer of a manager for the same key (nothing was saved again); now the present role and plan are checked first and another role is told "access_changed" (`A_repeat_needs_the_same_access_as_the_first_request`). Lists that hold money, such as cheques, bills, cash books and card statements, ignored the key; now they are covered (`Lists_that_hold_money_are_saved_once_too`). All other POST routes are listed with the reason in `Every_saving_route_has_the_protection_or_is_on_this_list`; a new route fails this test until somebody decides. After the review of the follow-up: the reported risk was real. An answer stored by a version that did not keep the role could still be shown after the role was lowered. Nobody gets such an answer now ("access_unknown"), and the request is not run again. Test `An_answer_saved_before_roles_were_kept_is_never_shown_again` (bulk entry, invoice, payment; failed before, passes now). Another staff file, an ended subscription and a smaller plan stop a repeat too: `Every_other_change_of_access_stops_a_repeat_too`. Found on the way: after such a refusal the web app forgot its key, so pressing Save once more saved the payment twice. It keeps the key now, for 10 minutes; browser check `ui_check_p04c.cjs` (failed before, passes now).
- **Independent reviewer status:** P01 review, section 10: "OPEN, P03/P04". P02 review, section 14: principal outstanding, P03/P04. P03 review: bounded duplicate protection, limitations remain (section 11); endpoint coverage and supplied keys, Medium, P04 to P05 (section 12). P03 follow-up review: correction evidenced; answers stored before roles were kept are a potential authorization exposure, High, next bounded correction (section 3). The correction of this point is not reviewed yet. P04 review: replay of old stored answers is the remaining risk (sections 5 and 10). That review looked at app commit 8e89e33f; the correction is in the later commit 1d02f0a378ed5280fb717ab315574121a6e0151c and is not reviewed yet. Not independently reproduced.
- **Independent P00 review:** High, target P03, P04 (we proposed Medium)
- **Linked gaps:** GAP-013
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`. **Requirement:** PB-R03-04

### GAP-028: Documents do not match the source

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** README section 10 and the migration note are out of date, and ARCHITECTURE.md describes parts that are not in the source.
- **Evidence:** `KEEP_REPAIR_REPLACE.md`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** A new developer can be misled.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Correct the README and architecture document.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** README and `docs/ARCHITECTURE.md` corrected. Planned parts are marked as planned. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.
- **Source at P00:** `README.md:46`. **Requirement:** PB-R00-04

### GAP-029: Business rules sit in the API layer

- **Originating phase:** P00
- **Category:** Clean Architecture
- **Description:** All 13 files in the API `Features` folder use the database class directly. Invoice and money rules sit in the API project, not in the Application project. Most API features also use the database context directly (all 14 files in the Features folder use it).
- **Evidence:** source read only, not run
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** High
- **Business and technical impact:** Rules are harder to test and can differ between entry routes, as GAP-018 shows.
- **Provisional decision:** No large rewrite. Move each rule when its phase repairs it. No new repository layer only for a pattern.
- **Proposed correction:** Follow `ARCHITECTURE_ASSESSMENT.md`: shared money checks and calculations first (P03), then approval and conversion (P04).
- **Owner:** Development
- **Target phase:** P01 onward, step by step
- **Status:** Open
- **Closure evidence:** Assessment done in P01 (ARCHITECTURE_ASSESSMENT.md). Part done: ids, roles, approval and row security are checked in shared places. The financial code is not moved yet. P02: rule selection is plain logic in ProBookz.Application/ServiceRules.cs; settings, rules and openings each have one service. The routes of the older features still hold rules. The review asks to keep tracking: rules in the API layer, direct use of the database class, the place of money calculations, transaction limits, shared checks and use cases that can be tested alone. P03: the effects of an entry, the amount rules and the state changes are plain logic outside the API (Ledger.Effects.cs, EntryRules.cs, Record). The invoice service is still in the API. P04: approval rules (`ApprovalRules`) and credit states are plain logic without a database; bulk entry, review and credit each have one service used by every route. Invoices are still in the API project. After the P03 review, by reading the source: balances of customers, cash books and agents, the credit check, statements, profit and loss, VAT and the finance check all use the same basic functions of `Ledger` (`CustTotal`, `BookEffect`, `AgentRowEffect`, `Profit`), and `Effect` is made from these. The finance check compares opening, movements and closing with the balances of the reports. Totals of single columns on screens and in the profit and loss statement are added up from the entries directly. Moving the last sums stays open.
- **Independent reviewer status:** P01 review, section 10: "OPEN, progressive correction". P02 review, section 11: "must remain open". P03 review: progressive (section 11); use of the one money effect on every path, Medium, P04 to P08 (section 12). P03 follow-up review: progressive improvement, remains open, no rewrite (sections 2 and 10). P04 review: remains open, no rewrite (section 13). Not independently reproduced.
- **Independent P00 review:** High, target P01 onward, step by step (we proposed Medium)
- **Linked gaps:** GAP-030
- **Source at P00:** `api/src/ProBookz.Api/Features/InvoiceService.cs:22`. **Requirement:** PB-R01-03

### GAP-030: Reports load the whole business

- **Originating phase:** P00
- **Category:** Database and performance
- **Description:** Each report loads the full ledger data of the business into memory.
- **Evidence:** source read only, not run
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** High
- **Business and technical impact:** Reports may slow down as data grows. No load test was run.
- **Provisional decision:** Accept for the small volumes of today. Measure again in each money phase.
- **Proposed correction:** Measure with the approved volume (PB-Q54). Then filter and total in the database where needed. The review also asks for: several users at once, query times, index use, memory, report time, bulk entry speed and the effect of one business on another.
- **Owner:** Development
- **Target phase:** P03 onward, P11
- **Status:** Open
- **Closure evidence:** First measurement in P01 (evidence/P01_checks/speed.txt): with 60,000 entries, about one year at 200 a day, the dashboard needs 0.6 seconds and receivables 0.8 seconds. With 120,000 entries they need 1.4 and 2.5 seconds. Not corrected yet. Measured again in P02 (evidence/P02_checks/speed.txt): with 60,000 entries receivables 1.1 s and dashboard 0.7 s, with 120,000 entries 2.3 s and 1.4 s. One user, one run, on the first P02 build; the later correction did not touch these reports. Measured again in P03 (evidence/P03_checks/speed.txt): with 60,000 entries receivables 0.9 s and dashboard 0.6 s, on the final source: about the same as P02. The new finance check needs 0.9 s. The largest opening list (2,000 rows) needs 0.3 s for the preview and about 1 s to save, also as the third list (speed_openings.py). To measure in P11, as the P02 review asks: large customer and agent lists, growth of the opening history, several users, number of queries, memory, bulk entry. Not corrected. P04: the data pool reads pages of 100 with totals of all rows found: 246 ms with 60,000 entries, measured on the final source. The balances still load the whole business.
- **Independent reviewer status:** P01 review, section 10: "OPEN, performance evidence improved". P02 review, section 13: retain and extend, P11. P03 review: performance and loading of the ledger remain open (section 11). P03 follow-up review: remains open (section 10). P04 review: remains open (section 13). Not independently reproduced.
- **Independent P00 review:** High, target P03 onward, P11 (we proposed Medium)
- **Linked gaps:** GAP-029
- **Source at P00:** `api/src/ProBookz.Infrastructure/LedgerLoader.cs:10`. **Requirement:** PB-R11-03

### GAP-031: No warning when two people edit one record

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** No table has a version check for simultaneous edits. If two people edit the same record, the last save should win without a warning.
- **Evidence:** source read only, not run
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** One person's change can be lost unseen. The error handler exists, but no version field is configured. Not run.
- **Provisional decision:** Keep last save wins.
- **Proposed correction:** Add a version field to records that carry money and return the existing "someone else changed this" message.
- **Owner:** Development
- **Target phase:** P03, P04
- **Status:** Resolved
- **Closure evidence:** Entries, invoices, payments, expenses, adjustments, bank lines, cheques and bills have a version. The second person gets "Someone else changed this record". Tests: `An_old_page_cannot_overwrite_a_newer_change`, `Two_changes_at_the_same_moment_do_not_mix`. In the browser the entry list, work items and invoices send the version. Settings need the present version (GAP-097) and corrections of openings the seen amounts (GAP-096). Lists such as customers and agents have no version yet; they hold no transactions. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "OPEN, P03/P04". P02 review, section 14: principal outstanding, P03/P04. P03 review: reported corrected; keep the concurrency tests (section 11). Not independently reproduced.
- **Independent P00 review:** High, target P03, P04 (we proposed Medium)
- **Linked gaps:** GAP-012
- **Source at P00:** `api/src/ProBookz.Api/Common/Common.cs:20`. **Requirement:** PB-R03-04

### GAP-032: Two rounding rules are used

- **Originating phase:** P00
- **Category:** Financial correctness
- **Description:** Percentage commission rounds an exact half to the nearest even fils. Other money amounts round the half up.
- **Evidence:** source read only, not run
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Low
- **Business and technical impact:** 5% of 100.10 gives 5.00 here and would give 5.01 with the other rule. Worked out from the code, not run.
- **Provisional decision:** Keep the supplied rounding until finance chooses.
- **Proposed correction:** Use one rounding rule after finance chooses it.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.
- **Source at P00:** `api/src/ProBookz.Application/Ledger/Ledger.cs:218`. **Requirement:** PB-R08-06

### GAP-033: Removed people kept access until their token ended

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** A person removed from a business could still read and write with the token they already had, for up to 15 minutes.
- **Evidence:** `evidence/P01_checks/before_fix.txt` (baseline: read 200, write 200 after removal)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** A dismissed employee could copy or change data.
- **Provisional decision:** Check user, membership, role and plan in the database on every request.
- **Proposed correction:** Done in P01.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Refused on the next click. Tests: `Removed_member_loses_access_with_the_same_token`, `Role_and_plan_changes_work_at_once`, `Changing_the_password_ends_every_other_session`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-034: Switching business left the old business's figures on the dashboard

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** After choosing another business, the dashboard still showed the sales and balances of the previous one.
- **Evidence:** `evidence/P01_screenshots/baseline-after-switch.png`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** Wrong figures under the wrong business name.
- **Provisional decision:** Start every screen again after a switch.
- **Proposed correction:** Done in P01.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** `evidence/P01_screenshots/p01-after-switch.png` and `ui_results.json`, area "switch". Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-035: Two browser tabs could mix two businesses

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** After a token refresh, a tab could move to the business chosen in another tab and repeat a save there.
- **Evidence:** Source read (`web/src/api.ts`, `Auth.cs` refresh). Not reproduced on the baseline.
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** An entry could be saved in the wrong business.
- **Provisional decision:** A tab keeps its business. A save is never repeated in another business.
- **Proposed correction:** Done in P01.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** `ui_results.json`: the save went to the business shown in the tab. Test: `Refresh_keeps_the_business_of_the_tab_and_never_picks_another_one`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-036: Platform admin skipped the rules inside a business and left no trace

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** The ProBookz super admin passed every role and plan check inside a business, and plan changes and reset links were not logged.
- **Evidence:** Source read (`Common.cs`, `AdminEndpoints.cs`); `evidence/P01_checks/before_fix.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** Support staff could act in a business unseen.
- **Provisional decision:** No shortcut inside a business. Every plan change and reset link is in that business's audit log.
- **Proposed correction:** Done in P01. Support access rules need PB-Q46.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Test: `Super_admin_manages_plans_but_cannot_open_a_business`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-037: Role changes, invitations and reset links were not in the audit log

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** Inviting, changing a role, removing a person and making a reset link left 0 audit rows. Audit rows could also be changed in the database.
- **Evidence:** `evidence/P01_checks/before_fix.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** Nobody could see who gave access.
- **Provisional decision:** Log each action. The database refuses to change or delete audit rows.
- **Proposed correction:** Done in P01.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Tests: `Team_changes_are_in_the_audit_log`, `Audit_log_can_only_be_added_to`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-038: Private reminders were visible to everyone

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** "My reminders" of one person were shown to all, and a reply to a staff reminder could carry any name.
- **Evidence:** `evidence/P01_checks/before_fix.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** Private notes were exposed and replies could be forged.
- **Provisional decision:** A reminder belongs to its writer. The server sets the name on a reply.
- **Proposed correction:** Done in P01.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Test: `Reminders_are_private_and_replies_carry_the_real_name`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-039: A badly formed request gave error 500

- **Originating phase:** P01
- **Category:** Functional parity
- **Description:** Missing or wrong fields gave "Something went wrong" and error 500.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** Users and support could not see what was wrong.
- **Provisional decision:** Answer error 400 with a clear message.
- **Proposed correction:** Done in P01. Row-by-row messages in bulk entry stay in GAP-003.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Test: `Bad_input_is_a_clear_400`. Independent verification: PENDING.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-040: Most screens still have English text inside

- **Originating phase:** P01
- **Category:** UI/UX
- **Description:** The shell, sign-in, dashboard and shared parts use the text file, and since P02 also the pages Opening balances and Service rules and the settings history. About 1,250 texts are still inside other screens (P01: about 1,220; the new list pages of P02 added some) and server messages are English. Amounts are shown without "AED".
- **Evidence:** `evidence/P01_checks/strings_inventory.txt`, `evidence/P02_checks/strings_inventory.txt`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** A second language is not possible yet.
- **Provisional decision:** Release English only.
- **Proposed correction:** Move the texts of each screen when its phase repairs it. `npm run strings` counts the rest.
- **Owner:** Development
- **Target phase:** P02 to P10
- **Status:** Open
- **Closure evidence:** None yet. P04: the new screens have their texts in the language file: 607 texts there, 1,202 still inside older screens (P03: 363 and 1,255). P04.1: 696 there, 1,203 inside screens. New labels are in the language file.
- **Independent reviewer status:** P01 review, section 8: retain. P03 review: not named. Not independently reproduced.

### GAP-041: Arabic and right-to-left are not released

- **Originating phase:** P01
- **Category:** Functional parity
- **Description:** The base works with two test languages. No Arabic text, printed document or right-to-left release exists.
- **Evidence:** `evidence/P01_screenshots/layout-rtl-1366.png` (test language only)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Arabic users must work in English.
- **Provisional decision:** BLOCKED on PB-Q49. No translation is invented.
- **Proposed correction:** Add the approved languages and check screens and printed documents.
- **Owner:** Customer owner and Product owner
- **Target phase:** P10
- **Status:** Deferred
- **Closure evidence:** None yet. P04.1: the new screens were checked from right to left with the test language, on desktop and phone (`evidence/P04.1/screens/*-rtl-*`). There is still no Arabic text.
- **Independent reviewer status:** P01 review, section 8: retain. Not independently reproduced.

### GAP-042: Staff could see profit figures of entries

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** The server sent the profit of each entry to staff and PRO logins (records list, invoice, work items, CSV file, staff report). Quick entry showed it on the screen.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`; P00 review, section 9
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** High
- **Business and technical impact:** Staff can learn the margins.
- **Provisional decision:** Profit goes only to roles that may open the profit and loss report: owner, manager, CFO and accountant (PB-Q46).
- **Proposed correction:** Done in P01. Staff still see service charge, commission and fee, because they enter them; they could work out the profit from these. Hiding them needs a customer decision (PB-Q46).
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** Test: `Profit_is_sent_only_to_finance`; screenshot `approved-staff.png`. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction evidenced; indirect visibility decision remains". Not independently reproduced.
- **Independent P00 review:** Separate security finding. Severity High is our proposal
- **Linked gaps:** GAP-016

### GAP-043: Signing out does not end the access token at once

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** After sign-out the short token stays valid for up to 15 minutes. Re-use of an old refresh cookie is refused, but it does not end the other sessions.
- **Evidence:** Source read (`Auth.cs`)
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** A copied token works a little longer.
- **Provisional decision:** Accept 15 minutes. Changing the password or removing the person ends access at once.
- **Proposed correction:** End the session on the server at sign-out and react to a re-used cookie.
- **Owner:** Development
- **Target phase:** P11
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-044: The database has no foreign keys between business tables

- **Originating phase:** P01
- **Category:** Database and performance
- **Description:** Links between records are checked by the application only, apart from invoice lines and payment parts.
- **Evidence:** Migration `Initial`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** A direct change in the database can leave broken links.
- **Provisional decision:** `ReferenceGuard` checks every save.
- **Proposed correction:** Add foreign keys that include the business id, table by table.
- **Owner:** Development
- **Target phase:** P03 to P06
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. P02 review, section 10: "remains open". Not independently reproduced.

### GAP-045: Row security changes backup and hand work in the database

- **Originating phase:** P01
- **Category:** Deployment readiness
- **Description:** A normal login sees no rows without a chosen business, `pg_dump` needs an administrator, and a data-changing migration must take care of it. The guard is off if the API signs in as a superuser.
- **Evidence:** README sections 2 and 13; `api/scripts/create-app-login.sql`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e (the P01 change itself)
- **Severity:** Medium
- **Business and technical impact:** A backup made with the wrong login fails.
- **Provisional decision:** Migrations and backups run as administrator, the API as `probookz_app`. The API warns and `/health/ready` reports it.
- **Proposed correction:** Write and test the production runbook.
- **Owner:** Development
- **Target phase:** P12
- **Status:** Open
- **Closure evidence:** None yet. The login itself is tracked in GAP-071.
- **Independent reviewer status:** Not named in the P01 review. P02 review, section 10: remains tracked. Not independently reproduced.

### GAP-046: Old entries may still hold ids of another business

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** Rows saved before P01 through GAP-015 are not searched or changed by the upgrade.
- **Evidence:** GAP-015
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** A wrong link could stay in old data.
- **Provisional decision:** No old data is changed. Only synthetic data exists today, as far as we know.
- **Proposed correction:** Add a check report before real data is migrated.
- **Owner:** Development
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. P02 review, section 7: "OPEN, migration reconciliation". Not independently reproduced.

### GAP-047: No approved reference screens for the shell and the P02 screens

- **Originating phase:** P01
- **Category:** UI/UX
- **Description:** No authorised captures of the old system were supplied for the comparison (ST-02), neither for the shell nor for the P02 screens (parties, rules, opening balances, settings). The same is true for the P04 screens (bulk entry, data pool, quotations).
- **Evidence:** Requirement UI-06; `P02_RULES_AND_OPENINGS.md`, section 5
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Low
- **Business and technical impact:** The new screens were not compared with the old ones.
- **Provisional decision:** Use our own task-first design. Nothing was copied.
- **Proposed correction:** Compare when the customer supplies screens that may be used (PB-Q57, PB-Q63).
- **Owner:** Customer owner
- **Target phase:** P04
- **Status:** Deferred
- **Closure evidence:** None yet. P04.1: the HTML of the project lead is the reference for shell and main screens; decisions are in `P04.1_SCREEN_MAP.md`. The customer has not seen it, and the old screens are still missing (ST-02).
- **Independent reviewer status:** P01 review, section 7: ST-02 stays NOT_RUN. P02 review, section 12: retain; ST-02 is NOT_RUN. P03 review: not named. P04 review: ST-02 stays NOT_RUN (section 14). Not independently reproduced.

### GAP-048: Basic plan in the code differs from the README

- **Originating phase:** P01
- **Category:** Functional parity
- **Description:** The README lists enquiries and approvals under Full. The code gives them to Basic too.
- **Evidence:** `api/src/ProBookz.Domain/Common.cs`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Customers may get more, or less, than they pay for.
- **Provisional decision:** Keep the code as supplied and say so in the README.
- **Proposed correction:** Set the split after PB-Q48.
- **Owner:** Product owner
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-049: Accessibility is only partly checked

- **Originating phase:** P01
- **Category:** UI/UX
- **Description:** Shell, search and dashboard were checked with the keyboard. In other screens a table row opens only with a click. No screen-reader test was made.
- **Evidence:** `evidence/P01_screenshots/ui_results.json`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Some users cannot work with the keyboard alone.
- **Provisional decision:** Accept for P01.
- **Proposed correction:** Make rows reachable by keyboard and test with a screen reader.
- **Owner:** Development
- **Target phase:** P11
- **Status:** Open
- **Closure evidence:** None yet. P04.1: all 59 pages checked for contrast, names of controls and width in the browser; rows and menu work with the keyboard. Screen readers and real phones are not tried, so the gap stays open.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-050: No automatic build and test on each push

- **Originating phase:** P01
- **Category:** Testing and regression
- **Description:** There is no CI. The browser checks are a script in the engineering repository and are run by hand.
- **Evidence:** Repository files
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** A later change can break something unseen.
- **Provisional decision:** Run `Check-P01.ps1` for every submission.
- **Proposed correction:** Add a pipeline with PostgreSQL and the browser checks.
- **Owner:** Development
- **Target phase:** P11
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-051: Source ownership and publication permission are not confirmed

- **Originating phase:** P00
- **Category:** Pending approvals
- **Description:** Nobody has confirmed in writing who owns the source and whether it may be public (PB-D01, PB-Q63). The independent review reports that both repositories were made public on or before 2026-12-30. We have no written permission on file. The P01 review confirms: access to the repositories or a technical acceptance is not a permission.
- **Evidence:** P00 submission
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** High
- **Business and technical impact:** Publishing without consent can break rights.
- **Provisional decision:** The permission stays recorded as not confirmed. Sahir and the lead decide whether the repositories stay public until it is given.
- **Proposed correction:** Written answer from the code owner. Until then: no further publication, and a private review with named readers. The P02 review calls this an immediate dependency, not only a P12 task.
- **Owner:** Project lead and code owner
- **Target phase:** Now (project coordination), P12
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** P01 review, section 14: must remain open. P02 review, section 15: "remains open", immediate dependency. P03 review: immediate publication dependency; public visibility is not a permission (sections 11 and 14). P03 follow-up review: immediate coordination dependency: authorized publication or private review access (section 11). P04 review: written permission or private access is still needed (section 16). Not independently reproduced.

### GAP-052: P00 scope baseline (ST-01) and signatures are missing

- **Originating phase:** P00
- **Category:** Pending approvals
- **Description:** SC-01 to SC-05, the customer mapping, the component decisions and the finance figures are not signed.
- **Evidence:** P00 submission
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Scope can still change.
- **Provisional decision:** Build only the approved P01 to P12 work. Leave SC-01 to SC-05 unbuilt.
- **Proposed correction:** Get the signatures and record them in the customer register.
- **Owner:** Project lead, customer owner, finance
- **Target phase:** P12
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.
- **Independent P00 review:** ST-01 stays OPEN

### GAP-053: Two workbook parts could not be compared

- **Originating phase:** P00
- **Category:** Testing and regression
- **Description:** Case R05 has no figures. The government-fee part of P6 has no matching figure in the app.
- **Evidence:** `WORKBOOK_RESULTS.md`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** These two results are unknown.
- **Provisional decision:** Report them as not run.
- **Proposed correction:** Compare when finance supplies the figures (PB-D08).
- **Owner:** Finance
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-054: P00 and P01 checks had run on the baseline ZIP, not on the Git commit

- **Originating phase:** P00
- **Category:** Testing and regression
- **Description:** The extra P00 checks and the P01 browser checks ran on the supplied ZIP plus the P01 files, because the private repository could not be reached. `web/package-lock.json` was not compared with the commit in P00.
- **Evidence:** P00 review, sections 1 to 4
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Medium
- **Business and technical impact:** A difference between ZIP and commit would be missed.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Repeat the checks on the exact commit.
- **Owner:** Sahir
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** All 75 supplied files, with `web/package-lock.json`, are the same in the commit. The P00 build, 29 tests, 43 workbook runs and all probes were repeated on a clean clone of f789e2ae9ffb704caa7beb565a20a0506cde120e: same results (`evidence/P01_checks/p00_exact_commit.txt`). The P01 checks ran on that commit plus the P01 files, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7. `evidence/P01_local/SUMMARY.txt` shows the tree of the submitted commit. Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Source identity reconciled". Not independently reproduced.

### GAP-055: Support can make a password link for any user

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** The platform admin can make a reset link for any user and so take over an account.
- **Evidence:** `AdminEndpoints.cs`
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e
- **Severity:** Medium
- **Business and technical impact:** Misuse of support rights.
- **Provisional decision:** Keep as supplied, because there is no email service. It is now in the audit log of each business of that person.
- **Proposed correction:** Set the support consent rule (PB-Q46) and add email reset.
- **Owner:** Customer owner and Development
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Not named in the P01 review. Not independently reproduced.

### GAP-056: Code analyzer crashed on every build

- **Originating phase:** P00
- **Category:** Engineering quality
- **Description:** The .NET route analyzer stopped with an internal error (warning AD0001), so its checks did not run. Cause: two routes in `Crud.cs` take a body of a generic type.
- **Evidence:** `evidence/P01_checks/build.txt`; P00 build with 9 warnings
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** Real warnings could be missed.
- **Provisional decision:** Corrected in P01.
- **Proposed correction:** Give the two route handlers through a variable, so the analyzer skips them. No change in behaviour.
- **Owner:** Development
- **Target phase:** P01
- **Status:** Resolved
- **Closure evidence:** The build shows 0 warnings and 0 errors (`evidence/P01_checks/build.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P01 review, section 10: "Correction reported and build evidence supplied". Not independently reproduced.
- **Source at P00:** P00 independent review. **Requirement:** Section 10

### GAP-057: P00 Repomix was not complete and its checksum was not verified by the reviewer

- **Originating phase:** P00
- **Category:** Testing and regression
- **Description:** The P00 Repomix left out `web/package-lock.json`. The reviewer did not recompute the checksum.
- **Evidence:** P00 review, sections 1 and 10
- **Commit:** Found on f789e2ae9ffb704caa7beb565a20a0506cde120e. Corrected in the P01 commit, Git tree f6cd0e097785e5403311144e208ba7586e5d9ef7
- **Severity:** Low
- **Business and technical impact:** The review copy could differ from the source.
- **Provisional decision:** A new Repomix is made in P01.
- **Proposed correction:** Include every tracked file and compare each one with the commit.
- **Owner:** Development
- **Target phase:** Next review (was P01)
- **Status:** Open. Opened again in P04.1: the file is complete since P01, but nobody else has checked a checksum
- **Closure evidence:** evidence/repomix-P01.xml has all 96 files; each was compared with the source. To check the file: Get-FileHash evidence\repomix-P01.xml and compare with P01_SUBMISSION.md. The same check is possible for evidence/repomix-P02.xml. The reviewer has not recalculated a checksum yet (Low, next review). Independent verification: PENDING. For P03: Get-FileHash evidence\repomix-P03.xml, compare with P03_SUBMISSION.md. For P04: evidence\repomix-P04.xml with P04_SUBMISSION.md, and evidence\repomix-P04-followup.xml with P03_REVIEW_RESPONSE.md. For the second follow-up: evidence\repomix-P04-followup2.xml with P03_FOLLOWUP_REVIEW_RESPONSE.md. For the P04 review: evidence\repomix-P04-review.xml with P04_REVIEW_RESPONSE.md. For P04.1: evidence\repomix-P04.1.xml with P04.1_SUBMISSION.md.
- **Independent reviewer status:** P01 review, section 10: "Improved coverage; independent checksum verification remains pending". P02 review, section 14: independent checksum verification, Low, next review. P03 review: full checksum verification, Low, next review (section 12). P03 follow-up review: header and structure inspected; full checksum and coverage verification pending, retain (section 8). P04 review: retain (section 12). Final P04 review: reconcile the status, independent verification pending. Not independently reproduced.
- **Source at P00:** P00 independent review. **Requirement:** Section 10

### GAP-058: Changing a card limit changed the debt of the card

- **Originating phase:** P02
- **Category:** Financial correctness
- **Description:** A credit card stores its opening as the available amount (limit minus debt). A new limit in the form therefore changed the debt that was carried over.
- **Evidence:** `api/tests/ProBookz.Tests/MasterDataTests.cs`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** A normal change of the limit made the debt too high or too low.
- **Provisional decision:** Corrected in P02: a new limit changes the available amount, never the debt.
- **Proposed correction:** Calculate the available amount again when the limit changes.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Test: Changing_a_card_limit_does_not_change_the_debt. Independent verification: PENDING.
- **Independent reviewer status:** P02 review, section 8: the evidence indicates that it is addressed. Not independently reproduced.

### GAP-059: Changing how an agent settles changed old balances

- **Originating phase:** P02
- **Category:** Financial correctness
- **Description:** The report read "deducted" or "paid later" from the agent, not from the entry. A change of the agent recalculated all old entries.
- **Evidence:** `api/tests/ProBookz.Tests/MasterDataTests.cs`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** What we owe an agent for finished work changed later, without a trace.
- **Provisional decision:** Corrected in P02: an entry keeps the way of settlement of its day. The upgrade changes no figure.
- **Proposed correction:** Keep the settlement on the entry when the agent changes.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Test: New_agent_settlement_keeps_old_balances. 880 answers before and after the upgrade are identical (`evidence/P02_checks/upgrade_compare.txt`). Independent verification: PENDING.
- **Independent reviewer status:** P02 review, section 8: the evidence indicates that it is addressed. Not independently reproduced.

### GAP-060: Opening balances could be changed in the normal forms

- **Originating phase:** P02
- **Category:** Financial correctness
- **Description:** The forms for customers, agents, cash books, partners and staff changed an opening balance at any time, without date, reason or preview.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`; `evidence/P02_checks/history_probe.txt`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** Balances could change without anybody noticing.
- **Provisional decision:** Corrected in P02: only the owner and CFO, on the page Opening balances, with one date, a preview and a log. A correction needs a reason (PB-Q37, PB-Q39, provisional).
- **Proposed correction:** Refuse opening fields in the normal forms and give openings their own controlled page.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Tests: Credit_openings_and_groups_are_protected, Opening_balances_are_previewed_and_saved_once, One_bad_row_or_a_changed_account_stops_the_whole_list, Corrections_need_a_reason_and_keep_old_and_new. Independent verification: PENDING.
- **Independent reviewer status:** P02 review, section 5: "ACCEPTED FOR SYNTHETIC VALIDATION". Not independently reproduced.

### GAP-061: Staff could change the credit limit and hold of a customer

- **Originating phase:** P02
- **Category:** Security and tenant isolation
- **Description:** Every office role could change the credit limit, the block mode and the hold in the customer form.
- **Evidence:** `api/tests/ProBookz.Tests/MasterDataTests.cs`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** Staff could remove the limit that should stop them.
- **Provisional decision:** Corrected in P02: only owner, manager, CFO and accountant (PB-Q46, provisional).
- **Proposed correction:** Check these fields on the server.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Test: Credit_openings_and_groups_are_protected. Independent verification: PENDING.
- **Independent reviewer status:** P02 review, section 3: listed as an improvement. Not independently reproduced.

### GAP-062: Used parties could only stay in the lists for ever

- **Originating phase:** P02
- **Category:** Functional parity
- **Description:** A customer, agent or cash book with entries could not be deleted, and there was no way to take it out of new work.
- **Evidence:** `api/tests/ProBookz.Tests/MasterDataTests.cs`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** Long lists, and new work on closed accounts.
- **Provisional decision:** Corrected in P02: archive with a reason, restore, and "Show archived". Old entries keep the name.
- **Proposed correction:** Add archive to the party lists and refuse archived parties for new work on the server.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Test: Archived_parties_stay_in_history_but_not_in_new_work; browser checks "parties". Independent verification: PENDING.
- **Independent reviewer status:** P02 review, section 3: archive and restore listed as an improvement. Not independently reproduced.

### GAP-063: Service rules are ready but switched off

- **Originating phase:** P02
- **Category:** Pending approvals
- **Description:** Automatic commission, agent fee and discount are built and tested, but the real rules of the customer are not known (PB-Q21, PB-Q22).
- **Evidence:** `P02_RULES_AND_OPENINGS.md`, sections 1 and 2
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** While they are off, commission and fee are typed by hand, as in the supplied app, and are not checked.
- **Provisional decision:** Rules are off for every business. Only the owner or CFO can approve rules and switch them on, and since P03 only with a recorded confirmation (GAP-095). The app can't know if the confirmation is real; the person who enters it answers for it. The answer did not arrive in P04 either.
- **Proposed correction:** Confirm the rule order, the amount steps and the fine case with finance. Then enter and approve the rules and switch them on.
- **Owner:** Customer owner and finance
- **Target phase:** After the answer to PB-Q21 and PB-Q22
- **Status:** Open
- **Closure evidence:** The amount steps and the fine case are our reading of the examples, not a policy of the customer. The rules themselves wait for PB-Q21 and PB-Q22.
- **Independent reviewer status:** P02 review, section 4: retain; activation needs a confirmed authority. P03 review: customer approval pending; a recorded confirmation does not replace the authorization of the customer (section 11). P03 follow-up review: remains open, customer or finance decision pending (section 6). Not independently reproduced.

### GAP-064: Discount and charge in the invoice form are not checked by the rules

- **Originating phase:** P02
- **Category:** Functional parity
- **Description:** The rules check bulk entry, quick entry, work items and the entry form. In the invoice form the discount belongs to the invoice, so it is not compared with a rule. The service charge is only suggested, in all forms. The P02 review adds: the saving check compared commission, fee and discount, but not the service charge.
- **Evidence:** `api/src/ProBookz.Api/Features/RuleService.cs`
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Staff can still give a discount on an invoice that no rule allows.
- **Provisional decision:** Keep it as it is. Commission and fee of invoice lines are checked when the agent is set.
- **Proposed correction:** One price check for all routes, with a reasoned override and negative tests.
- **Owner:** Development
- **Target phase:** P03, P04
- **Status:** Resolved
- **Closure evidence:** The service charge and the discount of the rule are now checked on every route: quick entry, bulk entry, work items, entry form and invoice form. Another amount needs the owner, a manager or the CFO and a reason; the rule and the reason stay on the entry. Tests: The_price_of_the_rule_holds_on_every_route, A_changed_price_is_checked_and_an_old_one_stays; both failed on the build before the correction (evidence/P03_checks/review_findings_before.txt). Exceptions, provisional: a package keeps its package prices, and a quotation keeps the price it promised (assumptions A45, A46). Independent verification: PENDING. P04: bulk entry (check and save) and the new edit form of the data pool use the same check. Tests: `With_rules_on_bulk_entry_checks_the_service_charge_too`, `With_rules_on_an_invoice_discount_needs_the_rule_or_a_reason`; browser check "rules".
- **Independent reviewer status:** P02 review, sections 4 and 14: extended with the service charge, High. P03 review: not named. Not independently reproduced.

### GAP-065: Real opening balances are not reconciled or approved

- **Originating phase:** P02
- **Category:** Pending approvals
- **Description:** The page is tested with made-up balances only. The opening date, the source totals and the signed list of the customer are missing (PB-Q37). Entries before the opening date count on top of the opening balances; this can count history twice.
- **Evidence:** P02 boundary: "No production opening balances without reconciliation approval"
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** Wrong openings would make every balance wrong.
- **Provisional decision:** No real opening balance is entered in P02.
- **Proposed correction:** Get the date, the lists and the signed totals, then compare them with the preview before saving.
- **Owner:** Customer owner and finance
- **Target phase:** P10, P12
- **Status:** Open
- **Closure evidence:** No real opening balance was entered. The P02 review does not authorize a real migration.
- **Independent reviewer status:** P02 review, section 5: retain; no real migration is authorized. P03 review: customer approval pending (section 11). P03 follow-up review: remains open, customer or finance decision pending (section 6). Not independently reproduced.

### GAP-066: Excel files cannot be imported directly

- **Originating phase:** P02
- **Category:** Functional parity
- **Description:** Opening balances and bulk entry can be pasted from Excel or imported as CSV. A file in .xlsx format is not read.
- **Evidence:** `web/src/pages/Opening.tsx`
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Low
- **Business and technical impact:** One more step: copy the cells or save the sheet as CSV.
- **Provisional decision:** Paste and CSV are enough for P02. No new package was added.
- **Proposed correction:** Decide with the customer if direct Excel import is needed (PB-Q61).
- **Owner:** Customer owner
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** Not changed in P04. Bulk entry accepts pasted cells and CSV files with a template. An .xlsx file is refused with the way to go on.
- **Independent reviewer status:** Not named in the P02 review. P03 review: not named. Not independently reproduced.

### GAP-067: No statement for a PRO or referrer

- **Originating phase:** P02
- **Category:** Functional parity
- **Description:** An entry can name its PRO, but there is no report or balance per PRO or referrer. Customers and agents have separate statements.
- **Evidence:** `P02_RULES_AND_OPENINGS.md`, section 4
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** Work per PRO cannot be totalled, and fees for a PRO or referrer cannot be settled.
- **Provisional decision:** No fee rule for a PRO is invented (PB-Q62). The commission groups can name a referrer.
- **Proposed correction:** Build the statement when the customer has confirmed who pays whom.
- **Owner:** Customer owner and finance
- **Target phase:** P05, P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** P02 review, section 3: "must remain open". Not independently reproduced.

### GAP-068: An issued invoice shows the present name and TRN of the customer

- **Originating phase:** P02
- **Category:** Financial correctness
- **Description:** Since P02 an issued invoice keeps the name, address, TRN and wording of the business. The name, phone and TRN of the customer are still the present ones.
- **Evidence:** `web/src/pages/Sales.tsx`, InvoiceView
- **Commit:** Found on Git tree 96a8374fabd93037bff81a7b618ab6823e554742. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd Extended in the P04 follow-up commit, Git tree c2e02efb8e8de141a55d8dc4dd91e6620c929f92.
- **Severity:** Medium
- **Business and technical impact:** An old invoice printed again can differ from the first print.
- **Provisional decision:** Keep it as it is in P02.
- **Proposed correction:** Save the customer details on the document when it is issued.
- **Owner:** Development
- **Target phase:** P03, P07
- **Status:** Resolved
- **Closure evidence:** Name, TRN and address of the customer are saved on the document. Test: An_issued_invoice_keeps_its_vat_rate_and_customer_details. Documents from before P03 show the present details, because the old ones were never saved. The phone is the present one. Independent verification: PENDING. After the P03 review: editing without another customer never refreshes the details. Another customer brings the details of that customer, as it must. Going back to the first customer took the details of today, which was wrong; now the details saved with the earlier version are used. Test `Going_back_to_the_first_customer_brings_back_the_details_of_the_issue`. Every step stays readable as an earlier version.
- **Independent reviewer status:** Not named in the P02 review. P03 review: a change of the customer can refresh historical details, Medium, P04 (section 12). P03 follow-up review: correction evidenced; keep the test permanently (section 4). P04 review: keep the regression; invoice print with 60 lines waits for the customer (section 5). Not independently reproduced.

### GAP-069: Reference check compared an id with all old ids of the row

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** `ReferenceGuard` put every old id of a changed row in one set. An id that already stood in one column was then accepted in any other column, also when the kind of record was wrong. An id of another business that an old row still held (GAP-046) could also move to another column. A saved row could not get a new id of another business this way.
- **Evidence:** P01 review, section 3; `evidence/P02_checks/reference_check_before.txt`: the four new tests fail on the check before this correction
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** An entry could point to a wrong kind of record, and a wrong old id could spread inside its row.
- **Provisional decision:** Corrected in P02.
- **Proposed correction:** Compare each reference with the old value of its own column and kind of target.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** A reference counts as unchanged only in the same column with the same kind of target. A row that is marked as changed without its old values gets a full check. Five links that only the server sets are now checked too. Tests: An_id_cannot_move_to_another_column, The_kind_of_account_must_fit_the_id, An_old_row_with_a_wrong_reference_can_be_edited_but_not_made_worse, Every_reference_column_is_checked. The tests with two businesses still pass. Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P01 review. P02 review, section 7: "SOURCE CORRECTION CORROBORATED". Not independently reproduced.

### GAP-070: Reference check accepted a new row without looking at its business

- **Originating phase:** P01
- **Category:** Security and tenant isolation
- **Description:** A reference to a row that is created in the same save was accepted by kind and id only. The general block on foreign rows in `AppDbContext` stopped such a save, so nothing wrong could be stored, but the check itself did not look at the business.
- **Evidence:** P01 review, section 3; `evidence/P02_checks/reference_check_before.txt`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** High
- **Business and technical impact:** One of two guards was missing.
- **Provisional decision:** Corrected in P02.
- **Proposed correction:** Accept a new row only when its kind and its business are right.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Only new rows of the same kind and the same business count. A row that is only in memory does not count. A row cannot be moved from one business to another. Test: New_rows_count_only_for_their_own_business. Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P01 review. P02 review, section 7: "SOURCE CORRECTION CORROBORATED". Not independently reproduced.

### GAP-071: Production must run with a restricted database login

- **Originating phase:** P01
- **Category:** Deployment readiness
- **Description:** Row security does not protect against a PostgreSQL superuser or a login with BYPASSRLS, and the owner of the tables can switch row security and the audit triggers off. The production logins do not exist yet. This gap holds both review items: database identity, and runtime privileges with audit protection.
- **Evidence:** P01 review, sections 6 and 13; `evidence/P02_checks/runtime_login_check.txt`
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea
- **Severity:** High
- **Business and technical impact:** A wrong production login would switch off the second guard.
- **Provisional decision:** The controls stay: `create-app-login.sql` makes a login that owns no table, migrations run with another login, and in production `/health/ready` fails for a superuser or a BYPASSRLS login. `/health/ready` does not yet notice a login that owns the tables.
- **Proposed correction:** P12: separate logins for migration and API, check of owner and rights at the start, a test of the connection pool on the real server, and a review of the platform read right.
- **Owner:** Development
- **Target phase:** P12
- **Status:** Open
- **Closure evidence:** Part done. On a made-up database the API login was refused 12 of 12 times: it cannot switch off triggers or row security, drop a policy, change or drop a table, or change the audit log. Tests: Ready_only_when_row_security_works, Many_requests_of_two_businesses_at_once_never_mix, Audit_log_can_only_be_added_to.
- **Independent reviewer status:** Reported by the P01 review. P02 review, section 7: "OPEN, P12". P03 review: production database identity remains open (section 11). Not independently reproduced.

### GAP-072: Fresh install and upgrade were not repeated on the final P01 source

- **Originating phase:** P01
- **Category:** Testing and regression
- **Description:** The P01 migration and upgrade files came from the P01 source before its last corrections.
- **Evidence:** P01 review, section 6
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** A late change could have broken the installation without notice.
- **Provisional decision:** Repeated in P02 on the final source.
- **Proposed correction:** Run fresh install, upgrade and comparison on the final source of each phase that changes the database.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** On the final P02 source: fresh install on PostgreSQL 16.16 and 18.4, upgrade of a P01 database, back and again. The old tables did not change, 880 of 880 answers are identical, and the fresh and the upgraded database have the same structure (`evidence/P02_checks/migration.txt`, `upgrade_compare.txt`). The P01 side ran the source of the submitted P01 commit. Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P01 review. P02 review, section 7: "SUBMITTED EVIDENCE SUPPORTS CORRECTION". Not independently reproduced.

### GAP-073: No traceable test for expired access

- **Originating phase:** P01
- **Category:** Testing and regression
- **Description:** The code refused expired access, but no test showed it.
- **Evidence:** P01 review, section 13
- **Commit:** Found on afa3ca3299eacb3651ea311056aec1f3bbe853ea. Corrected in the P02 commit, Git tree 96a8374fabd93037bff81a7b618ab6823e554742
- **Severity:** Medium
- **Business and technical impact:** A later change could let old access work again without notice.
- **Provisional decision:** Corrected in P02.
- **Proposed correction:** Test every kind of access that can expire.
- **Owner:** Development
- **Target phase:** P02
- **Status:** Resolved
- **Closure evidence:** Test: Expired_access_is_refused. It covers the access token, the refresh cookie, an invitation, a password link and a subscription that ended (reading works, saving does not). No application code had to change. Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P01 review. P02 review, section 7: "TEST EVIDENCE REPORTED". Not independently reproduced.

### GAP-074: Changing the type of a used cash book changed old balances

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** A cash book with transactions could be marked as a customer's card or an agent's card, or get another type. Balances are calculated from the entries, so all old balances of this book, its customers and its agents changed at once.
- **Evidence:** Source read in P03; test `A_used_cash_book_keeps_its_type`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Old reports and customer balances change without any entry.
- **Provisional decision:** The type of a used cash book cannot change. Archive it and make a new one.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `A_used_cash_book_keeps_its_type`. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-075: An agent's card without an agent: the debt was in no balance

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** An entry could be paid with an agent's card without choosing the agent. The customer owed the fee, but the money we owe was in no report.
- **Evidence:** Source read in P03; finance case F33
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** We would forget a debt.
- **Provisional decision:** Refused when saving. Old entries are listed by the finance check.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `Wrong_amounts_are_refused_on_every_route`; finance case F33. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-076: Commission or agent fee without an agent

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** An entry can have a commission or an agent fee without an agent. It counts in the profit, but no agent owes it.
- **Evidence:** Test `Missing_accounts_are_named_and_not_guessed`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** Medium
- **Business and technical impact:** Profit is higher than the money that can be collected.
- **Provisional decision:** Keep the supplied behaviour. The finance check lists these entries, and since P04 bulk entry warns about them before saving.
- **Proposed correction:** Refuse it, or name the account, after PB-Q07 is answered.
- **Owner:** Development, with finance for the rule
- **Target phase:** P04
- **Status:** Open
- **Closure evidence:** Part done in P04: a warning. Whether it must be refused waits for PB-Q07.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-077: Rounding when VAT is inside the typed amounts

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** Each amount is rounded alone. 100.00 minus 10.00 with VAT inside gives 90.01, and three times 10.00 gives 29.99.
- **Evidence:** Finance case F35; `evidence/P03_checks/finance_cases/P03_FINANCE_CASES.xlsx`, sheet Decisions
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** Low
- **Business and technical impact:** The total can differ by one fils from what the customer agreed.
- **Provisional decision:** Keep the supplied rounding.
- **Proposed correction:** Use the rule that finance chooses (PB-Q08), for new documents only.
- **Owner:** Development, with finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-078: Work finished later changes the profit of an old month

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** The profit of an invoice line counts in the month of the invoice, as soon as the work is finished. When October work is finished in November, the October report changes.
- **Evidence:** Tests `Dates_stay_apart_and_a_cutoff_can_be_repeated`, `Work_and_approval_have_their_own_dates`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** Medium
- **Business and technical impact:** A report that was printed or signed does not match later.
- **Provisional decision:** Keep the supplied behaviour in all reports. `GET /reports/finance-check` shows the profit by entry date, by completion date and as it was on the last day.
- **Proposed correction:** One rule after PB-Q13 is answered. Both calculations are ready and tested.
- **Owner:** Development, with the owner and finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-079: A rejected line stays in the printed invoice total

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** When one line of an invoice is rejected, the balance leaves it out, but the invoice document still shows the line and the full total.
- **Evidence:** Source read in P03, not run in the browser
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf
- **Severity:** Medium
- **Business and technical impact:** The customer sees another amount than the account.
- **Provisional decision:** A rejected line stays on the document, struck through, marked "Rejected, not charged", and its amount is taken off in the totals.
- **Proposed correction:** Decide with PB-Q14 and PB-Q17: change the document, or stop the rejection of single invoice lines.
- **Owner:** Development, with the customer for the rule
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** Test `An_approved_invoice_is_locked_and_keeps_its_earlier_versions`; browser check "invoice", screenshot `invoice-2-rejected-line.png`. Independent verification: PENDING. The customer still has to confirm the wording (PB-Q14).
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-080: Editing an entry does not calculate the VAT again

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** In the edit form of a bulk entry the VAT is a typed field. Changing the service charge leaves the old VAT.
- **Evidence:** Finance case F20 uses no VAT for this reason; source read in P03
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf
- **Severity:** Medium
- **Business and technical impact:** A wrong VAT amount can stay after a correction.
- **Provisional decision:** The VAT follows the new price with the rate the entry had. A typed VAT amount is still accepted.
- **Proposed correction:** Calculate the VAT in the form and check it on the server, with the entry workflow.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** The server works the VAT out when the form does not send a typed one. Test `Vat_follows_a_corrected_amount`; browser check "data pool", screenshot `pool-edit-vat.png`. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-081: No credit note or reversal document

- **Originating phase:** P03
- **Category:** Functional parity
- **Description:** A wrong invoice is edited or cancelled. There is no credit note with its own number and date.
- **Evidence:** Source read in P03
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** Medium
- **Business and technical impact:** The customer and the tax office may need a document for the correction.
- **Provisional decision:** Editing keeps the VAT rate and counts the changes (`Revision`). Cancelled invoices can still be opened.
- **Proposed correction:** Add it when PB-Q09 and PB-Q20 are answered.
- **Owner:** Development, with finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** Part done in P04: every earlier version of an invoice is kept and can be opened and printed, with person and reason, and cannot be changed. A credit note with its own number waits for PB-Q09 and PB-Q20. Checked after the P03 review: when an invoice with a payment is moved to another customer, the payment stays with the person who paid, as an advance, and the other customer owes the invoice (test `A_payment_stays_with_the_customer_who_paid`). The app does not ask before this. Whether it must be refused, as for cancelling, belongs to the reversal policy (PB-Q20).
- **Independent reviewer status:** Found by us in P03. P03 review: no approved policy for immutable financial reversals, High, P04 to P08 (section 12); cancelling and deleting are not an immutable reversal (section 6). P03 follow-up review: remains open; an invoice moved to another customer after a payment belongs here (sections 4 and 6). P04 review: remains open: immutable reversal policy, credit notes, customer changed after a payment (section 5). Not independently reproduced.

### GAP-082: Entries in a filed VAT period or an old month can still change

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** Nothing stops a new, changed or rejected entry in a period whose VAT return was filed.
- **Evidence:** Source read in P03
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Extended in the P04 follow-up commit, Git tree c2e02efb8e8de141a55d8dc4dd91e6620c929f92.
- **Severity:** High
- **Business and technical impact:** Filed figures and the app can differ without notice.
- **Provisional decision:** No lock is invented. An old date is worked out from the entries as they are today: a provisional analytical view, not a historical ledger. The app says so. A later rejection or deletion changes the figures of the old date too.
- **Proposed correction:** Lock closed periods, with a permission and a reason to open them (PB-Q13, PB-Q17).
- **Owner:** Development, with finance for the rule
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** Part done after the P03 review: the finance check names itself a provisional analytical view, and Profit and loss, Partners and VAT show a note for a period that has ended. Test `An_old_date_is_worked_out_from_today_and_says_so` (several lines, part of the work finished, both approvals, a later rejection, an old cutoff, nothing counted twice, date and amount of the entry unchanged); browser check `ui_check_p04b.cjs`. A deleted entry disappears from the old date without a line in the list of later changes; it is in the audit log only. A lock, a stored closing and a rule for later rejections wait for finance (PB-Q13, PB-Q20).
- **Independent reviewer status:** Found by us in P03. P03 review: reconstruction from present values and effect of later rejections on earlier periods, both High, P04 to P08 (section 12). P03 follow-up review: remains open; the labels are appropriate for now, but tested provisional behaviour is not historical correctness (section 5). P04 review: remains open: integrity of earlier periods (section 5). Not independently reproduced.

### GAP-083: The bills that a payment covers could not be changed

- **Originating phase:** P03
- **Category:** Functional parity
- **Description:** Changing a saved payment with applied bills through the API gave error 500. The web app has no form for it, so users did not see it.
- **Evidence:** Found by test `An_old_page_cannot_overwrite_a_newer_change`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** Medium
- **Business and technical impact:** A later screen for this would not work.
- **Provisional decision:** Corrected in P03.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `An_old_page_cannot_overwrite_a_newer_change`. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-084: Old approvals have no date

- **Originating phase:** P03
- **Category:** Testing and regression
- **Description:** Date and person of an approval or rejection are saved since P03. For older entries they are only in the audit log, and not at all after Approve all. A completion date typed for an earlier day is visible only in the audit log.
- **Evidence:** Migration `MoneySafety`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** Low
- **Business and technical impact:** The view of an old day treats old approvals as given from the start.
- **Provisional decision:** Nothing is filled in by guess.
- **Proposed correction:** Accept it, or take the dates from the audit log during the migration of real data.
- **Owner:** Development
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P03. P03 review: not named. Not independently reproduced.

### GAP-085: The finance cases are not signed

- **Originating phase:** P03
- **Category:** Pending approvals
- **Description:** The expected results come from the customer's workbook and from our own second calculation. Nobody from finance has signed them (ST-04, PB-R03-05).
- **Evidence:** `evidence/P03_checks/finance_cases/P03_FINANCE_CASES.xlsx`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055.
- **Severity:** High
- **Business and technical impact:** A matching result shows that the app follows the known rules, not that the rules are right.
- **Provisional decision:** Work continues. No case is called approved.
- **Proposed correction:** Finance checks the workbook, writes Yes or No for each case and signs. Differences are corrected and tested again.
- **Owner:** Finance and the customer
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** Prepared after the P03 review: `P03_FINANCE_CASES_EXPLAINED.md` explains every case in words, with amounts, expected and actual result, difference, rule, who decides and the state of the approval. Nobody has signed it.
- **Independent reviewer status:** Found by us in P03. P03 review: signature of finance pending (section 11). The matrix must be readable without the source (section 7). P03 follow-up review: remains open, all scenarios unsigned (section 6). P04 review: remains open, finance has not signed (section 14). Not independently reproduced.

### GAP-094: Rule answers showed more than a role needs

- **Originating phase:** P03
- **Category:** Security
- **Description:** `/service-rules/resolve` and the saved rule on an entry gave every signed-in role the whole rule: price, discount, commission, fee and rule ids. A PRO could read the prices of customers.
- **Evidence:** P02 review, section 4; source read; `evidence/P03_checks/review_findings_before.txt`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Commercial data is visible to people who do not need it.
- **Provisional decision:** Finance roles see everything. Staff get the amounts for the job, because they type them. A PRO gets commission and agent fee only. Rule ids are for finance roles. While the rules are off, only finance roles get an answer.
- **Proposed correction:** As the provisional decision. The customer confirms it with the role table (PB-Q46).
- **Owner:** Development, with the customer for the roles
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `A_role_gets_only_the_rule_values_it_works_with`. The plan and the business are checked as before (row security). Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P02 review. P03 review: developer correction, further verification pending (sections 10 and 11). Not independently reproduced.

### GAP-095: Automatic rules could be switched on without a recorded confirmation

- **Originating phase:** P03
- **Category:** Pending approvals
- **Description:** The rules were off by default, but the owner or CFO could switch them on in Settings with one tick. Nothing recorded who confirmed the rules or which rules were meant.
- **Evidence:** P02 review, section 4; `evidence/P03_checks/review_findings_before.txt`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** High
- **Business and technical impact:** Assumed rules could look like rules that the customer approved.
- **Provisional decision:** Switching on needs: who confirmed, on which day, and where it is written. The log keeps this with the exact list of rules and its fingerprint. A rule approved later needs the same. A restored backup starts with the rules off.
- **Proposed correction:** As the provisional decision. The confirmation of the real rules stays in GAP-063.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `Rules_are_switched_on_only_with_a_recorded_confirmation`; browser check "switching on asks who confirmed the rules". Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P02 review. P03 review: developer correction, further verification pending (sections 10 and 11). Not independently reproduced.

### GAP-096: Opening balances and other changes at the same moment

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** Saving openings waited only for other openings. A new card limit saved at the same moment removed the opening debt (300 became 0), one customer name could be saved twice, and the second of two corrections replaced the first without notice.
- **Evidence:** P02 review, section 5 (named as a risk). We reproduced it: `evidence/P03_checks/review_findings_before.txt`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** Medium
- **Business and technical impact:** A wrong opening balance without a message.
- **Provisional decision:** Openings, settings and changes of customers, agents, cash books, partners, staff and companies wait for each other, per business. A correction must name the amounts that the person saw.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Tests: `A_new_card_limit_and_an_opening_balance_at_the_same_moment_keep_the_debt`, `The_same_new_name_and_an_archive_at_the_same_moment_give_one_clear_result`, `A_correction_belongs_to_the_amount_on_the_screen`. Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P02 review. P03 review: developer correction, further verification pending (sections 10 and 11). Not independently reproduced.

### GAP-097: Settings could be saved without the present version

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** A save with version 0, or with no version, was accepted and could overwrite a newer change.
- **Evidence:** P02 review, section 6; `evidence/P03_checks/review_findings_before.txt`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** Medium
- **Business and technical impact:** Tax or bank details of another person are lost without notice.
- **Provisional decision:** The version is always needed. No older program needs the exception.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Test: `An_old_missing_or_zero_version_never_overwrites_the_settings` (old, missing, zero, and two saves at the same moment). Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P02 review. P03 review: developer correction, further verification pending (sections 10 and 11). Not independently reproduced.

### GAP-098: A planned settings change could start over another value

- **Originating phase:** P03
- **Category:** Financial correctness
- **Description:** A change that was approved as "5 to 6" was also applied when the value had become 8 meanwhile.
- **Evidence:** P02 review, section 6; `evidence/P03_checks/review_findings_before.txt`
- **Commit:** Found on 2240e1a65a0db4705a2d8f2c7addc8fc09997055. Corrected in the P03 commit, Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd
- **Severity:** Medium
- **Business and technical impact:** A financial setting differs from what was approved.
- **Provisional decision:** Such a change does not start. It is shown as "Not started" with both values, and the owner or CFO approves it again or cancels it. Plans that follow each other work. The history keeps: asked, approved, applied, and changed later.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P03
- **Status:** Resolved
- **Closure evidence:** Tests: `A_planned_change_never_starts_over_another_value`, `Planned_changes_follow_each_other_and_a_cancelled_one_stops_the_next`; browser checks in area "review". Independent verification: PENDING.
- **Independent reviewer status:** Reported by the P02 review. P03 review: developer correction, further verification pending (sections 10 and 11). Not independently reproduced.

### GAP-086: Converting an old quotation could change its total without a word

- **Originating phase:** P04
- **Category:** Financial correctness
- **Description:** A quotation keeps the VAT rate of its day, but the invoice uses the rate of today. When the rate changed, the invoice had another total than the quotation, and nobody was told.
- **Evidence:** Source read in P04; test `A_quotation_never_posts_and_can_be_closed_with_its_history`
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03). Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf.
- **Severity:** Medium
- **Business and technical impact:** The customer would get another amount than the one they accepted.
- **Provisional decision:** Today's rate is used, but only after a person confirms the new total. Which rate is right is a finance decision (PB-Q09).
- **Proposed correction:** Ask before saving.
- **Owner:** Development, with finance for the rule
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** The server refuses with both totals until the new one is confirmed. Browser check "quotation". Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-087: The employee of a job was missing on two of the entry ways

- **Originating phase:** P04
- **Category:** Functional parity
- **Description:** Quick entry, bulk entry, invoices and quotations had no field for the employee. It could be set only later in the data pool.
- **Evidence:** Source read in P04 (PB-R008)
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03). Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf.
- **Severity:** Medium
- **Business and technical impact:** Work for an employee was not linked, so the expiry list of a company was not complete.
- **Provisional decision:** The employee can be chosen on every route and must belong to a company of the customer.
- **Proposed correction:** Add the field to every route and keep it when a quotation is converted.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** Test `The_employee_is_kept_on_every_route`; browser check "quotation". Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-088: No approved target for the speed of entry

- **Originating phase:** P04
- **Category:** Pending approvals
- **Description:** ST-03 asks for an approved target and a comparison of people at work. There is no target and no trial with a person (PB-Q61). We measured only a scripted browser.
- **Evidence:** `evidence/P04_checks/timing.csv`
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Medium
- **Business and technical impact:** Nobody can say yet that the new entry is fast enough for about 200 rows a day.
- **Provisional decision:** The numbers are shown without a verdict. Acceptance of the productivity is BLOCKED.
- **Proposed correction:** The customer names the target and one person does each job three times in the old and the new way.
- **Owner:** Customer owner and operations
- **Target phase:** P11
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. P04 review: retain: functional pass, productivity BLOCKED; the times are machine measurements with different input methods (section 6). Not independently reproduced.

### GAP-089: Work items show the first 500 only

- **Originating phase:** P04
- **Category:** Database and performance
- **Description:** The page Work items loads up to 500 rows. The page says so since P04, and the filters find the others.
- **Evidence:** Source read in P04
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Low
- **Business and technical impact:** With many open jobs a person must use the filters.
- **Provisional decision:** A clear note on the page.
- **Proposed correction:** Pages like in the data pool, together with GAP-030.
- **Owner:** Development
- **Target phase:** P11
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-090: A quotation has no end date that the app checks

- **Originating phase:** P04
- **Category:** Functional parity
- **Description:** "Valid for 15 days" is only a text on the document. An old quotation can still be converted.
- **Evidence:** Source read in P04
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Low
- **Business and technical impact:** An old price can be used by mistake.
- **Provisional decision:** Keep the supplied behaviour. The person who converts sees the date.
- **Proposed correction:** Add an end date and what happens after it, when PB-Q15 is answered.
- **Owner:** Customer owner
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. P04 review: retain, no policy may be invented (section 8). Not independently reproduced.

### GAP-091: Packages have no steps with dates or responsible people

- **Originating phase:** P04
- **Category:** Functional parity
- **Description:** A package is a list of priced lines. After saving, each line has its own cash book, agent, due date and completion, but the package itself cannot hold default days, order or person.
- **Evidence:** Source read in P04 (PB-Q15, PB-Q60)
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Medium
- **Business and technical impact:** The dates of each step are typed by hand.
- **Provisional decision:** Each line can be finished and paid alone. Nothing more is guessed.
- **Proposed correction:** Define the steps with the customer, then add them to the package.
- **Owner:** Customer owner
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. P04 review: retain, no policy may be invented (section 8). Not independently reproduced.

### GAP-092: The customer type "advance" is only a label

- **Originating phase:** P04
- **Category:** Financial correctness
- **Description:** A customer can have the type "advance", but the app does not ask for the advance before the work. Limit and hold work for every type.
- **Evidence:** Source read in P04 (PB-Q12)
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Medium
- **Business and technical impact:** Work can start without the money that the business wants first.
- **Provisional decision:** Keep the label. A credit limit of 0 with blocking has the effect of "pay first".
- **Proposed correction:** Decide with finance in P05, with the advance and allocation rules.
- **Owner:** Customer owner and finance
- **Target phase:** P05
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-093: Services with the same profit have no fixed order in Profit and loss

- **Originating phase:** P04
- **Category:** Engineering quality
- **Description:** The list "by service" is sorted by profit only. Services with the same profit can change places between two calls. The amounts are right.
- **Evidence:** `evidence/P04_checks/upgrade_compare.txt`: 1 of 1,520 answers in one of three runs, none in the two others
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03).
- **Severity:** Low
- **Business and technical impact:** Two printouts of the same report can look different.
- **Provisional decision:** No change in P04, because reports belong to P08.
- **Proposed correction:** Sort by profit and then by name.
- **Owner:** Development
- **Target phase:** P08
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-099: The reason for another price was lost on a quotation

- **Originating phase:** P04
- **Category:** Financial correctness
- **Description:** With the service rules on, another price than the rule needs a reason. On an invoice the reason stays on its entry, but a quotation has no entry, so the reason was asked for and not kept.
- **Evidence:** Source read in P04, `InvoiceService.CheckPricesAsync`; test `With_rules_on_an_invoice_discount_needs_the_rule_or_a_reason`
- **Commit:** Found on Git tree 0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd (P03). Corrected in the P04 commit, Git tree 8c4d2950b9c99269ccd302573a81e8f5ffb194cf.
- **Severity:** Low
- **Business and technical impact:** Nobody could see later who allowed the price of a quotation, and why. The rules are off, so no real case exists.
- **Provisional decision:** The audit log keeps the line, the rule, the person and the reason, for quotations and invoices.
- **Proposed correction:** As the provisional decision.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** The test counts the audit lines for an invoice and for a quotation. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P04. Not reviewed yet.

### GAP-100: Two tests had December 2026 typed in

- **Originating phase:** P04
- **Category:** Engineering quality
- **Description:** The tests `Approved_entries_are_protected_and_reopened_with_a_reason` and `Pay_is_visible_to_finance_and_to_the_person_only` used the fixed day 2026-12-20. The first one reads a list that shows the present month, so it failed from 1 January 2027 on. The app itself was right.
- **Evidence:** Test run of the first follow-up on 2027-01-01: 257 of 258, `evidence/P04_followup2_checks/january_failure.txt`
- **Commit:** Found on Git tree c2e02efb8e8de141a55d8dc4dd91e6620c929f92. Corrected in the second P04 follow-up commit, Git tree f2f62ed30af5a6d66e4cb853fabfba7f6408b2dc.
- **Severity:** Low
- **Business and technical impact:** Somebody who repeats the tests of the earlier commits in 2027 sees one failed test.
- **Provisional decision:** The results of the earlier commits stay as they were measured in December 2026.
- **Proposed correction:** Use the real day, as the other tests do.
- **Owner:** Development
- **Target phase:** P04
- **Status:** Resolved
- **Closure evidence:** All tests pass on 2027-01-01. The suite was also run on a copy whose app clock was moved 30, 58 and 90 days ahead. The corrected tests passed. Four other tests failed there because of the method: three compare with the real saving time, which was not moved, and one needs the web folder, which was not in the copy. Independent verification: PENDING.
- **Independent reviewer status:** Found by us after the P03 follow-up review. Not reviewed yet.

### GAP-101: Going back to the database before P04 loses data

- **Originating phase:** P04
- **Category:** Database and performance
- **Description:** The downgrade of the migration `SalesControls` removes the saved batches and the earlier versions of invoices, and turns closed quotations into cancelled ones. It is not a lossless way back. GAP-020 and GAP-045 are about backups and do not cover this.
- **Evidence:** P04 review, section 11; README of the app, section 16; migration `SalesControls`
- **Commit:** Since the P04 commit. Git tree 22e4fb29b80a16499dc6d9a685f84769eea791f0 has the same migration.
- **Severity:** High
- **Business and technical impact:** After real use, a downgrade would destroy evidence of who entered and changed what.
- **Provisional decision:** Going back means restoring the backup that was made before the upgrade. The downgrade is only for test databases.
- **Proposed correction:** Write and practise a recovery plan: backup, restore into a second database, compare, and what happens with work entered after the upgrade.
- **Owner:** Development, customer IT
- **Target phase:** P12
- **Status:** Open
- **Closure evidence:** None yet. No recovery was practised on real data.
- **Independent reviewer status:** P04 review: recovery limitation, High, target P12 (section 11). Not independently reproduced.

### GAP-102: Approving payroll, leave and a service rule does not say which version was seen

- **Originating phase:** P04
- **Category:** Security and tenant isolation
- **Description:** These three approvals send no version. Somebody could change a payroll draft, a leave request or a draft rule between looking and approving. Entries, invoices, adjustments and settings are protected.
- **Evidence:** Found by us while answering the P04 review: `HrEndpoints`, `RuleService`
- **Commit:** Git tree 22e4fb29b80a16499dc6d9a685f84769eea791f0
- **Severity:** Medium
- **Business and technical impact:** An approval could cover figures that the approver did not see.
- **Provisional decision:** Not changed now: these screens are outside the bounded correction that was asked for. The owner or manager looks again after approving.
- **Proposed correction:** Give these three the same mandatory version as the entries, with the same tests.
- **Owner:** Development
- **Target phase:** Service rules: when that workflow is next authorized, not later than P09. Payroll and leave: P09
- **Status:** Open
- **Closure evidence:** None yet. P04.1 may not change the backend.
- **Independent reviewer status:** Found by us after the P04 review. Final P04 review: correct the service rule part when that workflow is next authorized. Not independently reproduced.

### GAP-103: "Skip to the content" is printed over invoice lines

- **Originating phase:** P04
- **Category:** UI/UX
- **Description:** The hidden link for keyboard users was printed at the top of every page of a printed invoice. On page 2 and 3 it lay over a line.
- **Evidence:** `evidence/P04.1/more_screens/invoice-60-lines-before.pdf`, pages 2 and 3
- **Commit:** Found on 20d47a04f9c8fe902dd25f550add5086d6388e77. Corrected in Git tree 3069f777e8538d72046d1fc377b320f7fec6818a
- **Severity:** Low
- **Business and technical impact:** A customer could get a printed invoice with a line that is hard to read.
- **Provisional decision:** Corrected in P04.1, because it is only presentation.
- **Proposed correction:** The link is not printed.
- **Owner:** Development
- **Target phase:** P04.1
- **Status:** Resolved
- **Closure evidence:** `invoice-60-lines-after.pdf` in the same folder; check "print" in `ui_check_p041.cjs`. Independent verification: PENDING.
- **Independent reviewer status:** Found by us in P04.1. Not reviewed yet.

### GAP-104: Small points of the look that are left

- **Originating phase:** P04.1
- **Category:** UI/UX
- **Description:** Ten questions in secondary screens still use the window of the browser. The card "Cash & bank total" is green when the total is below zero; the amount itself is right. Lists can't be sorted by clicking a column.
- **Evidence:** `window.confirm` and `prompt` in `web/src/pages`; `evidence/P04.1/screens/cash-books-desktop-after.png`
- **Commit:** Git tree 3069f777e8538d72046d1fc377b320f7fec6818a
- **Severity:** Low
- **Business and technical impact:** Looks less even. No wrong figure and no lost function.
- **Provisional decision:** Left as in P04: the questions belong to actions whose workflow is not part of this phase.
- **Proposed correction:** Use the own dialog when the workflow of each screen is authorized. Sorting needs the server.
- **Owner:** Development
- **Target phase:** P10
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04.1. Not reviewed yet.

### GAP-105: The web app loads as one file

- **Originating phase:** P04.1
- **Category:** Engineering quality
- **Description:** The script file is 515 kB (150 kB compressed), 499 kB before. The build tool gives a notice above 500 kB.
- **Evidence:** `evidence/P04.1/logs/web_build_final.txt`
- **Commit:** Git tree 3069f777e8538d72046d1fc377b320f7fec6818a
- **Severity:** Low
- **Business and technical impact:** The first start on a slow phone connection takes longer. Not measured.
- **Provisional decision:** Nothing is changed now.
- **Proposed correction:** Load the pages in parts, and measure on a real phone.
- **Owner:** Development
- **Target phase:** P12
- **Status:** Open
- **Closure evidence:** None yet.
- **Independent reviewer status:** Found by us in P04.1. Not reviewed yet.
