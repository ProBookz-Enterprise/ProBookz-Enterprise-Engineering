# P08 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q02 | Which accounts/statuses/dates feed each card and Net Position? Is the reproduced [source example value] expression the intended general rule? | Customer owner + Finance | PB-R08-05 |
| PB-Q03 | Why is ALL CUSTOMERS grand total [source example value] while statement closing is126687.85 with blank dates? Reconcile openings, transfers, statuses and populations. | Customer owner + Finance | PB-R08-05 |
| PB-Q04 | Why does current staff balance show5000.00 while GRAND TOTAL is0.00 and row effect/balance are dashes? What should ALL STAFF versus selected staff show? | Customer owner + Finance | PB-R08-05 |
| PB-Q09 | What should happen on invoice edits, credit notes, refunds or backdated rate changes? Freeze tax rate only or all issued amounts and identity fields? | Customer owner + Finance | PB-R03-05;PB-R08-03 |
| PB-Q10 | Are expenses tax inclusive, and must input VAT be captured/recovered separately? What invoice/receipt evidence is required? | Customer owner + Finance | PB-R05-06;PB-R08-03 |
| PB-Q28 | Count an entry and its originating invoice line once or twice? What approval/completion/rejection/membership dates establish eligibility? | Customer owner + Finance | PB-R08-06 |
| PB-Q29 | UI says changing rate recalculates all months from From date. Is that wanted after payout? Need effective-dated rates, adjustments or locked periods? | Customer owner + Finance | PB-R08-06 |
| PB-Q30 | Can recipients be non-login people? What account funds Pay? Partial payouts, approval, receipt, reversal and accrual-versus-cash expense timing? | Customer owner + Finance | PB-R08-06 |
| PB-Q31 | Are capital contributions, partner shares, profit distribution, owner loans and reimbursements needed beyond withdrawals? Define percentages and calculation base. | Customer owner + Finance | PB-R05-06;PB-R08-02 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
