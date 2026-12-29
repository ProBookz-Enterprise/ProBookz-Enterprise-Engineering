# P03 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q01 | For each customer, agent payable, agent receivable, staff, cash/debit, credit card, loan and owner account, what does a positive/negative balance mean? Provide debit/credit examples. | Customer owner + Finance | PB-R03-05 |
| PB-Q05 | Define customer net charge and each ledger movement for Amount, discount, service charge, agent commission, agent fee and VAT, including nonzero values together. | Customer owner + Finance | PB-R03-05 |
| PB-Q06 | Provide worked cases for business cash, debit, credit, customer-owned card and Service Agent Card, including fees/commission/discount and actual payment path. | Customer owner + Finance | PB-R03-05 |
| PB-Q07 | What does the Excel row Amount 0/AgentFee3625 represent, and what are expected customer, agent, cashbook, P&L balances after posting? | Customer owner + Finance | PB-R03-05;PB-R04-05 |
| PB-Q08 | Are entered service fees tax exclusive or inclusive? How are discounts, quantity, line/document rounding, government fees, exemptions and 0% handled? | Customer owner + Finance | PB-R03-05 |
| PB-Q09 | What should happen on invoice edits, credit notes, refunds or backdated rate changes? Freeze tax rate only or all issued amounts and identity fields? | Customer owner + Finance | PB-R03-05;PB-R08-03 |
| PB-Q11 | Credit is described as invoiced after work, yet invoice agent/date/completion assigned later. Which sequence is intended? Is unpaid pending work an advance? | Customer owner + Finance | PB-R03-06 |
| PB-Q13 | Which service fee, government principal, agent commission, discount, fee and VAT components enter P&L on completion versus receipt or settlement? | Customer owner + Finance | PB-R03-06 |
| PB-Q18 | Do unapproved/ordinary-approved entries post to cash, statements, agent balances, VAT or only after final approval? Which reports obey the optional gate? | Customer owner + Finance | PB-R03-06 |
| PB-Q20 | After unlock, which fields can change and what reapproval/reversal/audit occurs? What do transaction, payment, expense and uploaded-file trash actions delete? | Customer owner + Finance | PB-R03-04 |
| PB-Q23 | Provide nonzero examples for upfront-deducted and separately-returned commission with agent fee, discount and business versus agent card funding. | Customer owner + Finance | PB-R03-05;PB-R05-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
