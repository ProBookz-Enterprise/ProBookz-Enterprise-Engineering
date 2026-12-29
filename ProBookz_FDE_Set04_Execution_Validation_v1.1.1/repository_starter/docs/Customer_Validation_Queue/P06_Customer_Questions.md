# P06 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q26 | Should negative Amount Owed be labelled prepaid/refund credit? Is limit 0 unknown or valid? Define purchases, repayments, fees, refunds and over-limit controls. | Customer owner + Finance | PB-R06-02 |
| PB-Q33 | Define loan types, principal, interest, instalments, charges, repayment account, opening liability and reports. | Customer owner + Finance | PB-R06-04 |
| PB-Q34 | What variance sign and as-of date apply to assets versus card debt and agent balances? What evidence must accompany verified balance? | Customer owner + Finance | PB-R06-05 |
| PB-Q35 | How can agent/cashbook balance change without corresponding customer/agent statement movement? Which report includes adjustment and why excluded P&L? | Customer owner + Finance | PB-R06-05 |
| PB-Q36 | Who raises/approves/opposes adjustment? Can creator approve? How reverse, link originals, handle closed periods and prevent double posting? | Customer owner + Finance | PB-R06-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
