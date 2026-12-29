# P00 · Adopt and characterize the supplied SaaS

Reproduce the starting source and establish traceable controls for known differences.

Witness: Project lead, technical lead and finance reviewer. Boundary: Discovery, safe local characterization and defect decisions only.

Entry: Approved source use, proposed baseline supplied, approved instructions repository and explicit P00 authorization. Use sanitized baseline inventory as the first source snapshot and capture fresh actual-source evidence before any source change.

## Ordered work

1. **P00-W01 · PB-R00-01 / PB-V00-01 — Pin the source and document provenance.** Compare the supplied archive against the per-file inventory, record original hashes and establish a first approved source commit and clean runtime configuration. Retain archive and tree inventories, intake digest, governing and tested SHAs.
2. **P00-W02 · PB-R00-02 / PB-V00-02 — Characterize the application.** Start isolated PostgreSQL with the existing migration, run declared backend and locked frontend checks, smoke login and sample data and classify runtime coverage. Retain build logs, app health, tenant login and original workflow captures.
3. **P00-W03 · PB-R00-03 / PB-V00-03 — Register parity and defects.** Identify visible workflows by version, map source screens and API paths, compare workbook P1–P7 and negative-tax example against the actual candidate. Retain feature matrix, gap CSV and workbook scenario IDs.
4. **P00-W04 · PB-R00-04 / PB-V00-04 — Approve keep, repair or replace.** Compare candidate seams for reusable shell, module APIs, core ledger, tenancy and file stores; reconcile stale source documentation. Retain owner disposition and source-linked phase review.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R00-01 | PB-V00-01 | Each copied file matches the inventory, documented packaging changes are reviewable, and source ownership and publication permission are recorded. | Archive and tree inventories, intake digest, governing and tested SHAs |
| PB-R00-02 | PB-V00-02 | Record actual SDK versions, exits, logs, migrated DB and observed routes. Separate the owner-reported 29 tests from reproduced test counts. | Build logs, app health, tenant login and original workflow captures |
| PB-R00-03 | PB-V00-03 | Mark P1–P6 reported fixed until reproduced. P7 and the negative-tax behavior stay pending decisions with accountable owners. | Feature matrix, gap CSV and workbook scenario IDs |
| PB-R00-04 | PB-V00-04 | Project lead records component decisions, missing live source dependency and accepted P01 scope. No live cutover inferred. | Owner disposition and source-linked phase review |

## Cumulative demonstration

Use the source baseline ZIP and exact archive/tree inventory. No upstream Git SHA is supplied. Capture historical/reproduced differences, Basic versus Full gaps, P7 and negative tax question, and keep/repair/replace decisions.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** Supporting engineering/qualification. **Questions:** PB-Q56; PB-Q58; PB-Q63. **UI applicability:** SKIP — characterization only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P00-W05 · PB-R00-05 / PB-V00-05 — Reconcile customer evidence and source adoption decisions** (CORE)

- Implementation: Inventory all 176 video candidates, 23 workflows, 30 screen families and spoken priorities; classify preservation, gap, scope decision or deferred integration. Assess candidate source rights and actual start seam; compare legacy behavior but never use its ledger as oracle.
- Acceptance: Every candidate has an owning requirement, evidence qualification, phase and unresolved question where relevant. P00 acceptance documents independent rebuild/reuse decisions and scope gates; no unapproved source copying.
- Evidence: Signed parity mapping, source provenance, scope and reuse decision


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-01: Complete signed scope baseline using Set 01 07_Customer_Scope_and_Transition_Authority.md and Customer_Scope_Baseline.csv; review all canonical/candidate scope. OPEN material decisions prevent unconditional closure. Evidence: signed version/SHA, decision references, delivery impact and explicit boundaries.
