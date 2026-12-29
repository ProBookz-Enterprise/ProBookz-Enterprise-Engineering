# P05 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q10 | Are expenses tax inclusive, and must input VAT be captured/recovered separately? What invoice/receipt evidence is required? | Customer owner + Finance | PB-R05-06;PB-R08-03 |
| PB-Q12 | How do advances link to invoices and partial lines? Support partial receipts, overpayment, refund, unallocated credit and staff custody? | Customer owner + Finance | PB-R05-01 |
| PB-Q23 | Provide nonzero examples for upfront-deducted and separately-returned commission with agent fee, discount and business versus agent card funding. | Customer owner + Finance | PB-R03-05;PB-R05-05 |
| PB-Q24 | How does a transfer distinguish paying agent payable from collecting commission receivable? Allocate oldest/specific work, partial payment and advance application? | Customer owner + Finance | PB-R05-05 |
| PB-Q25 | Age from entry date, completion or invoice? Calendar/business days? How flag due today, partially settled, overpaid or no-fixed-term accounts? | Customer owner + Finance | PB-R05-05 |
| PB-Q27 | Which account-type pairs are permitted? Same-account, zero/negative values, insufficient balances, currency and paired atomic posting rules? | Customer owner + Finance | PB-R05-05 |
| PB-Q31 | Are capital contributions, partner shares, profit distribution, owner loans and reimbursements needed beyond withdrawals? Define percentages and calculation base. | Customer owner + Finance | PB-R05-06;PB-R08-02 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
