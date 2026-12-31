# P02: rules, opening balances and settings

All values here are made up or come from the validation workbook. They are not approved rules of the customer.

## 1. Which rule counts

| Step | Rule | Order |
| --- | --- | --- |
| 1 | Name | The typed service is found by its name or another spelling. Capital letters and spaces do not matter |
| 2 | Amount step | The highest "from" amount that is not above the government fee decides which service it counts as |
| 3 | Customer price: service charge, discount | One customer, then the group, then every customer |
| 4 | Agent: commission, agent fee | One agent, then every agent |
| 5 | Date | The latest first day that is not after the entry date |
| 6 | Status | Only approved rules. Drafts and stopped rules never count |

Each amount is searched alone. When the rule for one agent sets only the commission, the fee comes from the rule for every agent. "Not set" and 0 are different. When nothing is set, 0 is used and the screen says so.

Two approved rules for the same case with the same first day are refused. An approved rule is never changed; a new rule with a later first day replaces it.

## 2. Decision table that was tested

Steps: 1,360.85 Tawjeeh, 3,550.77 Tasheel, 3,626.91 Tawjeeh.

| Government fee | Counts as | Case |
| --- | --- | --- |
| 1,360.84 | Refused | Below the first step |
| 1,360.85 | Tawjeeh | Exactly on the step |
| 3,550.76 | Tawjeeh | One fils below |
| 3,550.77 | Tasheel | Exactly on the step |
| 3,626.90 | Tasheel | One fils below |
| 3,626.91 | Tawjeeh | Exactly on the step |
| 3,650.77 | Tawjeeh | 3,550.77 plus a fine of 100. **PB-Q22 decides if this is right** |

| Other case | Result |
| --- | --- |
| Commission 0 for one agent, 60 for every agent | 0 |
| Discount only in the group rule, charge in the customer rule | Each from its own rule |
| Rule 50 from January, 70 from June, 999 from tomorrow | 50 before June, 70 from June on, 999 not yet |
| Negative amount, more than two decimals, customer and group together, step without a service | Refused with a reason |
| Staff type another commission, fee or discount | Refused |
| Manager types another value without a reason of 10 letters | Refused |
| Rule, name or agent is changed later | Saved entries stay as they were |

Tests: `ServiceRulesTests` (4 tests, 11 cases) and `Rules_need_approval_and_protect_commission_fee_and_discount`.

## 3. Opening balances: control totals

Made-up list in the test `Opening_balances_are_previewed_and_saved_once`, opening date 1 January 2026:

| Account | Entered | Report after saving |
| --- | --- | --- |
| Customer | Owes us 1,000 | Balance 1,000 |
| Customer | Advance 40 | Balance -40 |
| Agent | We owe 500, owes us 50 | Payable 500, receivable 50 |
| Cash | 200 | 200 |
| Card, limit 5,000 | Used 300 | Debt 300 |
| Card, limit 10,000 | Used 2,000 | Debt 2,000, available 8,000 |
| Loan | 7,000 | 7,000 |
| Partner | Capital 900 | In the capital total 900 |
| Staff | Advance 30, office cash 20 | In the totals 1,080 and 220 |
| Company | Linked to a customer | No balance |
| **Totals in the log** | | Owes us 1,080, we owe 9,840, cash 220, capital 900 |
| **Profit and loss** | | Profit 0, net 0: openings are not income or expense |

| Safety check | Result |
| --- | --- |
| List or date changed after the preview | Nothing saved |
| Somebody changes an account between preview and save | Nothing saved |
| Same save sent five times together | One batch |
| Same list again, or an account that already has an opening | Refused |
| One wrong row of twelve | Nothing saved |
| Database error in the middle | Nothing saved, and the same preview works afterwards |
| Correction without a reason of 10 letters | Refused |
| Log changed or deleted in the database | Refused by PostgreSQL |

**No real opening balance was entered.** That needs the signed totals of the customer (GAP-065).

## 4. Separate parties

| Party | Own list | Links | Balance |
| --- | --- | --- | --- |
| Customer | Customers | Group | Statement per customer |
| Company | Companies | One customer | Through the customer |
| Employee of a company (the work is for them) | Employees | One company | None |
| Service agent | Service agents | None | Payable and receivable per agent |
| PRO, referrer | PRO & referrers | Many companies and customers | None yet (GAP-067) |
| Staff | Staff | Department, login | Salary and advances |
| Login | Users & roles | One staff file | None |

Archived parties stay in entries and reports. The server refuses them for new work, except a payment that settles an old balance.

## 5. Screens (UI-01 to UI-11, ST-02)

| Check | Result |
| --- | --- |
| UI-01 task clarity | One page per task. Opening: fill, preview, save. Rules: draft, approve, try. Not tried with a real user |
| UI-02 backend truth | Saved results were checked through the API |
| UI-03 hierarchy | New pages are in the group Setup |
| UI-04 states | Wrong row, old preview, nothing to save, no right, waiting approval: `ui_results.json` |
| UI-05 responsive and accessible | 390, 768 and 1366 px in three test languages; every control has a name. Limits in GAP-049 |
| UI-06 references, ST-02 | **NOT_RUN.** No authorised captures of the old screens were supplied. Fallback: own design. No claim that it equals the old system (GAP-047) |
| UI-07 continuity | All pages and addresses of P01 still work; the 43 browser checks of P01 were repeated |
| UI-08 real evidence | Screenshots of the running app with made-up data |
| UI-09 consistency | Same cards, tables, forms and colours |
| UI-10 maturity | Own design, no copying |
| UI-11 firewall | Only functions named in P02-W01 to W07 |

## 6. Settings

| Setting | Who | Works from |
| --- | --- | --- |
| Name, phone, wording, lists, prefixes, HR values | Owner, manager, CFO | Today, or a later day with a reason |
| VAT, TRN, currency, bank, approvals, automatic rules, default amounts | Owner or CFO. A manager can ask for it | Same, after the approval. Never in the past |

Every change is one numbered version with old value, new value, person, reason and first day. Saved entries and invoices are not calculated again. One exception from P00 is still open: editing an issued invoice uses the VAT rate of today (GAP-019, P03).
