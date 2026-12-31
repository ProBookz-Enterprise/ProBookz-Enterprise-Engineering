# Customer Register

**Updated for P02 (2026-12-30).** P02 changes: section 0a is new (PB-Q21, PB-Q22, PB-Q37, PB-Q39 and PB-Q62 have a provisional decision), the role table has the P02 pages, assumptions A20 to A27 were added, and section 9a says what users will notice. No customer answer was received in P02. The P01 review came in on 2026-12-30: PB-Q17, PB-Q46, PB-Q48, PB-Q49 and PB-Q57 stay open, and the question about visible profit is now A27.

This is the Customer Feedback and Clarification Register. Every item is **OPEN**. Nobody has approved an answer. A provisional decision is ours; it lets the work continue and can be changed.

Until an item is answered, its affected work waits and other approved work continues. Record each answer with the name, date and place of approval.

## 0. Provisional decisions made in P01

| ID | Approval or answer requested | Why we continue | Provisional decision in the app | What is affected if the answer differs | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- | --- |
| PB-Q46 (roles) | Is the table below right for each role? | The app already has six roles, and the supplied rights exposed pay and money | The table below. It only removes rights; no role received a new right | One rule per page and per API route. No data changes | GAP-016, 022, 042 | P04 |
| PB-Q46 (access) | Who may invite, remove and recover users? May ProBookz support enter a business? | Access control cannot wait | Owner, manager and CFO invite. Only the owner makes an owner or CFO. Links last 7 days (invite) and 24 hours (password). Support cannot enter a business without an invitation | Invitation and reset screens | GAP-036, 037, 055 | P07, P10 |
| PB-Q17 | Who may edit, approve, unlock and delete? | The P00 review asks for the access rule in P01 and the workflow in P04 | PRO cannot edit entries. While approvals are on, only the owner or CFO changes, rejects or deletes an entry with the final approval, and only a manager, the owner or the CFO one with the first approval. Only the owner or CFO switches approvals on or off | Approvals and record editing | GAP-012, 021 | P04 |
| PB-Q48 | Which screens belong to Basic and Full? | Plan checks already work | The split in the supplied code | Menu and plan checks | GAP-048 | P10 |
| PB-Q49 | Which languages, on which screens and documents? | English work is not affected | English only. Numbers use 0 to 9, dates use day month year | Texts and layout. Amounts, dates and rights never depend on the language | GAP-040, 041 | P10 |
| PB-Q57 | Which searches, lists and reports do users need, and are old screens available for comparison? | A basic search was required in P01 | Ctrl+K finds customers, invoices, quotations, work items, companies and employees by name, phone or number | Search only | GAP-047 | P04 |

## 0a. Provisional decisions made in P02

| ID | Approval or answer requested | Why we continue | Provisional decision in the app | What is affected if the answer differs | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- | --- |
| PB-Q21 | Do automatic rules use the entry date or the save date? May somebody enter other values? Are old entries calculated again? | The logic can be built and tested with made-up values | Entry date. Other values only by owner, manager or CFO, with a reason of at least 10 letters, which stays on the entry. Saved entries are never calculated again. **Automatic rules are switched off** until the customer confirms | One function (`ServiceRules`) and one check at saving. No old entry changes | GAP-063, 064 | P04 |
| PB-Q22 | What happens below the first step, exactly on a step, with decimals and with a fine? Is the amount enough to choose the centre? | Same | The highest "from" amount that is not above the government fee counts. Exactly on the step belongs to the new step. Two decimals. Below the first step the entry is refused. A fine is part of the fee: 3,550.77 plus a fine of 100 is 3,650.77 and changes from Tasheel to Tawjeeh in the example | The amount steps. An own field for the fine would be needed if a fine must not change the centre | GAP-063 | P04 |
| PB-Q37 | What is the opening date? Which lists and totals are signed? Which side does each balance have? What about older entries and a list that is saved twice? | The page can be tested with made-up balances. **No real opening balance is entered** | One date for the whole business, not in the future. Older entries only give a warning. The same list cannot be saved twice. An account that already has an opening is refused | Date check, warnings | GAP-060, 065 | P10, P12 |
| PB-Q39 | Does a correction change old statements, or is it a new dated entry? Do two people approve it? | Same | It changes the opening from the opening date on. The owner or CFO does it alone, with a reason of at least 10 letters. Old value, new value and person stay in the log | Correction service. A dated entry would need a posting rule (P03) | GAP-060 | P03 |
| PB-Q62 | Can one PRO work for many companies? Who pays the PRO or referrer, and how is a referrer different from staff? What are the right names? | Separate lists change no balance | PRO and referrers have their own list, separate from staff, agents and logins. One PRO can have many companies and customers. An entry can name the PRO and the employee. No fee for a PRO is calculated | Statement and payment per PRO | GAP-067 | P05, P08 |
| PB-Q46 (settings) | Who may change tax, bank, approval and default amounts? | The supplied app let a manager change them without a log | The owner or CFO. A manager can ask, and the owner or CFO approves. A change can start on a later day, never in the past | List of protected settings | GAP-023 | P04, P10 |

### Provisional role table

| Area | Owner | Manager | CFO | Accountant | Staff | PRO |
| --- | --- | --- | --- | --- | --- | --- |
| Change an entry with final approval (approvals on) | Yes | No | Yes | No | No | No |
| Change an entry with the first approval (approvals on) | Yes | Yes | Yes | No | No | No |
| Profit of an entry | Yes | Yes | Yes | Yes | No | No |
| Dashboard | Full | Full | Full | Without profit | Without profit | Work and own reminders only |
| Work items, companies, employees, document tracker, hub | Yes | Yes | Yes | Yes | Yes | Yes |
| Quick and bulk entry, invoices, customers, enquiries | Yes | Yes | Yes | Yes | Yes | No |
| Payments, expenses, cash and bank | Yes | Yes | Yes | Yes | Yes, without pay details | No |
| Reconcile, bank statement, profit and loss, VAT, commission | Yes | Yes | Yes | Yes | No | No |
| Pay, IBAN and identity details, payroll | Yes | Yes | Yes | Yes | Own only | Own only |
| Users, staff list changes, general settings | Yes | Yes | Yes | No | No | No |
| Tax, bank, approval and default amounts in Settings (P02) | Yes | Asks for approval | Yes | No | No | No |
| Opening balances (P02) | Yes | No | Yes | No | No | No |
| Service list, customer groups, draft rules (P02) | Yes | Yes | Yes | Yes | No | No |
| Approve or stop a rule (P02) | Yes | No | Yes | No | No | No |
| Other values than the rules, with a reason (P02) | Yes | Yes | Yes | No | No | No |
| Credit limit, hold and group of a customer (P02) | Yes | Yes | Yes | Yes | No | No |
| PRO and referrer list (P02) | Yes | Yes | Yes | Yes | Yes | No |
| Audit log, backup, partner shares | Yes | No | Yes | No | No | No |

Documents, hub, banking and VAT also need the Full plan.

## 1. Scope choices (ST-01)

The proposal in Set 01 is to keep all five in the first release. The customer decides.

| ID | Choice | In the app now | Answer needed | Owner | Phase | Status |
| --- | --- | --- | --- | --- | --- | --- |
| SC-01 | Extended customer portal | Absent | Include now, defer or exclude, with the exact limits | Customer owner and Ziyabo | P07 | OPEN |
| SC-02 | Website enquiries and WhatsApp follow-up | Manual enquiry list only | Include now, defer or exclude, with the exact limits | Customer owner and Ziyabo | P07 | OPEN |
| SC-03 | Business Hub | Service guide and contact lists, inside one business | Include now, defer or exclude, with the exact limits | Customer owner and Ziyabo | P07 | OPEN |
| SC-04 | English/Arabic website content | Absent | Include now, defer or exclude, with the exact limits | Customer owner and Ziyabo | P10 | OPEN |
| SC-05 | Feedback and support across businesses | Absent | Include now, defer or exclude, with the exact limits | Customer owner and Ziyabo | P10 | OPEN |

## 2. Money decisions

| ID | What the app does now | Decision needed | Owner | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| P7 (PB-D05) | Fixed referral commission counts when work is saved, even if it is not finished. Percentage commission waits until it is finished. | Should fixed commission count when work is saved, or when it is finished? | Owner and finance | P03, P08 | OPEN |
| Negative tax (PB-D05, PB-D08) | Service 50 with discount 100: bulk entry saves VAT -2.50 and customer total -52.50. Quick entry and invoice refuse it. | Block it, cap the discount, allow it with a warning, or treat it as a credit with its own VAT rule? | Owner and finance | P03, P08 | OPEN |
| P4 (PB-D04) | The agent fee is included in what we owe the agent. | Is this correct for every type of entry? | Finance | P03 | OPEN |
| P6 (PB-D08) | The VAT report has no government-fee figure, so that part could not be compared. | Is a government-fee figure needed in the VAT report? | Finance | P08 | OPEN |
| Invoice VAT rate (PB-Q09) | Editing an issued invoice applies today's VAT rate from Settings. | Should the original rate stay? What can be corrected, and how? | Owner and finance | P03, P08 | OPEN |
| Commission rounding (GAP-032) | Percentage commission rounds an exact half differently from other amounts. Read in source, not run. | Which rounding rule applies? | Finance | P08 | OPEN |

## 3. Questions for P00

| ID | Question | Why it matters | Owner | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| PB-Q56 | Confirm source code, repository, cloud, domains, credentials, licenses, documentation and support handover using the signed agreement. | Needed for handover and ownership | Customer owner, Ziyabo | P00, P12 | OPEN |
| PB-Q58 | Which preservation candidates and recommendations are mandatory initial scope? Who signs financial examples, states, permissions, migration and release acceptance? | Needed for the signed scope (ST-01) | Customer owner, Ziyabo, FDE | P00, P12 | OPEN |
| PB-Q63 | Confirm source rights, supplier licenses, candidate adoption vs clean rebuild, and which reference screens may be shared. | Needed for the reuse decision (PB-D01) | Sahir, technical lead, rights owner | P00 | OPEN |
| Ownership | Who owns the source code, and who can approve publication? PENDING CONFIRMATION. The P00 reviewer reports that both repositories are public now. | Needed before any public access (PB-D01) | Project lead, code owner | P00 | OPEN |
| Move | When should the repositories move to the Ziyabo GitHub organization? | Pending discussion with Sahir and Mubashira | Project lead | P12 | OPEN |

## 4. Questions raised by the test results

| ID | Question | Linked gap or need | Owner | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| Walk-in | How should bulk entry handle a blank or walk-in customer: create a walk-in customer, or save the row without one? | GAP-003 | Customer owner, Operations | P04 | OPEN |
| PB-Q17 | Who may submit, approve, reject, final approve, unlock, delete and reverse? Can one person approve own entries? Which actions need reasons? | GAP-012, GAP-021, GAP-022 | Customer owner, Finance, Admin | P04 | OPEN |
| PB-Q18 | Do unapproved/ordinary-approved entries post to cash, statements, agent balances, VAT or only after final approval? Which reports obey the optional gate? | Approval timing in reports | Customer owner, Finance | P03 | OPEN |
| PB-Q19 | Does Approve All act on one page, all loaded rows or every matching row across pages/server? What happens with blank dates or concurrent edits? | GAP-014 | Customer owner, Finance | P04 | OPEN |
| PB-Q46 | Replace current manual auth workflow with which invitation/recovery policy? Confirm multi-org staff login rule, role permissions, account suspension and support consent. | GAP-022 | Customer owner, Admin, FDE | P01, P07, P10 | OPEN |
| PB-Q52 | Specify backup scope including attachments, frequency, retention, location, encryption, restore ownership, RPO/RTO and restore-test acceptance. | GAP-020 | Customer owner, FDE | P12 | OPEN |
| PB-Q54 | Confirm tenant/users/concurrency/monthly entries/document volume, cloud region, budget, SLA, support, monitoring and measurable response-time targets. | GAP-030 | Customer owner, FDE | P11 | OPEN |
| PB-Q60 | How do service application due dates, service expiry, document expiry and completion differ; who may change them and what alerts apply? | Work due dates and package steps | Operations owner | P04 | OPEN |
| PB-Q61 | Confirm ~200 daily rows, real batch sizes, required speed, Google Sheets process, paste/Excel templates, failed row handling and number of concurrent operators. | Bulk entry of about 200 rows a day | Operations owner, finance | P04 | OPEN |
| PB-Q62 | Confirm many company relationships, service agent payable/receivable, referrer versus salaried staff, customer/PRO fee and role naming. | PRO people and service agents | Customer owner, finance | P02 | OPEN |

## 5. Other open questions

These 50 questions are also OPEN. The full wording is in Set 04, file `Customer_Clarification_Trace.csv`. Sections 2 to 5 together cover all 63 questions.

| ID | Topic | Owner | Phase | Status |
| --- | --- | --- | --- | --- |
| PB-Q01 | Account sign model | Customer owner, Finance | P03 | OPEN |
| PB-Q02 | Dashboard formula | Customer owner, Finance | P08 | OPEN |
| PB-Q03 | Customer totals | Customer owner, Finance | P08 | OPEN |
| PB-Q04 | Staff totals | Customer owner, Finance | P08 | OPEN |
| PB-Q05 | Service charge equation | Customer owner, Finance | P03 | OPEN |
| PB-Q06 | Funding scenario matrix | Customer owner, Finance | P03 | OPEN |
| PB-Q07 | Fee-only row | Customer owner, Finance | P03, P04 | OPEN |
| PB-Q08 | VAT basis | Customer owner, Finance | P03 | OPEN |
| PB-Q10 | Input VAT | Customer owner, Finance | P05, P08 | OPEN |
| PB-Q11 | Credit timing versus completion | Customer owner, Finance | P03 | OPEN |
| PB-Q12 | Advance and allocation | Customer owner, Finance | P05 | OPEN |
| PB-Q13 | Recognition | Customer owner, Finance | P03 | OPEN |
| PB-Q14 | Work changes | Customer owner, Finance | P04 | OPEN |
| PB-Q15 | Invoice/package workflow | Customer owner, Operations | P04 | OPEN |
| PB-Q16 | Numbering | Customer owner, Finance | P04 | OPEN |
| PB-Q20 | Correction/reversal | Customer owner, Finance | P03 | OPEN |
| PB-Q21 | Commission histories | Customer owner, Finance | P02 | OPEN |
| PB-Q22 | Threshold edges | Customer owner, Finance | P02 | OPEN |
| PB-Q23 | Agent modes | Customer owner, Finance | P03, P05 | OPEN |
| PB-Q24 | Agent payment allocation | Customer owner, Finance | P05 | OPEN |
| PB-Q25 | Settlement ageing | Customer owner, Finance | P05 | OPEN |
| PB-Q26 | Card liability and limits | Customer owner, Finance | P06 | OPEN |
| PB-Q27 | Transfer validity | Customer owner, Finance | P05 | OPEN |
| PB-Q28 | Referral counting | Customer owner, Finance | P08 | OPEN |
| PB-Q29 | Referral history | Customer owner, Finance | P08 | OPEN |
| PB-Q30 | Referral payout | Customer owner, Finance | P08 | OPEN |
| PB-Q31 | Owner finance | Customer owner, Finance | P05, P08 | OPEN |
| PB-Q32 | Payroll and gratuity | Customer owner, Finance | P09 | OPEN |
| PB-Q33 | Loans | Customer owner, Finance | P06 | OPEN |
| PB-Q34 | Reconciliation sides | Customer owner, Finance | P06 | OPEN |
| PB-Q35 | Balance-only adjustments | Customer owner, Finance | P06 | OPEN |
| PB-Q36 | Adjustment approval | Customer owner, Finance | P06 | OPEN |
| PB-Q37 | Opening cutover | Customer owner, Finance | P02 | OPEN |
| PB-Q38 | Historical migration | Customer owner, Finance, FDE | P10 | OPEN |
| PB-Q39 | Opening corrections | Customer owner, Finance | P02 | OPEN |
| PB-Q40 | Document versions | Customer owner, Operations | P07 | OPEN |
| PB-Q41 | Document data validation | Customer owner, Operations, FDE | P07 | OPEN |
| PB-Q42 | Expiry reminders | Customer owner, Operations | P07, P09 | OPEN |
| PB-Q43 | Original custody | Customer owner, Operations | P07 | OPEN |
| PB-Q44 | Portal boundary | Customer owner, Admin, FDE | P07 | OPEN |
| PB-Q45 | Portal tickets/documents | Customer owner, Operations | P07 | OPEN |
| PB-Q47 | Organization versus branch | Customer owner, FDE | P10 | OPEN |
| PB-Q48 | SaaS editions/subscriptions | Customer owner, Product owner | P10 | OPEN |
| PB-Q49 | Languages | Customer owner, Product owner | P01, P10 | OPEN |
| PB-Q50 | Website publishing/routing | Customer owner, Product owner | P07, P10 | OPEN |
| PB-Q51 | Integrations | Customer owner, Product owner, FDE | P07, P12 | OPEN |
| PB-Q53 | Audit/destruction | Customer owner, Admin, FDE | P11 | OPEN |
| PB-Q55 | Mobile/offline | Customer owner, Product owner | P11 | OPEN |
| PB-Q57 | Catalog/report UX | Customer owner, Operations, FDE | P01, P04 | OPEN |
| PB-Q59 | Business Hub scope | Customer owner, Sahir | P07 | OPEN |

## 6. Assumptions used in P00

| No. | Assumption | Used for | Who confirms | Status |
| --- | --- | --- | --- | --- |
| A1 | Workbook figures are old reference figures, not approved results. | Comparing P1 to P7 | Finance | OPEN |
| A2 | VAT of 5% is a test value only. No legal claim is made. | Workbook cases | Finance | OPEN |
| A3 | Results from the baseline ZIP also apply to the tested commit, because 74 of 75 source files have matching text. `web/package-lock.json` was not compared. | All extra P00 checks | Project lead | OPEN |
| A4 | PostgreSQL 18.4 (manual test, as reported) and 16.16 (extra checks) are acceptable for P00, although the instructions name 17. | Test environment | Project lead | OPEN |
| A5 | Made-up data is enough for P00. No customer data was used. | All P00 tests | Project lead and customer | OPEN |
| A6 | The plan limits written in the code are only what the app does now, not the agreed plans (PB-D02, PB-Q48). | Basic and Full comparison below | Product owner and finance | OPEN |
| A7 | The "expected" result in each gap is a proposal. | `GAP_REGISTER.md` | Project lead | OPEN |
| A8 | A walk-in customer in bulk entry is expected to work without choosing an existing customer. The app refuses it today. | GAP-003 | Customer owner | OPEN |
| A10 | The role table in section 0 is a safe start. | P01 rights | Customer owner | OPEN |
| A11 | An accountant may see pay data, because they run payroll in the supplied app. | GAP-016 | Customer owner | OPEN |
| A12 | "My reminders" are private. | GAP-038 | Customer owner | OPEN |
| A13 | Staff see their own leave and attendance only. | P01 rights | Customer owner | OPEN |
| A14 | A cash book shows staff the amount of a salary payment, but not the person. | GAP-016 | Customer owner and finance | OPEN |
| A15 | A changed role or password works at once, and the person may have to sign in again. | GAP-033 | Customer owner | OPEN |
| A16 | The menu starts with money for an accountant and with reports for a CFO. All pages keep their old names. | Menu | Customer owner | OPEN |
| A17 | PostgreSQL 17 is the supported version; 16 and 18 are tested too. | GAP-009 | Project lead | OPEN |
| A19 | Profit is for the owner, manager, CFO and accountant. Staff and PRO do not get it. | GAP-042 | Customer owner | OPEN |
| A18 | No real customer data is in any database yet. | GAP-046 | Sahir | OPEN |
| A20 | The rule order is: customer, then group, then everybody; one agent, then every agent. The latest first day counts. | GAP-063 | Customer owner and finance | OPEN |
| A21 | An empty amount in a rule means "not set". Then 0 is used, and the screen says so. | GAP-063 | Finance | OPEN |
| A22 | A new way to settle with an agent counts for new entries only. | GAP-059 | Finance | OPEN |
| A23 | An issued invoice keeps the business name, address, TRN and wording of its day. Phone and bank details are the present ones, so that nobody pays to a closed account. | Settings versions | Customer owner and finance | OPEN |
| A24 | A payment to or from an archived customer or agent stays possible, to settle the old balance. An archived cash book takes no new payment. | GAP-062 | Finance | OPEN |
| A25 | An archived party can be restored by the people who may edit it. | GAP-062 | Customer owner | OPEN |
| A26 | The three amounts 1,360.85, 3,550.77 and 3,626.91 in the tests come from the validation workbook. They are examples, not approved rules. | PB-Q22 | Finance | OPEN |
| A27 | Staff do not get the profit of an entry, but they can work it out from the service charge, commission and fee that they enter. These fields stay visible, because staff need them for the work. | GAP-042, PB-Q46 | Customer owner | OPEN |
| A9 | VAT is calculated on the service charge after discount, not on the government fee. Seen in the test: 50 gives 2.50. | VAT checks | Finance | OPEN |

## 7. Basic and Full plans in the app now

Read from `api/src/ProBookz.Domain/Common.cs:101`. This is not an agreed product list.

| Modules | Basic | Full |
| --- | --- | --- |
| Core, sales, daily work, customers, money, reports, HR, payroll | Yes | Yes |
| Documents, banking, VAT, office, partners, Business Hub | No | Yes |

**Decision needed (PB-D02, PB-Q48):** is this the correct split, and exactly which screens and APIs belong to Basic? Owner: product owner and finance. Status: OPEN.

## 8. Feedback and possible improvements

These come from the customer call notes in Set 01 and the mapping. The notes are a paraphrase, so Kasim must confirm the meaning.

| Topic | In the app now | To confirm | Phase | Status |
| --- | --- | --- | --- | --- |
| Paste or import rows from a spreadsheet | Typed bulk rows only | Real batch size and process (PB-Q61) | P04 | OPEN |
| Lock rows after final approval | Two approvals, but no lock | Who may unlock (PB-Q17) | P04 | OPEN |
| PRO people working for many companies | Built in P02: one PRO, many companies and customers. No statement per PRO yet | Relationships, names and payment (PB-Q62) | P05, P08 | OPEN |
| Packages with steps and due dates | A package is only a list of priced lines | Steps and alerts (PB-Q60) | P04 | OPEN |
| WhatsApp button on enquiries | Not present | Link only, or sending through a service (PB-Q51) | P07 | OPEN |
| Arabic and other languages | English back office | Which languages and where (PB-Q49) | P01, P10 | OPEN |

## 9. What users will notice after P01

Useful for training. No customer feedback on it was received yet.

- Everybody signs in once again after the update.
- Search (Ctrl+K) and **+ New** are at the top. The role is shown beside the business name.
- Staff no longer see colleagues' pay, leave and attendance. PRO logins lose the money, sales and customer pages.
- When approvals are on, staff cannot change an approved entry. A manager cannot change one with the final approval.
- Staff no longer see the profit in Quick entry and in Staff performance.
- A page that is not allowed says why, instead of showing an error.
- The amounts, invoice numbers and calculations did not change.

## 9a. What users will notice after P02

- New pages under Setup: Opening balances, Service list, Service rules, PRO & referrers and Customer groups.
- Opening balances are no longer in the normal forms. The owner or CFO enters them on their own page.
- A customer, agent or cash book that is not used any more is archived, with a reason. It can be restored.
- Staff cannot change the credit limit, hold and group of a customer.
- A manager's change of tax, bank, approval or default amounts waits for the owner or CFO.
- Settings have a History page that also lists what is still missing.
- Nothing changes in the entry forms until the owner or CFO switches the automatic rules on.
- The amounts, invoice numbers and reports did not change with the update.

## 10. Evidence notes from the manual test

- Quick entry VAT: government fee 100, service charge 50 and VAT 2.50 gave 152.50.
- Separate businesses: Beta Stores could not see Alpha Traders invoices.
- Negative tax: discount 100 on service charge 50 showed a customer total of -52.50. The extra checks showed that bulk entry saves it, and quick entry refuses to save it.

## Answers (leave blank until approved)

| ID | Answer | Approved by | Date | Proof |
| --- | --- | --- | --- | --- |
| | | | | |
