# P10 · Subscription operations and migration rehearsal

Prove safe onboarding and credible source-to-target migration.

Witness: Data owner, SaaS operator and finance reviewer. Boundary: No direct production source modifications or real cutover.

Entry: Accepted P09, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P10.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P10_Feeder.md, Set 03 safeguards and Set 04 P10_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P10-W01 · PB-R10-01 / PB-V10-01 — Qualify manual SaaS onboarding and licensing.** Exercise trial, active, suspended and expiry states, Basic/Full entitlements and approved support/admin paths. Retain onboarding and entitlement matrix, audit history.
2. **P10-W02 · PB-R10-02 / PB-V10-02 — Rehearse source import in a disposable tenant.** Validate permitted offline/SaaS backup import, identifier remapping, preview, rejects and repeat safety. Retain mapping, import batch, reject and source-count proof.
3. **P10-W03 · PB-R10-03 / PB-V10-03 — Design currently missing live migration evidence.** Obtain authorized live repository, schema version, sample source export and document ownership before qualifying that migration path. Retain approved source reachability, migration mapping and reconciliation report.
4. **P10-W04 · PB-R10-04 / PB-V10-04 — Exercise migration rollback and scope.** Restore tenant data and attachments in an isolated environment, and compare receipts and balances after reconciliation. Retain restore exercise and cutover gate record.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R10-01 | PB-V10-01 | Plan boundary enforced server-side, tenant data preserved through plan state changes. | Onboarding and entitlement matrix, audit history |
| PB-R10-02 | PB-V10-02 | Abort on mismatched source totals or duplicate logical imports. Preserve source and opening/historical record evidence. | Mapping, import batch, reject and source-count proof |
| PB-R10-03 | PB-V10-03 | Origin counts, dates, key mappings and ledger totals agree in rehearsal; unresolved live material remains an explicit cutover blocker. | Approved source reachability, migration mapping and reconciliation report |
| PB-R10-04 | PB-V10-04 | Document loss, duplicated rows or unresolved balances block cutover. Document RPO/RTO and handover in tested scope. | Restore exercise and cutover gate record |

## Demonstration and regression

Run independent offline/SaaS import rehearsal. Distinguish missing live source qualification and record attachment handling.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P10: Subscription operations and migration rehearsal. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Prove safe onboarding and credible source-to-target migration. No direct production source modifications or real cutover. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R143; PB-R144; PB-R145; PB-R146; PB-R147; PB-R148; PB-R149; PB-R150; PB-R151; PB-R152; PB-R153; PB-R154; PB-R155; PB-R157; PB-R158; PB-R159; PB-R160; PB-R161; PB-R162; PB-R163; PB-R164; PB-R165; PB-R166; PB-R176. **Questions:** PB-Q38; PB-Q46; PB-Q47; PB-Q48; PB-Q49; PB-Q50. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P10-W05 · PB-R10-05 / PB-V10-05 — Bilingual website content management and publication** (GATED)

- Implementation: Observed English/Arabic editable pages, banners, preview and publication, selected organization for main website. Require approved brand/content ownership, public routing and locale; draft is private and publication needs explicit authorization.
- Acceptance: Draft preview cannot leak private tenant data, correct tenant/routing, EN/AR with RTL and truthful status; publish permission and rollback verified in sandbox only.
- Evidence: PB-Q49/50 scope decision, publisher negative and rollback tests

**P10-W06 · PB-R10-06 / PB-V10-06 — Tenant feedback and controlled support workflow** (GATED)

- Implementation: Observed cross-organization feedback queue; allow tenant submission, scoped system-owner triage and audited support read access without unauthorized tenant edits. Decide account lifecycle, branch vs tenant and edition rules.
- Acceptance: Feedback only accessible to approved support role, read-only by default, wrong-scope denied; organization activation and plan suspension preserve records.
- Evidence: PB-Q47/48/46 decisions, support audit and cross-tenant tests

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
