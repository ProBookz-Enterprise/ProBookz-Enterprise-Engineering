# P07 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q40 | Does Renew create a new version and archive previous document/file automatically? Retain validity dates, download history and old expiry records? | Customer owner + Operations | PB-R07-02 |
| PB-Q41 | Confirm configurable document types, duplicate numbers, issue<=expiry, no-expiry meaning, required files, allowed formats and 4MB/2MB product limits. | Customer owner + Operations + FDE | PB-R07-01 |
| PB-Q42 | Which thresholds, timezone, recipients, language and channels? Are email/WhatsApp notifications automatic, manual or future scope? | Customer owner + Operations | PB-R07-04;PB-R09-05 |
| PB-Q43 | Need recipient acceptance/signature, return/delivery tracking, photos, location and immutable move history? Who can correct or delete a custody record? | Customer owner + Operations | PB-R07-05 |
| PB-Q44 | May one portal identity access customer accounts across tenants or only one tenant? How verify identity, delegate access and revoke one association? | Customer owner + Admin + FDE | PB-R07-06 |
| PB-Q45 | Define ticket replies, assignment/status/priority/closure, SLA, document acceptance/rejection/resubmission and notifications. | Customer owner + Operations | PB-R07-06 |
| PB-Q46 | Replace current manual auth workflow with which invitation/recovery policy? Confirm multi-org staff login rule, role permissions, account suspension and support consent. | Customer owner + Admin + FDE | PB-R01-01;PB-R07-06;PB-R10-06 |
| PB-Q50 | One main website organization or independent tenant sites/domains? Are edits immediately public when published, or should drafts await approval? | Customer owner + Product owner | PB-R07-07;PB-R10-05 |
| PB-Q51 | Is WhatsApp reply a deep link or API send? Need email, SMS, payment gateway, government portals or e-invoicing? Provide providers, contracts, sandbox/API specs and responsibility. | Customer owner + Product owner + FDE | PB-R07-07;PB-R12-05 |
| PB-Q59 | Is the provider/service directory already in commercial scope or a later enhancement? Agree public/tenant visibility, contributor and contact workflow; paid listings and transactions excluded unless separately approved. | Customer owner + Sahir | PB-R07-08 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
