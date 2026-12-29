# P04 · Sales, invoices and daily work

Deliver reconciled request-to-work-to-invoice flows.

Witness: Operations manager and finance reviewer. Boundary: No automatic messaging or external transactions.

Entry: Accepted P03, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P04.

## Planned workbook · NOT_RUN

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R04-01 | PB-V04-01 | Economically equivalent rows yield approved equal postings after normalization. One rejected row cannot disappear silently. | Route fixture matrix, saved traces and screen walkthrough |
| PB-R04-02 | PB-V04-02 | Scope and actor are correct; pending, completed, rejected and reopened cases follow the approved financial recognition rules. | Transition tests, role captures and reconciled P&L evidence |
| PB-R04-03 | PB-V04-03 | Near-limit, exact-limit and blocked states show approved outcome; overrides require role and reason. | Boundary tests and audit event |
| PB-R04-04 | PB-V04-04 | Concurrent creation yields unique numbers and approved result under retry; posted documents preserve original history. | Number series tests, print/PDF approval and duplicate-prevention proof |

## Evidence execution

Demonstrate Quick Entry, Bulk Entry and equivalent invoice/quote path or explain the lawful policy difference for non-equivalent facts. Hold closure for unexecuted required gates. Record expected and observed outputs, actual commands, tool/DB versions, time, exact tested code SHA, approved instructions SHA, status and durable sanitized evidence. Run prior affected journeys and finance boundary regression in the same candidate. Where UI changes, capture actual role, task, focus/error/empty handling, API/ledger parity and reference-drift diff review. Mark blocked scope and why.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R014; PB-R015; PB-R016; PB-R017; PB-R018; PB-R019; PB-R020; PB-R032; PB-R033; PB-R034; PB-R035; PB-R036; PB-R037; PB-R038; PB-R039; PB-R040; PB-R041; PB-R042; PB-R043; PB-R044; PB-R045; PB-R046; PB-R047; PB-R048; PB-R049; PB-R050; PB-R051; PB-R052; PB-R053; PB-R054; PB-R055; PB-R056; PB-R057; PB-R058; PB-R059; PB-R060; PB-R061. **Questions:** PB-Q07; PB-Q14; PB-Q15; PB-Q16; PB-Q17; PB-Q19; PB-Q57; PB-Q60; PB-Q61. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Additional planned acceptance (NOT_RUN)
| Requirement | Validation | Expected | Evidence | Result |
| --- | --- | --- | --- | --- |
| PB-R04-05 | PB-V04-05 | Synthetic 200-row workflow with valid, invalid and repeated rows: no silent loss or duplicate posting; operator corrects rejected rows and resumes; approved archive/reversal semantics; measure time without inventing SLA. | Before/after task timing, import logs, replay and actual screen | NOT_RUN |
| PB-R04-06 | PB-V04-06 | Unprivileged or stale approval denied, selected set only affected, finance final cannot bypass prerequisites, reopened/voided changes auditable; reports respect approved final gate. | Role matrix, audit, concurrency and report proof | NOT_RUN |
| PB-R04-07 | PB-V04-07 | Quote never posts; conversion repeat-safe; two work lines complete independently; invoice frozen tax snapshot; pending due date vs expiry displayed distinctly; no P&L inclusion contrary to approved policy. | Quote-to-work walkthrough, ledger oracle, print and boundary proof | NOT_RUN |

Run linked approved oracle cases and original fixtures; record actual input/expected/observed, command, DB/browser result and negative/replay path at exact tested SHA. Required unrun checks NOT_RUN/BLOCKED; no inferred pass. UI proof requires real task with API/DB and UI-01..UI-11 as applicable. Review diff for reference drift and invariant regression.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-03: Apply Set 02 07_Bulk_Entry_Productivity_Contract.md and Set 04 Productivity_Targets.csv; agree legacy baseline and targets, run comparable trials with operator, verify no loss/duplicate, record timings and witness. Unapproved targets block productivity acceptance.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
