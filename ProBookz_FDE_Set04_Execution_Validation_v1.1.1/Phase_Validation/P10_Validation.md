# P10 · Subscription operations and migration rehearsal

Prove safe onboarding and credible source-to-target migration.

Witness: Data owner, SaaS operator and finance reviewer. Boundary: No direct production source modifications or real cutover.

Entry: Accepted P09, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P10.

## Planned workbook · NOT_RUN

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R10-01 | PB-V10-01 | Plan boundary enforced server-side, tenant data preserved through plan state changes. | Onboarding and entitlement matrix, audit history |
| PB-R10-02 | PB-V10-02 | Abort on mismatched source totals or duplicate logical imports. Preserve source and opening/historical record evidence. | Mapping, import batch, reject and source-count proof |
| PB-R10-03 | PB-V10-03 | Origin counts, dates, key mappings and ledger totals agree in rehearsal; unresolved live material remains an explicit cutover blocker. | Approved source reachability, migration mapping and reconciliation report |
| PB-R10-04 | PB-V10-04 | Document loss, duplicated rows or unresolved balances block cutover. Document RPO/RTO and handover in tested scope. | Restore exercise and cutover gate record |

## Evidence execution

Run independent offline/SaaS import rehearsal. Distinguish missing live source qualification and record attachment handling. Hold closure for unexecuted required gates. Record expected and observed outputs, actual commands, tool/DB versions, time, exact tested code SHA, approved instructions SHA, status and durable sanitized evidence. Run prior affected journeys and finance boundary regression in the same candidate. Where UI changes, capture actual role, task, focus/error/empty handling, API/ledger parity and reference-drift diff review. Mark blocked scope and why.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R143; PB-R144; PB-R145; PB-R146; PB-R147; PB-R148; PB-R149; PB-R150; PB-R151; PB-R152; PB-R153; PB-R154; PB-R155; PB-R157; PB-R158; PB-R159; PB-R160; PB-R161; PB-R162; PB-R163; PB-R164; PB-R165; PB-R166; PB-R176. **Questions:** PB-Q38; PB-Q46; PB-Q47; PB-Q48; PB-Q49; PB-Q50. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Additional planned acceptance (NOT_RUN)
| Requirement | Validation | Expected | Evidence | Result |
| --- | --- | --- | --- | --- |
| PB-R10-05 | PB-V10-05 | Draft preview cannot leak private tenant data, correct tenant/routing, EN/AR with RTL and truthful status; publish permission and rollback verified in sandbox only. | PB-Q49/50 scope decision, publisher negative and rollback tests | NOT_RUN |
| PB-R10-06 | PB-V10-06 | Feedback only accessible to approved support role, read-only by default, wrong-scope denied; organization activation and plan suspension preserve records. | PB-Q47/48/46 decisions, support audit and cross-tenant tests | NOT_RUN |

Run linked approved oracle cases and original fixtures; record actual input/expected/observed, command, DB/browser result and negative/replay path at exact tested SHA. Required unrun checks NOT_RUN/BLOCKED; no inferred pass. UI proof requires real task with API/DB and UI-01..UI-11 as applicable. Review diff for reference drift and invariant regression.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
