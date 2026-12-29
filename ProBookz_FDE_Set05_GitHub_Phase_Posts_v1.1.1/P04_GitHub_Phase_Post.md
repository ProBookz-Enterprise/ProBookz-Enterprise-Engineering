# P04 · Sales, invoices and daily work

Deliver reconciled request-to-work-to-invoice flows.

Witness: Operations manager and finance reviewer. Boundary: No automatic messaging or external transactions.

Entry: Accepted P03, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P04.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P04_Feeder.md, Set 03 safeguards and Set 04 P04_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P04-W01 · PB-R04-01 / PB-V04-01 — Preserve sales and data entry routes.** Qualify Quick Entry, Bulk Entry and invoice/quotation conversions, including packages and structured validation. Retain route fixture matrix, saved traces and screen walkthrough.
2. **P04-W02 · PB-R04-02 / PB-V04-02 — Govern work and approval states.** Formalize staff input, completion, data pool approval and reject flows using authorized state transitions. Retain transition tests, role captures and reconciled P&L evidence.
3. **P04-W03 · PB-R04-03 / PB-V04-03 — Enforce credit and controlled overrides.** Use tenant-approved warning/block thresholds and stop rules when evaluating customer exposure. Retain boundary tests and audit event.
4. **P04-W04 · PB-R04-04 / PB-V04-04 — Verify invoice integrity and rendering.** Use server-calculated line totals, controlled document numbering, repeat-safe save and versioned adjustments. Retain number series tests, print/PDF approval and duplicate-prevention proof.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R04-01 | PB-V04-01 | Economically equivalent rows yield approved equal postings after normalization. One rejected row cannot disappear silently. | Route fixture matrix, saved traces and screen walkthrough |
| PB-R04-02 | PB-V04-02 | Scope and actor are correct; pending, completed, rejected and reopened cases follow the approved financial recognition rules. | Transition tests, role captures and reconciled P&L evidence |
| PB-R04-03 | PB-V04-03 | Near-limit, exact-limit and blocked states show approved outcome; overrides require role and reason. | Boundary tests and audit event |
| PB-R04-04 | PB-V04-04 | Concurrent creation yields unique numbers and approved result under retry; posted documents preserve original history. | Number series tests, print/PDF approval and duplicate-prevention proof |

## Demonstration and regression

Demonstrate Quick Entry, Bulk Entry and equivalent invoice/quote path or explain the lawful policy difference for non-equivalent facts.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P04: Sales, invoices and daily work. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Deliver reconciled request-to-work-to-invoice flows. No automatic messaging or external transactions. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R014; PB-R015; PB-R016; PB-R017; PB-R018; PB-R019; PB-R020; PB-R032; PB-R033; PB-R034; PB-R035; PB-R036; PB-R037; PB-R038; PB-R039; PB-R040; PB-R041; PB-R042; PB-R043; PB-R044; PB-R045; PB-R046; PB-R047; PB-R048; PB-R049; PB-R050; PB-R051; PB-R052; PB-R053; PB-R054; PB-R055; PB-R056; PB-R057; PB-R058; PB-R059; PB-R060; PB-R061. **Questions:** PB-Q07; PB-Q14; PB-Q15; PB-Q16; PB-Q17; PB-Q19; PB-Q57; PB-Q60; PB-Q61. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P04-W05 · PB-R04-05 / PB-V04-05 — High-productivity daily Bulk Entry workspace** (CORE)

- Implementation: Prioritize keyboard-first manual multi-row entry, paste/import template, row validation and preview, protected financial defaults, per-row failure visibility and batch archive/download. Proposed customer workload ~200 entries/day; confirm actual concurrency and SLA. File deletion cannot silently delete posted money.
- Acceptance: Synthetic 200-row workflow with valid, invalid and repeated rows: no silent loss or duplicate posting; operator corrects rejected rows and resumes; approved archive/reversal semantics; measure time without inventing SLA.
- Evidence: Before/after task timing, import logs, replay and actual screen

**P04-W06 · PB-R04-06 / PB-V04-06 — Maker/manager/CFO review and controlled locking** (CORE)

- Implementation: Implement current approved data pool filters, TXN/BILL identities and distinct submission/business dates, row or selected batch review, finance final action, lock/unlock/reject/reversal reason. Approved governance controls exact row set, role, version, state and report gate.
- Acceptance: Unprivileged or stale approval denied, selected set only affected, finance final cannot bypass prerequisites, reopened/voided changes auditable; reports respect approved final gate.
- Evidence: Role matrix, audit, concurrency and report proof

**P04-W07 · PB-R04-07 / PB-V04-07 — Quote, package, invoice line and work deadline journey** (CORE)

- Implementation: Create neutral numbered quotation, confirm/convert once, store separate government and business service components, VAT snapshot, credit/advance policy, packages and per-line funding/completion. Track due date separately from document expiry and completed work.
- Acceptance: Quote never posts; conversion repeat-safe; two work lines complete independently; invoice frozen tax snapshot; pending due date vs expiry displayed distinctly; no P&L inclusion contrary to approved policy.
- Evidence: Quote-to-work walkthrough, ledger oracle, print and boundary proof

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-03: Apply Set 02 07_Bulk_Entry_Productivity_Contract.md and Set 04 Productivity_Targets.csv; agree legacy baseline and targets, run comparable trials with operator, verify no loss/duplicate, record timings and witness. Unapproved targets block productivity acceptance.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
