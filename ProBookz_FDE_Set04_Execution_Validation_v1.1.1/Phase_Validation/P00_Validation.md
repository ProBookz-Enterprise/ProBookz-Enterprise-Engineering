# P00 · Adopt and characterize the supplied SaaS

Reproduce the starting source and establish traceable controls for known differences.

Witness: Project lead, technical lead and finance reviewer. Boundary: Discovery, safe local characterization and defect decisions only.

Entry: Approved source use, proposed baseline supplied, approved instructions repository and explicit P00 authorization. Use sanitized baseline inventory as the first source snapshot and capture fresh actual-source evidence before any source change.

## Planned workbook · NOT_RUN

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R00-01 | PB-V00-01 | Each copied file matches the inventory, documented packaging changes are reviewable, and source ownership and publication permission are recorded. | Archive and tree inventories, intake digest, governing and tested SHAs |
| PB-R00-02 | PB-V00-02 | Record actual SDK versions, exits, logs, migrated DB and observed routes. Separate the owner-reported 29 tests from reproduced test counts. | Build logs, app health, tenant login and original workflow captures |
| PB-R00-03 | PB-V00-03 | Mark P1–P6 reported fixed until reproduced. P7 and the negative-tax behavior stay pending decisions with accountable owners. | Feature matrix, gap CSV and workbook scenario IDs |
| PB-R00-04 | PB-V00-04 | Project lead records component decisions, missing live source dependency and accepted P01 scope. No live cutover inferred. | Owner disposition and source-linked phase review |

## Evidence execution

Use the source baseline ZIP and exact archive/tree inventory. No upstream Git SHA is supplied. Capture historical/reproduced differences, Basic versus Full gaps, P7 and negative tax question, and keep/repair/replace decisions. Hold closure for unexecuted required gates. Record expected and observed outputs, actual commands, tool/DB versions, time, exact tested code SHA, approved instructions SHA, status and durable sanitized evidence. Run prior affected journeys and finance boundary regression in the same candidate. Where UI changes, capture actual role, task, focus/error/empty handling, API/ledger parity and reference-drift diff review. Mark blocked scope and why.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** Supporting engineering/qualification. **Questions:** PB-Q56; PB-Q58; PB-Q63. **UI applicability:** SKIP — characterization only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Additional planned acceptance (NOT_RUN)
| Requirement | Validation | Expected | Evidence | Result |
| --- | --- | --- | --- | --- |
| PB-R00-05 | PB-V00-05 | Every candidate has an owning requirement, evidence qualification, phase and unresolved question where relevant. P00 acceptance documents independent rebuild/reuse decisions and scope gates; no unapproved source copying. | Signed parity mapping, source provenance, scope and reuse decision | NOT_RUN |

Run linked approved oracle cases and original fixtures; record actual input/expected/observed, command, DB/browser result and negative/replay path at exact tested SHA. Required unrun checks NOT_RUN/BLOCKED; no inferred pass. UI proof requires real task with API/DB and UI-01..UI-11 as applicable. Review diff for reference drift and invariant regression.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-01: Complete signed scope baseline using Set 01 07_Customer_Scope_and_Transition_Authority.md and Customer_Scope_Baseline.csv; review all canonical/candidate scope. OPEN material decisions prevent unconditional closure. Evidence: signed version/SHA, decision references, delivery impact and explicit boundaries.
