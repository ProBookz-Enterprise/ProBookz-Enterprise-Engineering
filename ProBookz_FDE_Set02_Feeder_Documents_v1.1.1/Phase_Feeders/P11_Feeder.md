# P11 · Security, performance and integrated regression

Prove a release candidate can operate safely and reproduce finance results.

Witness: Independent reviewer and technical lead. Boundary: No go-live based on test counts alone.

Entry: Accepted P10, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P11.

## Ordered work

1. **P11-W01 · PB-R11-01 / PB-V11-01 — Qualify dependencies and trust boundaries.** Inventory resolved dependencies and image artifacts where applicable, run defensive scans and exercise approved access controls. Retain dependency evidence, threat-control matrix and owner dispositions.
2. **P11-W02 · PB-R11-02 / PB-V11-02 — Run integrated source-linked validation.** Execute sales-to-settlement-to-report workflow across two tenants and Basic/Full using approved finance fixtures. Retain cI/check logs, Repomix coverage and signed acceptance matrix.
3. **P11-W03 · PB-R11-03 / PB-V11-03 — Measure operational capacity.** Use approved realistic data volumes and concurrent users; observe p95, errors, posting correctness, recovery and report response. Retain load environment, metrics, query observations and restore timing.
4. **P11-W04 · PB-R11-04 / PB-V11-04 — Reconcile final blockers and gaps.** Consolidate critical defects, accepted nonblocking limitations, customer validation questions and remaining deployment dependencies. Retain gap reconciliation, issue ownership and review outcome.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R11-01 | PB-V11-01 | High/critical applicable unresolved exposure or cross-tenant evidence blocks release; exact candidate and scan metadata captured. | Dependency evidence, threat-control matrix and owner dispositions |
| PB-R11-02 | PB-V11-02 | All mandatory scenario results trace to exact tested source, DB and app evidence. Unknown cases remain blocked or explicitly outside approved pilot. | CI/check logs, Repomix coverage and signed acceptance matrix |
| PB-R11-03 | PB-V11-03 | Compare against approved thresholds; no production claim from synthetic proposals alone. | Load environment, metrics, query observations and restore timing |
| PB-R11-04 | PB-V11-04 | Critical integrity or privacy issues block promotion; accepted limitations have evidence and next disposition. | Gap reconciliation, issue ownership and review outcome |

## Cumulative demonstration

Scan exact resolved dependencies, test role/threat controls and measure target environment, restore and reconcile. No readiness from owner-reported results.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R167; PB-R169; PB-R170; PB-R171; PB-R172; PB-R173. **Questions:** PB-Q53; PB-Q54; PB-Q55. **UI applicability:** QUALIFY actual integrated journeys, no new design scope. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P11-W05 · PB-R11-05 / PB-V11-05 — Integrated user-experience and volume qualification** (CORE)

- Implementation: Exercise full workflows with staff/manager/CFO/owner and supported portal roles on real UI/API, including bulk workload, report boundaries, negative states, accessibility and localization for approved languages; compare old task steps without copying layout.
- Acceptance: Actual role journeys and agreed volumes proven at pinned SHA; required blockers corrected, optional gaps disposition at final stage; no unapproved visual-only source changes.
- Evidence: Actual-app recordings, task timings, query/load metrics, access and diff checks


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-05: Execute Set 04 07_Customer_Witnessed_UAT_and_Pilot.md and Customer_Witnessed_UAT.csv. P11 requires integrated role-witnessed journeys and closure of material failures. Record exact SHA, fixture, expected/observed, witness, gaps and decision. No live authorization inferred.

- ST-02/ST-03/ST-04: Reconcile all required screen references, approved productivity targets and representative data/oracle evidence cumulatively; retest affected gaps.
