# P10 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q38 | Which masters, entries, invoices, uncompleted work, advances, files, old identifiers, audit and document versions must migrate? Supply mapping and reconciliation acceptance totals. | Customer owner + Finance + FDE | PB-R10-03 |
| PB-Q46 | Replace current manual auth workflow with which invitation/recovery policy? Confirm multi-org staff login rule, role permissions, account suspension and support consent. | Customer owner + Admin + FDE | PB-R01-01;PB-R07-06;PB-R10-06 |
| PB-Q47 | Does a business with branches need shared masters/consolidated books or separate tenants? Can staff switch businesses? | Customer owner + FDE | PB-R10-01;PB-R10-06 |
| PB-Q48 | Are Basic and Full editions, trial, plans, seat limits, billing, suspension, renewal, tenant export and deletion required? Specify entitlement matrix. | Customer owner + Product owner | PB-R10-01 |
| PB-Q49 | Which of English, Arabic, Malayalam, Hindi are mandatory for back office, portal, website, invoices, receipts and statements? RTL, fonts and language preference rules? | Customer owner + Product owner | PB-R01-06;PB-R10-05 |
| PB-Q50 | One main website organization or independent tenant sites/domains? Are edits immediately public when published, or should drafts await approval? | Customer owner + Product owner | PB-R07-07;PB-R10-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
