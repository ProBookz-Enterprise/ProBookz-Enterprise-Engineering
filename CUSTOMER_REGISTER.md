# Customer Register

**Updated with P04.1 (2027-01-01): section 0f, section 9f and assumptions A59 to A61 are new. No customer answer was received.** Before that, after the independent P04 review (2027-01-01): **section 0e, section 9e, DATA-02 and assumptions A55 to A58 are new. The workflow is provisional and not approved by the customer.** Before that, after the review of the P03 follow-up: **assumption A54 is new. The reviewer gave no finance approval, and every question stays open.** Before that, after the P03 review: section 0d and assumptions A51 to A53. P04 before that: P04 changes: section 0c is new (provisional decisions on entry, approvals and credit), the role table has new lines, assumptions A36 to A44 come from P04 (A45 to A50 from P03), section 3a lists what is missing for P04, section 8 is up to date, and section 9c says what users will notice. The P02 review is answered in P03 (`P02_REVIEW_RESPONSE.md`), and P04 is built on the corrected P03. No customer answer was received.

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

## 0b. Provisional decisions made in P03

Nothing here is a signed financial rule. Where a rule is not known, the app keeps what the supplied app did, or refuses the row.

| ID | Approval or answer requested | Why we continue | Provisional decision in the app | What is affected if the answer differs | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- | --- |
| PB-Q01 | Is the sign of every account right? | The workbook shows the signs | A customer who owes us is plus. An advance is minus. What an agent owes us and what we owe the agent are two separate amounts | One function (`Ledger.Effect`) | GAP-029 | P08 |
| PB-Q05 | Is this the right equation: customer total = government fee + service charge - discount + VAT? | It matches the workbook | As written. Profit = service charge - discount + commission - agent fee | One function | GAP-029 | P08 |
| PB-Q06, PB-Q23, PB-D04 (P4) | Is every way to pay in the workbook sheet Cases right? Is the agent fee always part of what we owe the agent? | The four ways are tested against a second calculation | The supplied behaviour. The agent fee is part of what we owe when the agent's card paid | The function and new entries. Old balances would need a decision | GAP-075 | P05 |
| PB-Q07 | May an entry have no charge, or a commission without an agent? | Rows without a charge are in the customer's files | A row with only the government fee is allowed. Commission or fee without an agent is allowed and listed by the finance check | Entry check | GAP-076 | P04 |
| PB-Q08, PB-D08 (negative tax) | What happens when the discount is above the charge and there is VAT? How is VAT rounded when it is inside the typed amounts? | **Affected operation deferred:** such a row is refused | Refused on every route. Without VAT it is allowed. Each amount is rounded alone, half a fils up | Entry check, rounding for new documents | GAP-002, 032, 077 | P08 |
| PB-Q09 | Which VAT rate and customer details does an issued invoice keep? | An issued document must not change by itself | The rate, name, TRN and address of the day it was issued | Correction of an invoice, credit note | GAP-019, 068, 081 | P08 |
| PB-Q11, PB-Q13, PB-D05 (P7) | Does income count on the entry date, or when the work is finished? Does fixed commission wait too? | Both can be calculated | Supplied behaviour: an entry without work steps counts on its date; an invoice line counts when finished, in the month of the invoice; fixed commission counts at once. The other calculation is ready in the finance check | Profit reports and partner shares | GAP-001, 078 | P08 |
| PB-Q18 | Do entries that wait for approval count in balances and reports? | The supplied app has a setting for it | The setting stays: off means that all entries count, on means that only finally approved ones count. Person and time are now saved | Balances | GAP-012 | P04 |
| PB-Q20 | How is a wrong entry taken back? | Needed for safe corrections | Reject or delete with the log. A negative amount is refused. No reversal entry is made | Credit note, closed periods | GAP-081, 082 | P08 |
| PB-Q21, GAP-063 | Who may confirm the service rules, and how is it written down? | Rules stay off | Switching on, and each rule approved later, needs the name, the day and the place of the written confirmation. The app cannot check it. The owner or CFO who enters it answers for it | Switch on form | GAP-063, 095 | P04 |
| PB-Q21 (prices) | Which price is the right one: rule, package or quotation? | One check for every route | The rule. A package keeps the package price, and a quotation keeps the price it promised. Others need a reason from the owner, a manager or the CFO | One check | GAP-064 | P04 |
| PB-Q46 (rules) | Which rule amounts may staff and a PRO see? | Hiding more is safer than showing more | Staff see price, discount, commission and fee of the job. A PRO sees commission and fee only. Rule numbers are for finance roles | One function | GAP-094 | P04 |
| PB-Q46 (planned settings) | What happens to a planned change when the value was changed meanwhile? | No setting may start by surprise | It does not start. The owner or CFO approves it again or cancels it | Settings | GAP-098 | P04 |
| PB-Q37 | Do entries before the opening date count on top of the opening balances? | Only made-up balances are used | Supplied P02 behaviour: they count, with a warning. **No real balance is entered until finance answers** | Opening page, migration | GAP-065 | P10 |
| PB-Q39 | Is a correction a new opening or a dated entry? Do two people approve it? Does it change issued statements? | Made-up balances only | Still the opening itself is changed, by the owner or CFO, with a reason and the amounts that the person saw. **This is not the final accounting rule** | A dated entry needs a posting rule | GAP-065, 096 | P08, P10 |
| Credit limit | Does the limit also stop bulk entry and corrections? | One rule for every route | Yes. Changes that lower the debt are always allowed | One service | GAP-018 | P04 |

## 0c. Provisional decisions made in P04

Nobody has approved these. Each one can be changed in one place.

| ID | Approval or answer requested | Why we continue | Provisional decision in the app | What is affected if the answer differs | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- | --- |
| PB-Q14 | What may change on a job after it is saved, and what must a document show when one line is rejected? | A safe middle way is possible | A change after the first approval cancels that approval. Finishing the work, due dates and the employee can still change. A rejected line stays on the invoice, struck through and not charged | One list of protected facts (`ApprovalRules`); the invoice page | GAP-012, 079 | P08 |
| PB-Q15 | How are packages, quotations and invoices used in daily work? When is a quotation over? | The supplied way works | A quotation never posts. It can be converted once, closed as not accepted with a reason, and opened again. If the VAT rate changed, the person confirms the new total. No end date is checked. Bulk entry saves a package name as one line | Quotation page, packages | GAP-086, 090, 091 | P10 |
| PB-Q16 | Which numbers and prefixes, and may a number be missing? | The supplied numbers are kept | INV, QUO, BILL and so on per business, without duplicates. Cancelled and closed documents keep their number. Bulk entry batches have their own numbers (BAT) | Number settings | none | P08 |
| PB-Q17 | Who submits, approves, unlocks, rejects and deletes? One person or two? Which steps need a reason? | The review asks for the workflow in P04 | First approval: manager, owner or CFO. Final approval, reopening and rejecting a locked entry: owner or CFO. The final approval locks for everybody. Two different people is a setting, off by default. Reject, reopen, delete, cancel and close need a reason | Role checks, one setting | GAP-012, 021 | P08 |
| PB-Q19 (approve all) | One page, all rows found, or every page? | An exact list is safe in every case | The person chooses rows, a page, or all rows found by the filters, sees number and amount, and confirms. If one row changed, nothing is decided. Up to 1,000 rows at a time | One screen | GAP-014 | P08 |
| PB-Q19 (credit) | When does the app warn, when does it stop, and who may pass it? | One rule on every route | Warning from a percent of the limit (setting, 100 at the start), warning or block above the limit as set for the customer, block on hold. Exactly on the limit is allowed. A manager, the owner or the CFO may pass a limit, only the owner or CFO a hold, with a reason of at least 10 letters. It is in the audit log | One service, one setting | GAP-018 | P05 |
| PB-Q57 | Which filters, columns and exports are needed? | The customer's list of wishes gives most of them | Data pool: 3 months, 12 months, all, 100 rows a page, newest first, totals of all rows found, job date and entry date, export of the same rows. Quotations and invoices: filter by customer and status, export | Screens only | GAP-047 | P08 |
| PB-Q60 | What is the difference between due date, expiry and completion? | They are separate facts | Three separate fields for each line. A due date is not an expiry date. The person who does the work sets them. The warning time is the setting that exists already | Work items, alerts | GAP-091 | P07 |
| PB-Q61 | Real batch size, speed, file format, what happens with wrong rows? | A tested way for 200 rows was asked for | Typing, pasting from Excel, or CSV with a template, up to 1,000 rows. Wrong rows stay on the screen with the reason; the good ones can be saved alone. A job counts as "saved before" when customer, service and application number are the same, or without a number when all facts are the same; a person can say that it is another job. The file is kept. No .xlsx | Bulk entry | GAP-066, 088 | P10 |
| PB-Q07 | Commission or agent fee without an agent? | Supplied behaviour | Allowed, with a warning before saving | One check | GAP-076 | P08 |
| Walk-in | Walk-in customer in bulk entry? | Rows would be lost without a rule | A row needs a customer. Walk-in sales use Quick entry | One check | GAP-003 | P05 |

## 0d. After the independent P03 review

The reviewer accepted P03 as bounded engineering work. **This is not a financial approval.** These answers are still needed from the owner and finance:

| ID | Answer requested | What the app does until then | Gaps | Resolve in |
| --- | --- | --- | --- | --- |
| PB-D05 (P7) | Does fixed commission count before the work is finished? | Supplied behaviour, shown apart | GAP-001 | P08 |
| PB-D05, PB-D08 | What is right when the discount is above the charge with VAT? | Refused. This is a technical safety measure, not a tax rule. Old entries stay as they are | GAP-002 | P08, old data in P10 |
| PB-D04 | Is the agent fee added to what we owe the agent, as the app does? | Supplied behaviour, no automatic set-off between the two agent balances | GAP-085 | P05 |
| PB-Q13 | If an entry is rejected later, does an old report change, or does the rejection count from its own day? | The old report changes, and says that it is provisional | GAP-082 | P08 |
| PB-Q20 | How is a posted entry or an issued invoice taken back, and when is a month closed? May an invoice with a payment go to another customer? | Reject, cancel or delete with a reason and the log. No reversal document and no lock. The payment stays with the person who paid | GAP-081, 082 | P08 |
| ST-04 | Who from finance checks and signs the 35 cases? | Nothing is called approved | GAP-085 | P08 |

### Provisional role table

| Area | Owner | Manager | CFO | Accountant | Staff | PRO |
| --- | --- | --- | --- | --- | --- | --- |
| Change an entry with final approval (approvals on, P04) | No, reopen it first | No | No, reopen it first | No | No | No |
| Give the first approval (P04) | Yes | Yes | Yes | No | No | No |
| Give the final approval; reopen or reject a locked entry, with a reason (P04) | Yes | No | Yes | No | No | No |
| Reject, restore or delete an entry that is not locked, with a reason (P04) | Yes | Yes | Yes | No | No | No |
| Pass a credit limit, with a reason (P04) | Yes | Yes | Yes | No | No | No |
| Pass a hold, with a reason (P04) | Yes | No | Yes | No | No | No |
| See the history of an entry; archive a batch (P04) | Yes | Yes | Yes | No | No | No |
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
| Finance check (P03, no screen yet) | Yes | Yes | Yes | Yes | No | No |
| Audit log, backup, partner shares | Yes | No | Yes | No | No | No |

Documents, hub, banking and VAT also need the Full plan.

## 0e. After the independent P04 review

The reviewer accepted P04 as bounded engineering work. **Operations and finance have not accepted it.** These answers are needed. Nothing below was decided by us.

| ID | Answer requested | Who | What the app does until then | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- |
| PB-Q17 | Must the two approvals come from two different people? | Customer owner | A setting, off | GAP-021 | P08 |
| PB-Q17 | Who may approve, reject, reopen, delete and switch approvals off? | Customer owner | As in section 0c; only the owner or CFO switches | GAP-012 | P08 |
| PB-Q17 | What about entries saved or changed while approvals were off? | Customer owner, finance | They count, without the name of an approver | GAP-012 | P08 |
| PB-Q19 | From which percent of the limit does the app warn? Is exactly on the limit allowed? | Finance | 100 percent at the start; exactly on the limit is allowed | GAP-018 | P05 |
| PB-Q19 | Does a waiting entry use the limit? | Finance | Yes, as soon as it is saved | GAP-018 | P05 |
| PB-Q19 | The limit is lowered, or the customer is put on hold, after an entry was saved. Must the approval stop? | Finance, customer owner | No. The entry was checked when it was saved | GAP-018 | P05 |
| PB-Q19 | What does a hold stop, and who may pass a limit or a hold? | Customer owner | As in section 0c | GAP-018 | P05 |
| PB-Q20 | How is a final amount taken back: reversal entry, credit note, or cancelling? | Finance | Cancelling and rejecting, with reason and log | GAP-081, 082 | P08 |
| PB-Q15 | Until when is a quotation valid? | Customer owner | The date is shown, not checked | GAP-090 | P10 |
| PB-Q61 | Should a package in Bulk entry add all its steps? | Operations | It is one line, with a warning | GAP-091 | P10 |
| PRINT-01 | Is the printed invoice with 60 lines right? | Customer owner | Our own layout | GAP-047 | P08 |

## 0f. P04.1: new menu and screens

The project lead gave the HTML reference. **The customer has not seen the new screens.** Showing a function does not mean that it is approved.

| ID | Answer requested | Who | What the app does until then | Gaps | Resolve in |
| --- | --- | --- | --- | --- | --- |
| PB-Q49 | Is Arabic wanted, and for which screens and documents? Who checks the words? | Customer owner | English only. The screens work from right to left, but there is no Arabic text | GAP-040, 041 | P10 |
| UX-01 | Are the pages in the right group of the menu? | Operations, customer owner | Places as in `P04.1_SCREEN_MAP.md` | GAP-047 | P10 |
| UX-02 | Which tasks does each role do most? | Operations | Our proposal, in the same document | GAP-047 | P10 |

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
| P7 (PB-D05) | Fixed referral commission counts when work is saved, even if it is not finished. Percentage commission waits. Since P03 the profit and loss page shows how much of it is on unfinished work. | Should fixed commission count when work is saved, or when it is finished? | Owner and finance | P08 | OPEN |
| Negative tax (PB-D05, PB-D08) | Since P03 every route refuses service 50 with discount 100 and VAT. Before, bulk entry saved VAT -2.50. | Keep refusing it, cap the discount, or treat it as a credit with its own VAT rule? | Owner and finance | P08 | OPEN |
| P4 (PB-D04) | The agent fee is included in what we owe the agent. The cases are in the finance workbook, sheets Cases and Decisions. | Is this correct for every type of entry? | Finance | P05 | OPEN |
| P6 (PB-D08) | The VAT report has no government-fee figure, so that part could not be compared. | Is a government-fee figure needed in the VAT report? | Finance | P08 | OPEN |
| Invoice VAT rate (PB-Q09) | Since P03 an issued invoice keeps its rate when it is edited. | Is that right? What can be corrected, and with which document? | Owner and finance | P08 | OPEN |
| Commission rounding (GAP-032) | Percentage commission rounds an exact half differently from other amounts. Read in source, not run. | Which rounding rule applies? | Finance | P08 | OPEN |

## 3. Questions for P00

| ID | Question | Why it matters | Owner | Phase | Status |
| --- | --- | --- | --- | --- | --- |
| PB-Q56 | Confirm source code, repository, cloud, domains, credentials, licenses, documentation and support handover using the signed agreement. | Needed for handover and ownership | Customer owner, Ziyabo | P00, P12 | OPEN |
| PB-Q58 | Which preservation candidates and recommendations are mandatory initial scope? Who signs financial examples, states, permissions, migration and release acceptance? | Needed for the signed scope (ST-01) | Customer owner, Ziyabo, FDE | P00, P12 | OPEN |
| PB-Q63 | Confirm source rights, supplier licenses, candidate adoption vs clean rebuild, and which reference screens may be shared. | Needed for the reuse decision (PB-D01) | Sahir, technical lead, rights owner | P00 | OPEN |
| Ownership | Who owns the source code, and who can approve publication? PENDING CONFIRMATION. The P00 reviewer reports that both repositories are public now. | Needed before any public access (PB-D01) | Project lead, code owner | P00 | OPEN |
| Move | When should the repositories move to the Ziyabo GitHub organization? | Pending discussion with Sahir and Mubashira | Project lead | P12 | OPEN |

## 3a. Data and signatures that are missing

| ID | Needed | From | Used now instead | Blocks | Status |
| --- | --- | --- | --- | --- | --- |
| DATA-01 | Real, anonymised examples: about 20 entries, 5 invoices, the VAT return of one quarter, and the balances of 3 customers and 2 agents on one day | Customer and finance | The validation workbook and 35 made-up cases | Signed acceptance of the money rules (GAP-085) | OPEN |
| ST-02 | Pictures of the old screens that may be shown (Quick entry, Bulk entry, data pool, quotation) | Customer owner | Our own design | The comparison of the screens (GAP-047) | OPEN |
| ST-03 | A target for the time of each job, and a person who does each job three times in the old and the new way | Operations | A scripted browser, three trials each | Acceptance of the productivity (GAP-088) | OPEN |
| DATA-02 | Data that looks like a normal week: number of customers, rows in one bulk entry, typical services and mistakes | Operations | Made-up rows, up to 200 in one file | The comparison of speed and the demonstration (GAP-088) | OPEN |
| WITNESS-04 | Names of the operations manager and the finance reviewer who look at the P04 demonstration | Customer owner | Our own checks for each role | Signed acceptance of P04 | OPEN |
| SIGN-01 | Yes or No for each case in `P03_FINANCE_CASES.xlsx`, with name and date | Finance | Our own second calculation | Same | OPEN |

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
| A8 | A walk-in customer in bulk entry is expected to work without choosing an existing customer. The app refuses it with a clear message (P04); Quick entry accepts walk-in customers. | GAP-003 | Customer owner | OPEN |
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
| A28 | A quotation gives one invoice. A second one needs a copy of the quotation. | GAP-013 | Customer owner | OPEN |
| A29 | A discount above the charge without VAT is a real case, because the workbook has it. | GAP-002 | Finance | OPEN |
| A30 | The type of a cash book never changes after its first transaction. | GAP-074 | Finance | OPEN |
| A31 | A payment to an agent may be larger than the debt. The rest is then an advance to the agent. | PB-Q24 | Finance | OPEN |
| A32 | An old day is calculated from the present amounts. A corrected amount also changes the view of an old day. | GAP-082 | Finance | OPEN |
| A33 | Documents from before P03 show the present name of the customer, because the old one was never saved. | GAP-068 | Customer owner | OPEN |
| A34 | The second person who saves an old page must open it again. The app does not mix two changes. | GAP-031 | Customer owner | OPEN |
| A35 | The answer of a saving request is kept for 30 days to stop double saves. It holds the same data as the answer on screen. | GAP-027 | Customer owner | OPEN |
| A45 | A package in Quick entry keeps its package prices, also when a rule says another price. | GAP-064 | Customer owner | OPEN |
| A46 | A quotation keeps the price it promised when it becomes an invoice. | GAP-064 | Customer owner | OPEN |
| A47 | An old entry with another price can be saved again if its price is not changed. | GAP-064 | Customer owner | OPEN |
| A48 | A PRO needs commission and agent fee to choose an agent, but not the price of the customer. | GAP-094 | Customer owner | OPEN |
| A49 | While one person saves opening balances, others wait up to about one second to save settings or names. | GAP-096 | Customer owner | OPEN |
| A50 | No setting changes a saved entry or document. Two settings change what reports count, also for old days, as in the supplied app: count only finally approved entries, and claim the VAT on expenses. The month in which the VAT quarter ends changes the VAT periods. | GAP-019 | Finance | OPEN |
| A36 | A change of money, date, customer, service, application number, agent, staff or cash book cancels the first approval. Work dates and the employee do not. | GAP-012 | Finance | OPEN |
| A37 | After reopening, both approvals are needed again. | GAP-012 | Finance | OPEN |
| A38 | A reason has at least 3 letters; a reason to pass a credit limit, a hold or a rule has at least 10. | PB-Q17, PB-Q19 | Customer owner | OPEN |
| A39 | All good rows of one customer in a batch count together against the credit limit. | PB-Q19 | Finance | OPEN |
| A40 | A rejected line stays visible on the invoice of the customer. | GAP-079 | Customer owner and finance | OPEN |
| A41 | A quotation keeps the discount that was promised, also when a rule says something else later. The same as A46. | GAP-064 | Finance | OPEN |
| A42 | A date in a file is read day first (31/12/2026). An unclear name, date or amount is never guessed. | PB-Q61 | Operations | OPEN |
| A43 | The file and the rows of a batch are kept without an end date, because deleting them must not hide posted money. | PB-Q53, PB-Q61 | Customer owner | OPEN |
| A44 | Work can be marked as finished after the final approval. | PB-Q14 | Operations and finance | OPEN |
| A51 | A repeated request after the role of the person changed is refused, even if the new role may do the same. | GAP-027 | Development | OPEN |
| A52 | An issued invoice that goes back to an earlier customer shows the name, TRN and address of that time. | GAP-068 | Finance | OPEN |
| A53 | A payment stays with the customer who paid when the invoice goes to another customer. | GAP-081 | Finance | OPEN |
| A54 | If it is not known for which role an old answer was stored, nobody gets it again, and the person looks in the list. | GAP-027 | Development | OPEN |
| A55 | The credit limit is checked when an entry is saved or grows, not again at its approval. | PB-Q19 | Finance | OPEN |
| A56 | An approved entry that is changed while approvals are off keeps counting, without the names of the approvers. | PB-Q17 | Customer owner | OPEN |
| A57 | A bulk row with one filled field must be completed or removed. A job needs at least a service or an amount. | GAP-003 | Operations | OPEN |
| A58 | If a file has a date column and the cell is empty, the person enters the date. The app does not take today. | GAP-003 | Operations | OPEN |
| A59 | The places of the pages in the eight groups, and the group that is open at the start for each role, are our proposal. | UX-01 | Operations | OPEN |
| A60 | The frequent tasks on the dashboard are our proposal. They give no right to a page. | UX-02 | Operations | OPEN |
| A61 | There is no language button while only English exists. | PB-Q49 | Customer owner | OPEN |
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
| Paste or import rows from a spreadsheet | Built in P04: paste from Excel, CSV file with a template, check before saving. No .xlsx | Real batch size and process (PB-Q61) | P04 | OPEN |
| Lock rows after final approval | Built in P04: the final approval locks, the owner or CFO reopens with a reason | Who may unlock (PB-Q17) | P04 | OPEN |
| PRO people working for many companies | Built in P02: one PRO, many companies and customers. No statement per PRO yet | Relationships, names and payment (PB-Q62) | P05, P08 | OPEN |
| Packages with steps and due dates | A package is a list of priced lines. After saving, each line has its own dates, payment and completion (P04) | Steps and alerts (PB-Q60) | P04 | OPEN |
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

## 9b. What users will notice after P03

- Negative amounts, a negative VAT and an agent's card without an agent are refused, with the reason and the row number.
- Bulk entry also stops when a customer is on hold or over the limit.
- Pressing Save twice, or again after a lost connection, saves once.
- When somebody else changed the same record, the app says so and asks to open it again.
- A quotation gives one invoice only.
- An issued invoice keeps its VAT rate and the customer's name, TRN and address.
- Profit and loss says how much commission is on unfinished work.
- The type of a used cash book cannot be changed.
- The automatic rules are switched on in Service rules, no longer in Settings, and only with a written confirmation.
- When the rules are on, the price of the rule fills the forms and other prices need a reason.
- A planned settings change says "Not started" when the value was changed meanwhile. The owner or CFO decides.
- A correction of an opening balance is refused when somebody changed it meanwhile.
- The amounts, balances and reports did not change with the update.

## 9c. What users will notice after P04

- Bulk entry: paste from Excel or import a CSV file, check all rows, save the good ones and correct the others. Enter goes to the next row, Ctrl+D copies from above.
- Bulk entry finds jobs that are already saved.
- Saved batches are listed with their file and results. They can be archived, not deleted.
- The data pool has 100 rows a page, buttons for 3 months, 12 months and all, and the history of each entry.
- To approve many entries, choose them first. The app shows the number and the amount.
- An entry with the final approval is locked for everybody. The owner or CFO reopens it with a reason.
- Changing an entry after the first approval means that it needs this approval again.
- Reject, reopen, delete, cancel and close ask for a reason.
- A manager can pass a credit limit with a reason. A hold needs the owner or CFO.
- A quotation can be closed as not accepted.
- A changed invoice says "Revision" and its earlier versions can be opened. A rejected line is struck through.
- The employee can be chosen on every entry form. Work items show the days until the document expires.
- With the service rules on (they are off), bulk entry and the data pool also check the service charge, as the other forms do.
- The update itself changes no amount, balance or report.

## 9d. What users will notice after the P04 follow-up

- Profit and loss, Partners and VAT show a note for a period that has ended: a provisional view, worked out from the entries as they are today.
- An invoice that goes back to its first customer shows the details of the first issue again.
- No amount, balance or report changes, and the database does not change.

## 9e. What users will notice after the P04 review

- Bulk entry: a row with only a customer or only a date is not skipped any more. It must be completed or removed.
- Bulk entry: a row without a service and without an amount can't be saved. A file row without a date asks for the date.
- If somebody else changed an entry, invoice or adjustment meanwhile, approving, rejecting, deleting or cancelling asks to load the page again.
- After the update everybody reloads the open pages once.
- No amount, balance or report changes, and the database does not change.

## 9f. What users will notice after P04.1

- The menu has eight groups that open and close. Some pages are in another group than before. Search (Ctrl+K) finds every page.
- The role is at the top right. On a phone it is under the name of the business.
- The dashboard shows frequent tasks for the role, and some figures open the page behind them.
- The invoice form keeps the total and the Save button on the screen. Bulk entry has "Next problem".
- Work items show the status and the person. Lists have "Clear filters".
- No amount, right, rule or report changes, and the database does not change. Old links still work.

## 10. Evidence notes from the manual test

- Quick entry VAT: government fee 100, service charge 50 and VAT 2.50 gave 152.50.
- Separate businesses: Beta Stores could not see Alpha Traders invoices.
- Negative tax: discount 100 on service charge 50 showed a customer total of -52.50. The extra checks showed that bulk entry saves it, and quick entry refuses to save it.

## Answers (leave blank until approved)

| ID | Answer | Approved by | Date | Proof |
| --- | --- | --- | --- | --- |
| | | | | |
