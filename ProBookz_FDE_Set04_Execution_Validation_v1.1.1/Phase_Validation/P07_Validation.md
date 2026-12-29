# P07 · Customer and document operations

Keep customer documents, statements and expiry operations secure and usable.

Witness: Operations manager and data owner. Boundary: No public data export or automatic messaging by default.

Entry: Accepted P06, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P07.

## Planned workbook · NOT_RUN

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R07-01 | PB-V07-01 | Scope, expiry and journey survive restart without cross-tenant disclosure. | Authorized two-tenant exercise and metadata inventory |
| PB-R07-02 | PB-V07-02 | Denied scope and unsafe type blocked; authorized viewing and storage backup are demonstrated. | File lifecycle and storage restore evidence |
| PB-R07-03 | PB-V07-03 | Only authorized data served, revoke and expiry work, calculations tie to agreed report date. | Role/task captures and scoped statement sample |
| PB-R07-04 | PB-V07-04 | Correct timezone and status on boundary dates; action cannot imply document renewal occurred. | Clock fixtures and reviewer task walkthrough |

## Evidence execution

Exercise authorized access, same-record different tenant, revoke/expiry and attach/restore. Screens and app files need scope proof. Hold closure for unexecuted required gates. Record expected and observed outputs, actual commands, tool/DB versions, time, exact tested code SHA, approved instructions SHA, status and durable sanitized evidence. Run prior affected journeys and finance boundary regression in the same candidate. Where UI changes, capture actual role, task, focus/error/empty handling, API/ledger parity and reference-drift diff review. Mark blocked scope and why.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R006; PB-R080; PB-R081; PB-R082; PB-R083; PB-R084; PB-R107; PB-R108; PB-R109; PB-R110; PB-R111; PB-R112; PB-R113; PB-R114; PB-R115; PB-R116; PB-R117; PB-R118; PB-R119; PB-R120; PB-R121; PB-R122; PB-R123; PB-R124; PB-R125; PB-R126; PB-R127; PB-R128; PB-R129; PB-R130; PB-R131; PB-R174. **Questions:** PB-Q40; PB-Q41; PB-Q42; PB-Q43; PB-Q44; PB-Q45; PB-Q46; PB-Q50; PB-Q51; PB-Q59. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Additional planned acceptance (NOT_RUN)
| Requirement | Validation | Expected | Evidence | Result |
| --- | --- | --- | --- | --- |
| PB-R07-05 | PB-V07-05 | Two custody changes and return reconstruct who held original when; unauthorized movement and double return denied; expiry/attachment status independent. | Custody scenario, audit trail, permission tests | NOT_RUN |
| PB-R07-06 | PB-V07-06 | A linked user sees only explicitly granted accounts; revoking one does not affect other grants; ticket and file access negative tests, approved lifecycle and retention. | Portal scope decision PB-Q44/45/46, browser, API and file proof | NOT_RUN |
| PB-R07-07 | PB-V07-07 | Authorized enqueue and status audit, abuse and cross-tenant rejection, export scoped; manual link does not imply message sent; no false notification state. | Scope and routing approval PB-Q50/51, runtime intake tests | NOT_RUN |
| PB-R07-08 | PB-V07-08 | Owner confirms whether existing or new, approved list/search and contact workflow, tenant/public boundary and moderation; no fabricated provider listings or payments. | PB-Q59 decision and user walkthrough if approved | NOT_RUN |

Run linked approved oracle cases and original fixtures; record actual input/expected/observed, command, DB/browser result and negative/replay path at exact tested SHA. Required unrun checks NOT_RUN/BLOCKED; no inferred pass. UI proof requires real task with API/DB and UI-01..UI-11 as applicable. Review diff for reference drift and invariant regression.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
