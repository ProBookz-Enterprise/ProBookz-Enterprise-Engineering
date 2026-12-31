# P03 submission: financial calculation and independent checks

**Recommended outcome: PASS WITH ACCEPTED LIMITATIONS.** This is the developer's recommendation. The independent reviewer decides. The money rules are tested, but finance has not signed them.

| | |
| --- | --- |
| Application repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Business-Management |
| Engineering repository | https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Engineering |
| Exact tested app commit | `b20ccc4716c60130c5429d219a2471d7e2e57e63` |
| Previous app commit (P02) | `2240e1a65a0db4705a2d8f2c7addc8fc09997055` |
| Previous engineering commit (P02), with the instructions used | `2a6b60faeb3f3010014ec1ec9d905bafb867a03a` |
| Repomix of the app source | `evidence/repomix-P03.xml`, 119 files, SHA-256 `b4915c2a132372c64b289615903586381a009288c25bdc3d4c63d862cc6eb2de` |
| Authorization | Standing authorization of the project lead for P01 to P12, and the independent P02 review: "P02: PASS WITH ACCEPTED LIMITATIONS. P03: CONTINUE" |
| P02 review | Every point is answered in `P02_REVIEW_RESPONSE.md` |
| Publication permission | Not confirmed (GAP-051). The reviewer calls it an immediate dependency |

## 1. Where the results come from

| Result | Source that was tested | Place |
| --- | --- | --- |
| Build, 218 automated tests, package check, web build | The exact app commit above, on the developer's computer. The result counts only when `SUMMARY.txt` is there and names this commit | `evidence/P03_local/SUMMARY.txt` |
| Same build and tests on PostgreSQL 16.16, 17.12 and 18.4; finance cases; regression; upgrade; browser checks | The P02 commit plus the P03 files, in a separate Linux test environment. Git tree `0ed7dc83eb3c2a2bf7fcebd89203813a5fc6e1bd` | `evidence/P03_checks/`, `evidence/P03_screenshots/` |

`git rev-parse "HEAD^{tree}"` shows the tree of a commit. When it is the tree above, the submitted commit and the tested source are identical in every file.

All data is made up. No customer data and no secrets are in the source, the Repomix or the evidence.

## 2. What was done

| Work item | Result |
| --- | --- |
| W01 Effects | One function says what an entry does to the customer, our money, the agent, VAT and profit. The finance check lists every entry and proves opening + movements = closing |
| W02 Payment source and agent | Our bank, the customer's card and the agent's card, with commission deducted or returned later, with and without an agent fee. An agent's card without an agent is refused |
| W03 Recognition and tax | Negative VAT is refused on every route. Commission on unfinished work is shown apart. The two rules themselves stay open |
| W04 Corrections, retries, state | A repeated request saves once. Two people cannot overwrite each other. A quotation gives one invoice. An issued invoice keeps its VAT rate and customer details. A line can be added to a saved invoice |
| W05 Finance cases | 35 cases with a second, separate calculation, and a workbook for finance. Not signed |
| W06 Dates | Entry, saved, finished, approved and rejected are separate, with person and time. Books at the end of any day |

| P02 review | Corrected: the price of a rule holds on every route; a role sees only the rule amounts it needs; switching the rules on needs a recorded confirmation; settings always need the present version; a planned change never starts over another value; opening balances and other changes cannot overwrite each other. The 10 new tests failed before the corrections and pass now |

**What this means for the figures.** These are bounded financial integrity corrections, so P03 does touch financial behaviour: some rows are refused now, an issued invoice keeps its VAT rate when it is edited, repeated requests save once, and with the service rules on (they are off) prices are checked. The posting formula, the VAT formula and the report formulas are the same as before, and no finance rule was decided. The migration `MoneySafety` adds one table and new columns and changes no existing amount: 880 of 880 answers are the same after the upgrade.

The review of P02 also asks for clear words about P02: keeping old balances when a card limit or an agent setting changes (GAP-058, 059), and the opening balances, were financial integrity corrections too.

## 3. Acceptance checks

| Check | Result | Evidence |
| --- | --- | --- |
| PB-V03-01 Same facts, same effects | PASS against the workbook and our own calculation. Signed oracle: BLOCKED (GAP-085) | Tests `Same_facts_through_every_route_give_the_same_effects`, `Entry_has_the_reference_effects`; 43 of 43 workbook runs |
| PB-V03-02 Payment source and agent | PASS for the cases. Approval of P4: BLOCKED, the evidence is ready (PB-D04) | `P03_FINANCE_MATRIX.md`, F01 to F13 |
| PB-V03-03 Recognition and tax | PASS for refusing and showing. Signed acceptance of P7 and negative tax: BLOCKED, as the instructions ask (PB-D05, PB-D08) | Tests `Wrong_amounts_are_refused_on_every_route`, `Fixed_commission_on_open_work_is_shown_apart` |
| PB-V03-04 Rejects, retries, reversal | PASS. No credit note document yet (GAP-081), and Approve all still writes no audit line (GAP-014) | Tests `Ten_clicks_at_the_same_moment_save_once`, `An_old_page_cannot_overwrite_a_newer_change`, `Reject_restore_void_and_reversal_undo_exactly_what_was_posted`, `A_quotation_gives_one_invoice_even_at_the_same_moment` |
| PB-V03-05 Finance matrix | Cases tested: PASS. "Finance-signed": BLOCKED (GAP-085) | `P03_FINANCE_MATRIX.md`, `P03_FINANCE_CASES.xlsx` |
| PB-V03-06 Dates and cutoff | PASS for the calculation. Which date counts for income: BLOCKED (PB-Q13). No lock for closed periods (GAP-082) | Tests `Dates_stay_apart_and_a_cutoff_can_be_repeated`, `Work_and_approval_have_their_own_dates`; sheet Cutoff |
| ST-02 Comparison with old screens | NOT_RUN. No authorised captures were supplied (GAP-047) | |
| ST-04 Representative data | Made-up cases only. Real signed examples (DATA-01): NOT_RUN | `CUSTOMER_REGISTER.md`, section 3a |

## 4. Regression

| Check | Result |
| --- | --- |
| Tests of P02 | All 147 tests of P02 are kept, with 71 new ones: 218 of 218 on three PostgreSQL versions. Two P02 tests were adapted, because the rules are switched on in another place now. A run without a database skips 71 tests and does not count |
| Workbook | 43 of 43 runs match. The sales and VAT table is identical to P02 |
| Fresh install | PostgreSQL 16.16 and 18.4. On 16.16 the structure is the same as in an upgraded database |
| Upgrade of a P02 database with 55 businesses, 158 entries and 130 invoices | All rows of the 55 old tables unchanged. 880 answers compared: 880 identical. Back to P02 and upgrade again also works |
| Browser checks | P01 43 of 43, P02 51 of 51 (one step adapted: the rules are switched on in Service rules), new 30 of 30 |
| P00 probes | Same as P02, except the intended changes: one invoice per quotation, negative bulk rows refused, credit limit in bulk entry, VAT rate kept, new invoice line works |
| Speed | Measured on the final source: with 60,000 entries dashboard 0.7 s, receivables 1.0 s, about the same as P02 and still slow (GAP-030). An opening list of 2,000 rows is saved in about 1 s. One user, no load test |

## 5. Limitations and open decisions

- **Not decided by finance or the owner:** P7, negative tax, P4, the income date, the VAT rate of a corrected invoice, rounding with VAT inside. See `P03_FINANCE_MATRIX.md`, section 4, and `CUSTOMER_REGISTER.md`, section 0b.
- **Open Critical and High gaps:** GAP-012 (Critical, approval workflow, P04), and High: GAP-002, 014, 020, 029, 030, 051, 063, 065, 071, 082, 085.
- **No production use** of the money, approval and backup functions. The service rules stay off, and no real opening balance is entered, until the customer and finance answer (GAP-063, 065).
- The app records who confirmed the service rules. It cannot check that this is true.
- The final rule for corrections of opening balances is not decided (PB-Q39).
- The finance check has no screen yet.
- A program that sends no key is not protected against double saves. The web app always sends it.
- Extra invoices made earlier from one quotation stay. They must be cancelled by hand.
- Tests with several requests at the same moment were made, but no load test with many users. No screen-reader test and no cloud deployment was made.
- Resolved gaps are corrected and tested by us. Their independent verification is pending.

## 6. Documents

`GAP_REGISTER.md` (90 gaps: 49 resolved, 39 open, 2 deferred; also as CSV), `CUSTOMER_REGISTER.md`, `P02_REVIEW_RESPONSE.md`, `P03_FINANCE_MATRIX.md`, `evidence/P03_checks/README.md`.
