# P03: money rules and finance cases

**Not signed.** Finance has not approved these cases (GAP-085). The workbook for finance is `evidence/P03_checks/finance_cases/P03_FINANCE_CASES.xlsx`; it has formulas and columns for Yes or No.

## 1. What an entry does

Government fee F, service charge S, discount D, commission C, agent fee A, VAT V on S - D.

| Who pays the government fee | Customer owes us | Our money | We owe the agent | The agent owes us |
| --- | --- | --- | --- | --- |
| Our cash, bank or card | + F + S - D + V | - F | 0 | + C - A |
| The customer's own card | + S - D + V | 0 | 0 | + C - A |
| Agent's card, commission deducted | + F + S - D + V | 0 | + F - C + A | 0 |
| Agent's card, commission returned later | + F + S - D + V | 0 | + F + A | + C |

Profit = S - D + C - A. Check for every entry: customer + our money + agent owes us - we owe agent = V + profit. Every amount has two decimals, and half a fils is rounded up.

In an invoice, the customer, our money, the agent and VAT count from the invoice date. Only the profit waits until the work of the line is finished (cases F27 and F28).

## 2. Cases

"Expected" was calculated by a separate script from the rules above, not by the app. The table shows the app after all steps of the case. In every case that is not refused, all six amounts are equal to the expected ones.

| Case | What | Customer owes | Our bank | We owe agent | Agent owes us | VAT | Profit | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F01 | Our bank pays the fee, sale on credit | 1,100.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 100.00 | Match |
| F02 | Our bank pays, customer pays all | 0.00 | 105.00 | 0.00 | 0.00 | 5.00 | 100.00 | Match |
| F03 | Customer pays in advance, then part of it is used | -250.00 | 300.00 | 0.00 | 0.00 | 0.00 | 50.00 | Match |
| F04 | Part payment | 494.50 | -400.00 | 0.00 | 0.00 | 4.50 | 90.00 | Match |
| F05 | Customer's own card pays the fee, with VAT | 94.50 | 0.00 | 0.00 | 0.00 | 4.50 | 90.00 | Match |
| F06 | Customer's card, agent gives commission and takes a fee | 100.00 | 0.00 | 0.00 | 25.00 | 0.00 | 125.00 | Match |
| F07 | Our bank, commission given back by the agent | 1,100.00 | -975.00 | 0.00 | 0.00 | 0.00 | 125.00 | Match |
| F08 | Agent's card, commission deducted, then settled | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 | Match |
| F09 | Agent's card, commission returned later, then settled both ways | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 | Match |
| F10 | Agent's card, no agent fee | 1,100.00 | 0.00 | 970.00 | 0.00 | 0.00 | 130.00 | Match |
| F11 | Agent's card, only an agent fee | 1,100.00 | 0.00 | 1,005.00 | 0.00 | 0.00 | 95.00 | Match |
| F12 | Fee only: no charge and no commission | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 | Match |
| F13 | Fee only on the agent's card, commission is all we earn | 76.14 | 0.00 | 21.14 | 0.00 | 0.00 | 55.00 | Match |
| F14 | Service only: no government fee | 52.50 | 0.00 | 0.00 | 0.00 | 2.50 | 50.00 | Match |
| F15 | Quick entry, charge typed with VAT inside | 1,094.50 | -1,000.00 | 0.00 | 25.00 | 4.50 | 115.00 | Match |
| F16 | Quick entry, charge 10.00 with VAT inside (rounding) | 10.00 | 0.00 | 0.00 | 0.00 | 0.48 | 9.52 | Match |
| F17 | Fils: 33.33 with VAT | 35.01 | -0.01 | 0.00 | 0.00 | 1.67 | 33.33 | Match |
| F18 | Exact half fils: VAT on 0.10 is 0.005 | 0.11 | 0.00 | 0.00 | 0.00 | 0.01 | 0.10 | Match |
| F19 | Largest usual amounts | 1,129,629.61 | 0.00 | 1,001,234.55 | 54,321.09 | 6,172.84 | 176,543.31 | Match |
| F20 | Correction: charge and fee were typed wrong | 1,050.00 | -900.00 | 0.00 | 0.00 | 0.00 | 150.00 | Match |
| F21 | Correction: agent and commission added later | 1,100.00 | -1,000.00 | 0.00 | 25.00 | 0.00 | 125.00 | Match |
| F22 | Rejected | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | Match |
| F23 | Rejected and restored | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 | Match |
| F24 | Entry deleted, another one stays | 1,070.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 70.00 | Match |
| F25 | Invoice cancelled, another one stays | 1,073.50 | -1,000.00 | 0.00 | 0.00 | 3.50 | 70.00 | Match |
| F26 | Rejected after the customer paid: the money stays as an advance | -1,105.00 | 1,105.00 | 0.00 | 0.00 | 0.00 | 0.00 | Match |
| F27 | Invoice work not finished: no income yet | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 0.00 | Match |
| F28 | Invoice work finished later | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 | Match |
| F29 | Discount as large as the charge | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 | Match |
| F30 | Discount above the charge, without VAT | 950.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | -50.00 | Match |
| F31 | All four ways to pay on one customer | 1,415.00 | 0.00 | 950.00 | 0.00 | 15.00 | 450.00 | Match |
| F32 | Discount above the charge, with VAT (negative tax) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | Refused, as expected |
| F33 | Agent's card without an agent | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | Refused, as expected |
| F34 | Negative fee | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | Refused, as expected |
| F35 | 100 charge and 10 discount, both typed with VAT inside | 90.01 | 0.00 | 0.00 | 0.00 | 4.29 | 85.72 | Match |

35 cases: 32 match, 3 are refused as expected. The invoice with four lines also matches on four report days, and the income of two neighbouring periods is the income of both together (100.00 + 50.00 = 150.00).

## 3. Dates (W06)

| Date | What it decides now |
| --- | --- |
| Document date (entry or invoice) | The month of balance, VAT and profit |
| Saved | Only the log |
| Work finished | From when the profit of an invoice line counts |
| Manager and final approval | Only a stamp, unless "count only finally approved entries" is on |
| Rejected | From then on the entry does not count |

`GET /reports/finance-check?from&to` shows all of them, the books at the end of a day, and the profit by entry date and by completion date. An old day is calculated from the present amounts. There is no lock for closed periods (GAP-082).

## 4. What stays blocked

| Subject | Status | What the app does |
| --- | --- | --- |
| P7: fixed commission on unfinished work | OPEN, PB-D05 | Supplied behaviour. The amount is shown apart |
| Negative tax | OPEN, PB-D05, PB-D08 | Refused on every route |
| Income by entry date or completion date | OPEN, PB-Q13 | Supplied behaviour. Both are calculated |
| P4: agent fee in what we owe | OPEN, PB-D04 | Supplied behaviour. Evidence: F06, F08 to F13 |
| VAT inside the amount: rounding | OPEN, PB-Q08 | Each amount alone. See F35 |
| Rounding of percentage commission | OPEN, GAP-032 | Supplied behaviour |

## 5. Screen rules

UI-01 to UI-11: P03 is a calculation phase, so no new page was made (UI applicability SKIP). The changed messages were checked in the browser (`evidence/P03_screenshots`).
