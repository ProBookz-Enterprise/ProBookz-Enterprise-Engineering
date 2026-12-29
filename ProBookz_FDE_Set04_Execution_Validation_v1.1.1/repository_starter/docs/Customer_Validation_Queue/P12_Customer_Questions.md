# P12 customer validation queue

Answer in authoritative queue once; all OPEN. Original PB-D applicable.
| ID | Question | Owner | Requirements |
| --- | --- | --- | --- |
| PB-Q51 | Is WhatsApp reply a deep link or API send? Need email, SMS, payment gateway, government portals or e-invoicing? Provide providers, contracts, sandbox/API specs and responsibility. | Customer owner + Product owner + FDE | PB-R07-07;PB-R12-05 |
| PB-Q52 | Specify backup scope including attachments, frequency, retention, location, encryption, restore ownership, RPO/RTO and restore-test acceptance. | Customer owner + FDE | PB-R12-03 |
| PB-Q56 | Confirm source code, repository, cloud, domains, credentials, licenses, documentation and support handover using the signed agreement. | Customer owner + Ziyabo | PB-R00-04;PB-R12-05 |
| PB-Q58 | Which preservation candidates and recommendations are mandatory initial scope? Who signs financial examples, states, permissions, migration and release acceptance? | Customer owner + Ziyabo + FDE | PB-R00-05;PB-R12-05 |


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-05: Execute Set 04 07_Customer_Witnessed_UAT_and_Pilot.md and Customer_Witnessed_UAT.csv. P12 requires production-like pilot, migration/restore proof, training and separate customer, finance, technical and release sign-offs. Record exact SHA, fixture, expected/observed, witness, gaps and decision. No live authorization inferred.

- ST-02/ST-03/ST-04: Reconcile all required screen references, approved productivity targets and representative data/oracle evidence cumulatively; retest affected gaps.
