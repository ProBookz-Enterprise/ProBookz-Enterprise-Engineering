# P02 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q21 | Do automatic rules apply at transaction date or save date? Can admins override with a reason? Should changing configuration recalculate historical entries? | Customer owner + Finance | PB-R02-06 |
| PB-Q22 | For1360.85/[source example value]/[source example value], how should below-minimum, duplicates, precision and fines crossing the next threshold behave? Is amount alone a safe centre identifier? | Customer owner + Finance | PB-R02-06 |
| PB-Q37 | Confirm opening date, source totals, balance sides, previous transactions, backdating policy, duplicate batches and authoritative signed ledger. | Customer owner + Finance | PB-R02-07 |
| PB-Q39 | Should correction restate historical statements or create a dated adjustment? Is two-person approval needed beyond admin reason>=10characters? | Customer owner + Finance | PB-R02-07 |
| PB-Q62 | Confirm many company relationships, service agent payable/receivable, referrer versus salaried staff, customer/PRO fee and role naming. | Customer owner + finance | PB-R02-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
