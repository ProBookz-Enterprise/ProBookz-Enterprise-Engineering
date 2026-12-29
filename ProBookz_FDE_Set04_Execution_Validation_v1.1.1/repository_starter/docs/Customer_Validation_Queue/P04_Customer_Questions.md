# P04 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q07 | What does the Excel row Amount 0/AgentFee3625 represent, and what are expected customer, agent, cashbook, P&L balances after posting? | Customer owner + Finance | PB-R03-05;PB-R04-05 |
| PB-Q14 | What is the approved state machine for pending/completed/rejected/cancelled/reopened/partially completed work and expiry renewals? | Customer owner + Finance | PB-R04-07 |
| PB-Q15 | Are visa/service packages required with dependent stages, documents, multiple visits and one or several invoices? Define templates and partial cancellation. | Customer owner + Operations | PB-R04-07 |
| PB-Q16 | What are TXN, BILL, INV, QUO, PAY, TKT identities and legal purposes? Define tenant/year/prefix, cutover, reserved/gaps/cancellation and concurrent save behaviour. | Customer owner + Finance | PB-R04-06;PB-R04-07 |
| PB-Q17 | Who may submit, approve, reject, final approve, unlock, delete and reverse? Can one person approve own entries? Which actions need reasons? | Customer owner + Finance + Admin | PB-R04-06 |
| PB-Q19 | Does Approve All act on one page, all loaded rows or every matching row across pages/server? What happens with blank dates or concurrent edits? | Customer owner + Finance | PB-R04-05;PB-R04-06 |
| PB-Q57 | Approve catalog cleanup, ranking definition, money wrapping fix, report date format and wide-table navigation improvements. | Customer owner + Operations + FDE | PB-R01-05;PB-R04-05 |
| PB-Q60 | How do service application due dates, service expiry, document expiry and completion differ; who may change them and what alerts apply? | Operations owner | PB-R04-07 |
| PB-Q61 | Confirm ~200 daily rows, real batch sizes, required speed, Google Sheets process, paste/Excel templates, failed row handling and number of concurrent operators. | Operations owner + finance | PB-R04-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-03: Apply Set 02 07_Bulk_Entry_Productivity_Contract.md and Set 04 Productivity_Targets.csv; agree legacy baseline and targets, run comparable trials with operator, verify no loss/duplicate, record timings and witness. Unapproved targets block productivity acceptance.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
