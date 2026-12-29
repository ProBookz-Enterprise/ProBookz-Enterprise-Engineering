# P12 · Cloud deployment and controlled pilot

Pilot a verified tenant and transfer evidence and support ownership.

Witness: Customer owner, operations lead and finance reviewer. Boundary: Separate authorization required for production and customer data.

Entry: Accepted P11, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P12.

## Ordered work

1. **P12-W01 · PB-R12-01 / PB-V12-01 — Deploy candidate to approved environment.** Pin artifacts, migrations, secrets and storage; configure health and monitoring, and retain recovery paths. Retain deployment/reference IDs and environment proof.
2. **P12-W02 · PB-R12-02 / PB-V12-02 — Run controlled pilot and financial close.** Demonstrate normal workflow, financial reconciliations, entitlements, exceptions and support handoff with approved data scope. Retain pilot evidence, support roster and signed finance control totals.
3. **P12-W03 · PB-R12-03 / PB-V12-03 — Rehearse operational recovery.** Validate restore, monitoring, incident escalation and cutover reversal responsibilities. Retain recovery clocks, restorable artifact inventory and witnessed proof.
4. **P12-W04 · PB-R12-04 / PB-V12-04 — Record release decision and handover.** Separate technical sign-off, migration cutover, external data permission and customer go-live. Publish scope and known limits. Retain release manifest, approval chain and handover record.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R12-01 | PB-V12-01 | Isolated cloud rehearsal proves expected runtime, private data handling and approved rollback. | Deployment/reference IDs and environment proof |
| PB-R12-02 | PB-V12-02 | Owner/finance acceptance recorded per journey and report. Differences have explicit disposition; no implied full launch. | Pilot evidence, support roster and signed finance control totals |
| PB-R12-03 | PB-V12-03 | Restore reconciles database and selected document evidence within approved thresholds. | Recovery clocks, restorable artifact inventory and witnessed proof |
| PB-R12-04 | PB-V12-04 | All mandatory approvals pin exact runtime artifact and instructions. Future features remain separately governed. | Release manifest, approval chain and handover record |

## Cumulative demonstration

Prove signed pilot inputs, financial control totals, recoverability and handover with exact artifact. Seek separate release/cutover approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R150; PB-R170; PB-R171; PB-R172; PB-R173; PB-R174; PB-R175; PB-R176. **Questions:** PB-Q51; PB-Q52; PB-Q56; PB-Q58. **UI applicability:** QUALIFY actual integrated journeys, no new design scope. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P12-W05 · PB-R12-05 / PB-V12-05 — Customer transition, pilot and handover qualification** (CORE)

- Implementation: Agree scope and supported modules, migration count/balance/attachment evidence, user training and transition scripts, rollback, access transfer, documentation and cost/ownership boundaries. Hosting Azure preference; separate approval for real data, production and later integration.
- Acceptance: Customer and finance sign agreed scenario matrix and cutover evidence; independent unexplained variance blocks affected scope, no inferred production release; support and known limitations handed over.
- Evidence: Pilot signoffs, training and cutover record, recovery and ownership checklist


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-05: Execute Set 04 07_Customer_Witnessed_UAT_and_Pilot.md and Customer_Witnessed_UAT.csv. P12 requires production-like pilot, migration/restore proof, training and separate customer, finance, technical and release sign-offs. Record exact SHA, fixture, expected/observed, witness, gaps and decision. No live authorization inferred.

- ST-02/ST-03/ST-04: Reconcile all required screen references, approved productivity targets and representative data/oracle evidence cumulatively; retest affected gaps.
