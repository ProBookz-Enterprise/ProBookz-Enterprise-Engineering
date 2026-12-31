# P03 finance cases, explained

**Not signed. Every case below has the approval status PENDING.** Nobody from finance has checked them (ST-04, GAP-085). "Match" means only that the app gives the result that we expected from the rule. It does not mean that the rule is right.

This page can be read without the source code. All data is made up. The same cases with formulas and columns for Yes or No are in `evidence/P03_checks/finance_cases/P03_FINANCE_CASES.xlsx`.

- **Expected** was calculated by a separate script, not by the app. **Actual** is what the reports of the app show. The cases were run again on the source of the P04 follow-up (Git tree `c2e02efb8e8de141a55d8dc4dd91e6620c929f92`).
- "Our bank" starts at 0.00. A minus means that money went out. Customer minus means that we hold an advance.
- Profit = service charge - discount + commission - agent fee. VAT is not profit.

## F01: Our bank pays the fee, sale on credit

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, our bank pays the government fee.

**Rule used:** Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,100.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 100.00 |
| Actual | 1,100.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 100.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F02: Our bank pays, customer pays all

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee.
2. The customer pays us 1,105.00.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 105.00 | 0.00 | 0.00 | 5.00 | 100.00 |
| Actual | 0.00 | 105.00 | 0.00 | 0.00 | 5.00 | 100.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F03: Customer pays in advance, then part of it is used

**What happens**

1. The customer pays us 500.00.
2. Bulk entry: government fee 200.00, service charge 50.00, no VAT, our bank pays the government fee.

**Rule used:** Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | -250.00 | 300.00 | 0.00 | 0.00 | 0.00 | 50.00 |
| Actual | -250.00 | 300.00 | 0.00 | 0.00 | 0.00 | 50.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F04: Part payment

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, discount 10.00, VAT 5% on top, our bank pays the government fee.
2. The customer pays us 600.00.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 494.50 | -400.00 | 0.00 | 0.00 | 4.50 | 90.00 |
| Actual | 494.50 | -400.00 | 0.00 | 0.00 | 4.50 | 90.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F05: Customer's own card pays the fee, with VAT

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, discount 10.00, VAT 5% on top, the customer's own card pays the government fee.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 94.50 | 0.00 | 0.00 | 0.00 | 4.50 | 90.00 |
| Actual | 94.50 | 0.00 | 0.00 | 0.00 | 4.50 | 90.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F06: Customer's card, agent gives commission and takes a fee

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the customer's own card pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 100.00 | 0.00 | 0.00 | 25.00 | 0.00 | 125.00 |
| Actual | 100.00 | 0.00 | 0.00 | 25.00 | 0.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F07: Our bank, commission given back by the agent

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, our bank pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00.
2. The agent pays us 25.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,100.00 | -975.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Actual | 1,100.00 | -975.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F08: Agent's card, commission deducted, then settled

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, commission 30.00 (taken off what we owe the agent), agent fee 5.00.
2. The customer pays us 1,100.00.
3. We pay the agent 975.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Actual | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F09: Agent's card, commission returned later, then settled both ways

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, commission 30.00 (the agent returns it later), agent fee 5.00.
2. The customer pays us 1,100.00.
3. We pay the agent 1,005.00.
4. The agent pays us 30.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Actual | 0.00 | 125.00 | 0.00 | 0.00 | 0.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F10: Agent's card, no agent fee

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, commission 30.00 (taken off what we owe the agent).

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,100.00 | 0.00 | 970.00 | 0.00 | 0.00 | 130.00 |
| Actual | 1,100.00 | 0.00 | 970.00 | 0.00 | 0.00 | 130.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F11: Agent's card, only an agent fee

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, agent fee 5.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,100.00 | 0.00 | 1,005.00 | 0.00 | 0.00 | 95.00 |
| Actual | 1,100.00 | 0.00 | 1,005.00 | 0.00 | 0.00 | 95.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F12: Fee only: no charge and no commission

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 0.00, no VAT, our bank pays the government fee.

**Rule used:** Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F13: Fee only on the agent's card, commission is all we earn

**What happens**

1. Bulk entry: government fee 76.14, service charge 0.00, no VAT, the agent's card pays the government fee, commission 60.00 (taken off what we owe the agent), agent fee 5.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 76.14 | 0.00 | 21.14 | 0.00 | 0.00 | 55.00 |
| Actual | 76.14 | 0.00 | 21.14 | 0.00 | 0.00 | 55.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F14: Service only: no government fee

**What happens**

1. Bulk entry: government fee 0.00, service charge 50.00, VAT 5% on top.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 52.50 | 0.00 | 0.00 | 0.00 | 2.50 | 50.00 |
| Actual | 52.50 | 0.00 | 0.00 | 0.00 | 2.50 | 50.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F15: Quick entry, charge typed with VAT inside

**What happens**

1. Quick entry: government fee 1,000.00, service charge 105.00, discount 10.50, VAT 5% already inside the typed charge and discount, our bank pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,094.50 | -1,000.00 | 0.00 | 25.00 | 4.50 | 115.00 |
| Actual | 1,094.50 | -1,000.00 | 0.00 | 25.00 | 4.50 | 115.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q08). **Approval:** PENDING

## F16: Quick entry, charge 10.00 with VAT inside (rounding)

**What happens**

1. Quick entry: government fee 0.00, service charge 10.00, VAT 5% already inside the typed charge and discount.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 10.00 | 0.00 | 0.00 | 0.00 | 0.48 | 9.52 |
| Actual | 10.00 | 0.00 | 0.00 | 0.00 | 0.48 | 9.52 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q08). **Approval:** PENDING

## F17: Fils: 33.33 with VAT

**What happens**

1. Bulk entry: government fee 0.01, service charge 33.33, VAT 5% on top, our bank pays the government fee.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 35.01 | -0.01 | 0.00 | 0.00 | 1.67 | 33.33 |
| Actual | 35.01 | -0.01 | 0.00 | 0.00 | 1.67 | 33.33 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q08). **Approval:** PENDING

## F18: Exact half fils: VAT on 0.10 is 0.005

**What happens**

1. Bulk entry: government fee 0.00, service charge 0.10, VAT 5% on top.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.11 | 0.00 | 0.00 | 0.00 | 0.01 | 0.10 |
| Actual | 0.11 | 0.00 | 0.00 | 0.00 | 0.01 | 0.10 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q08). **Approval:** PENDING

## F19: Largest usual amounts

**What happens**

1. Bulk entry: government fee 999,999.99, service charge 123,456.78, VAT 5% on top, the agent's card pays the government fee, commission 54,321.09 (the agent returns it later), agent fee 1,234.56.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,129,629.61 | 0.00 | 1,001,234.55 | 54,321.09 | 6,172.84 | 176,543.31 |
| Actual | 1,129,629.61 | 0.00 | 1,001,234.55 | 54,321.09 | 6,172.84 | 176,543.31 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F20: Correction: charge and fee were typed wrong

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, our bank pays the government fee.
2. The entry is corrected: government fee 900.00, service charge 150.00.

**Rule used:** A correction replaces the old amounts. A deleted entry or a cancelled invoice counts for nothing, and the log keeps it. No reversal document is made.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,050.00 | -900.00 | 0.00 | 0.00 | 0.00 | 150.00 |
| Actual | 1,050.00 | -900.00 | 0.00 | 0.00 | 0.00 | 150.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-Q20, GAP-081). **Approval:** PENDING

## F21: Correction: agent and commission added later

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, our bank pays the government fee.
2. The entry is corrected: commission 30.00, agent fee 5.00.

**Rule used:** The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,100.00 | -1,000.00 | 0.00 | 25.00 | 0.00 | 125.00 |
| Actual | 1,100.00 | -1,000.00 | 0.00 | 25.00 | 0.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F22: Rejected

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, the agent's card pays the government fee, commission 30.00 (taken off what we owe the agent), agent fee 5.00.
2. Entry is rejected.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. A rejected entry counts for nothing, for every date. Money already received stays as an advance of the customer.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q13, PB-Q20, GAP-082). **Approval:** PENDING

## F23: Rejected and restored

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00.
2. Entry is rejected.
3. Entry is restored.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. A rejected entry counts for nothing, for every date. Money already received stays as an advance of the customer.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 |
| Actual | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q13, PB-Q20, GAP-082). **Approval:** PENDING

## F24: Entry deleted, another one stays

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, our bank pays the government fee.
2. Bulk entry: government fee 1,000.00, service charge 70.00, no VAT, our bank pays the government fee.
3. Entry number 1 is deleted.

**Rule used:** A correction replaces the old amounts. A deleted entry or a cancelled invoice counts for nothing, and the log keeps it. No reversal document is made.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,070.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 70.00 |
| Actual | 1,070.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 70.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-Q20, GAP-081). **Approval:** PENDING

## F25: Invoice cancelled, another one stays

**What happens**

1. Invoice: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee.
2. Invoice: government fee 1,000.00, service charge 70.00, VAT 5% on top, our bank pays the government fee.
3. Invoice number 1 is cancelled.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. A correction replaces the old amounts. A deleted entry or a cancelled invoice counts for nothing, and the log keeps it. No reversal document is made.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,073.50 | -1,000.00 | 0.00 | 0.00 | 3.50 | 70.00 |
| Actual | 1,073.50 | -1,000.00 | 0.00 | 0.00 | 3.50 | 70.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-Q20, GAP-081). **Approval:** PENDING

## F26: Rejected after the customer paid: the money stays as an advance

**What happens**

1. Invoice: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee.
2. The customer pays us 1,105.00.
3. Entry is rejected.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. A rejected entry counts for nothing, for every date. Money already received stays as an advance of the customer.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | -1,105.00 | 1,105.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | -1,105.00 | 1,105.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q13, PB-Q20, GAP-082). **Approval:** PENDING

## F27: Invoice work not finished: no income yet

**What happens**

1. Invoice: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00, work not finished.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. The invoice counts for customer, bank, agent and VAT from its date. The profit counts only when the work is finished.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 0.00 |
| Actual | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-Q13). **Approval:** PENDING

## F28: Invoice work finished later

**What happens**

1. Invoice: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee, commission 30.00 (the agent owes it to us), agent fee 5.00, work not finished.
2. The work of entry is finished.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. The invoice counts for customer, bank, agent and VAT from its date. The profit counts only when the work is finished.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 |
| Actual | 1,105.00 | -1,000.00 | 0.00 | 25.00 | 5.00 | 125.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-Q13). **Approval:** PENDING

## F29: Discount as large as the charge

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, discount 100.00, VAT 5% on top, our bank pays the government fee.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer's own card not.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 1,000.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q06). **Approval:** PENDING

## F30: Discount above the charge, without VAT

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 50.00, discount 100.00, no VAT, our bank pays the government fee.

**Rule used:** Without VAT, a discount above the charge is saved as a loss.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 950.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | -50.00 |
| Actual | 950.00 | -1,000.00 | 0.00 | 0.00 | 0.00 | -50.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-D05, PB-D08). **Approval:** PENDING

## F31: All four ways to pay on one customer

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, our bank pays the government fee.
2. Bulk entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, the customer's own card pays the government fee.
3. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, commission 30.00 (taken off what we owe the agent), agent fee 5.00.
4. Quick entry: government fee 1,000.00, service charge 100.00, VAT 5% on top, the agent's card pays the government fee, commission 30.00 (taken off what we owe the agent), agent fee 5.00.
5. The customer pays us 2,000.00.
6. We pay the agent 1,000.00.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 1,415.00 | 0.00 | 950.00 | 0.00 | 15.00 | 450.00 |
| Actual | 1,415.00 | 0.00 | 950.00 | 0.00 | 15.00 | 450.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Customer owner and finance (PB-D04, PB-Q06). **Approval:** PENDING

## F32: Discount above the charge, with VAT (negative tax)

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 50.00, discount 100.00, VAT 5% on top, our bank pays the government fee.

**Rule used:** Refused. This is a technical safety measure, not an approved tax rule.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The app refuses it and says: "Row 1: VAT would be negative, because the discount is more than the service charge. The rule for this case is not decided yet, so it can't be saved with VAT."

**Who decides:** Finance (PB-D05, PB-D08, GAP-002). **Approval:** PENDING

## F33: Agent's card without an agent

**What happens**

1. Bulk entry: government fee 1,000.00, service charge 100.00, no VAT, the agent's card pays the government fee, no agent chosen.

**Rule used:** Refused, because nobody would owe the money.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The app refuses it and says: "Row 1: Agent card is an agent's card. Choose the agent, so that the amount we owe is saved."

**Who decides:** Finance (GAP-075). **Approval:** PENDING

## F34: Negative fee

**What happens**

1. Bulk entry: government fee -10.00, service charge 100.00, no VAT, our bank pays the government fee.

**Rule used:** Refused. An entry is taken back by rejecting or deleting it.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Actual | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The app refuses it and says: "Row 1: The government fee can't be negative. To take an entry back, reject or delete it."

**Who decides:** Finance (PB-Q20). **Approval:** PENDING

## F35: 100 charge and 10 discount, both typed with VAT inside

**What happens**

1. Quick entry: government fee 0.00, service charge 100.00, discount 10.00, VAT 5% already inside the typed charge and discount.

**Rule used:** VAT 5% on service charge less discount, not on the government fee. Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one.

| | Customer owes us | Our bank | We owe the agent | The agent owes us | VAT | Profit |
| --- | --- | --- | --- | --- | --- | --- |
| Expected | 90.01 | 0.00 | 0.00 | 0.00 | 4.29 | 85.72 |
| Actual | 90.01 | 0.00 | 0.00 | 0.00 | 4.29 | 85.72 |
| Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

**Who decides:** Finance (PB-Q08). **Approval:** PENDING

## One invoice on different report days

One invoice with VAT 5% and four lines: line 1 fee 200.00 and charge 100.00, finished on day 2; line 2 fee 300.00 and charge 50.00, finished on day 30; line 3 charge 80.00, not finished; line 4 fee 400.00 and charge 70.00, finished on day 1 and rejected later. The customer pays 400.00 on day 10.

| Report day | | Customer owes us | Our bank | Profit of finished work | Profit of open work | Billed, not finished | Of it already paid |
| --- | --- | --- | --- | --- | --- | --- | --- |
| day 1 after the invoice | Expected | 741.50 | -500.00 | 0.00 | 230.00 | 741.50 | 0.00 |
| | Actual | 741.50 | -500.00 | 0.00 | 230.00 | 741.50 | 0.00 |
| | Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| day 5 after the invoice | Expected | 741.50 | -500.00 | 100.00 | 130.00 | 436.50 | 0.00 |
| | Actual | 741.50 | -500.00 | 100.00 | 130.00 | 436.50 | 0.00 |
| | Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| day 20 after the invoice | Expected | 341.50 | -100.00 | 100.00 | 130.00 | 436.50 | 95.00 |
| | Actual | 341.50 | -100.00 | 100.00 | 130.00 | 436.50 | 95.00 |
| | Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| day 40 after the invoice | Expected | 341.50 | -100.00 | 150.00 | 80.00 | 84.00 | 0.00 |
| | Actual | 341.50 | -100.00 | 150.00 | 80.00 | 84.00 | 0.00 |
| | Difference | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

The rejected line counts on no day, also not on the days before it was rejected. **These are provisional analytical views**, worked out from the entries as they are today. They are not certified historical accounts.

**Who decides:** Customer owner and finance (PB-Q13, PB-Q20, GAP-082). **Approval:** PENDING
