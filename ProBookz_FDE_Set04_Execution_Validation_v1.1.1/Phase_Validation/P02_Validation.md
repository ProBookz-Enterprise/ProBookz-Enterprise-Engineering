# P02 · Master data and opening balances

Establish governed setup for customers, agents, staff, pricing and cash books.

Witness: Tenant owner and accountant. Boundary: No production opening balances without reconciliation approval.

Entry: Accepted P01, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P02.

## Planned workbook · NOT_RUN

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R02-01 | PB-V02-01 | Invalid or cross-tenant references rejected; agent changes preserve history and privileges protect commission fields. | Party CRUD, permission and history scenarios |
| PB-R02-02 | PB-V02-02 | Customer/agent/default decisions match approved examples; old posted lines preserve price and commission snapshots. | Pricing cases and saved line snapshots |
| PB-R02-03 | PB-V02-03 | Known balances reconcile once, repeated import does not create another opening entry, edit trail retained. | Opening control totals and audit |
| PB-R02-04 | PB-V02-04 | Role access correct; status and rate changes affect only policy-authorized records; empty or missing settings explicit. | Decision IDs, signed setting revisions and boundary tests |

## Evidence execution

Confirm rule precedence, dates and role-owned opening balances. Basic versus Full decisions are a dependency. Hold closure for unexecuted required gates. Record expected and observed outputs, actual commands, tool/DB versions, time, exact tested code SHA, approved instructions SHA, status and durable sanitized evidence. Run prior affected journeys and finance boundary regression in the same candidate. Where UI changes, capture actual role, task, focus/error/empty handling, API/ledger parity and reference-drift diff review. Mark blocked scope and why.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R021; PB-R022; PB-R023; PB-R024; PB-R025; PB-R026; PB-R027; PB-R028; PB-R029; PB-R030; PB-R031; PB-R092; PB-R093; PB-R094; PB-R135; PB-R136; PB-R137; PB-R138; PB-R139; PB-R140; PB-R141; PB-R142; PB-R143; PB-R144; PB-R145; PB-R146; PB-R147; PB-R148; PB-R149. **Questions:** PB-Q21; PB-Q22; PB-Q37; PB-Q39; PB-Q62. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Additional planned acceptance (NOT_RUN)
| Requirement | Validation | Expected | Evidence | Result |
| --- | --- | --- | --- | --- |
| PB-R02-05 | PB-V02-05 | Company/customer grouping and one-to-many PRO example maintain independent statements; archived party cannot be picked for new work but historical links remain; tenant crossing denied. | Master-data scenarios and role/API tests | NOT_RUN |
| PB-R02-06 | PB-V02-06 | Below/at/above threshold and overlapping/malformed rule samples produce approved outcome or reject with reason; prior posted results unaffected by later changes. | Rule decision table, effective version snapshots, boundary checks | NOT_RUN |
| PB-R02-07 | PB-V02-07 | Changed file/row invalidates preview, duplicate batch idempotent, partial failure leaves no effects, P&L excludes cutover entries, settings do not reprice issued invoices. | Preview/failure/replay evidence and independent book schedule | NOT_RUN |

Run linked approved oracle cases and original fixtures; record actual input/expected/observed, command, DB/browser result and negative/replay path at exact tested SHA. Required unrun checks NOT_RUN/BLOCKED; no inferred pass. UI proof requires real task with API/DB and UI-01..UI-11 as applicable. Review diff for reference drift and invariant regression.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
