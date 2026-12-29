# P07 · Customer and document operations

Keep customer documents, statements and expiry operations secure and usable.

Witness: Operations manager and data owner. Boundary: No public data export or automatic messaging by default.

Entry: Accepted P06, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P07.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P07_Feeder.md, Set 03 safeguards and Set 04 P07_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P07-W01 · PB-R07-01 / PB-V07-01 — Preserve companies and employee records.** Validate organization/employee associations and protected customer document metadata. Retain authorized two-tenant exercise and metadata inventory.
2. **P07-W02 · PB-R07-02 / PB-V07-02 — Qualify files and document tracker.** Test permitted uploads, file ownership, size/type policy, archive, movement, return and retention handling. Retain file lifecycle and storage restore evidence.
3. **P07-W03 · PB-R07-03 / PB-V07-03 — Verify customer statements and sharing.** Qualify tenant-authorized customer statement, scoped private sharing and approved link lifecycle where enabled. Retain role/task captures and scoped statement sample.
4. **P07-W04 · PB-R07-04 / PB-V07-04 — Operate expiry and reminders.** Show deterministic dates and review tasks for documents, approvals and expiry; support manual authored notices. Retain clock fixtures and reviewer task walkthrough.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R07-01 | PB-V07-01 | Scope, expiry and journey survive restart without cross-tenant disclosure. | Authorized two-tenant exercise and metadata inventory |
| PB-R07-02 | PB-V07-02 | Denied scope and unsafe type blocked; authorized viewing and storage backup are demonstrated. | File lifecycle and storage restore evidence |
| PB-R07-03 | PB-V07-03 | Only authorized data served, revoke and expiry work, calculations tie to agreed report date. | Role/task captures and scoped statement sample |
| PB-R07-04 | PB-V07-04 | Correct timezone and status on boundary dates; action cannot imply document renewal occurred. | Clock fixtures and reviewer task walkthrough |

## Demonstration and regression

Exercise authorized access, same-record different tenant, revoke/expiry and attach/restore. Screens and app files need scope proof.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P07: Customer and document operations. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Keep customer documents, statements and expiry operations secure and usable. No public data export or automatic messaging by default. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R006; PB-R080; PB-R081; PB-R082; PB-R083; PB-R084; PB-R107; PB-R108; PB-R109; PB-R110; PB-R111; PB-R112; PB-R113; PB-R114; PB-R115; PB-R116; PB-R117; PB-R118; PB-R119; PB-R120; PB-R121; PB-R122; PB-R123; PB-R124; PB-R125; PB-R126; PB-R127; PB-R128; PB-R129; PB-R130; PB-R131; PB-R174. **Questions:** PB-Q40; PB-Q41; PB-Q42; PB-Q43; PB-Q44; PB-Q45; PB-Q46; PB-Q50; PB-Q51; PB-Q59. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P07-W05 · PB-R07-05 / PB-V07-05 — Physical original document custody** (CORE)

- Implementation: Separate the physical original from digital attachment metadata; register owner, received date, current holder/location, custody transfer, return and immutable event history; searchable authorized export.
- Acceptance: Two custody changes and return reconstruct who held original when; unauthorized movement and double return denied; expiry/attachment status independent.
- Evidence: Custody scenario, audit trail, permission tests

**P07-W06 · PB-R07-06 / PB-V07-06 — Customer portal service workspace** (GATED)

- Implementation: Preserve scoped statements and add observed multi-account linkage, account removal vs login block, tickets, document requests with due and notes, additional uploads and secure invitation/revocation. Approve policy/ownership before extension; no real customer activation until pilot.
- Acceptance: A linked user sees only explicitly granted accounts; revoking one does not affect other grants; ticket and file access negative tests, approved lifecycle and retention.
- Evidence: Portal scope decision PB-Q44/45/46, browser, API and file proof

**P07-W07 · PB-R07-07 / PB-V07-07 — Website enquiries and manual follow-up** (GATED)

- Implementation: Observed enquiry reception/tenant queue, status/notes and export; manual WhatsApp link only if approved, no automated messaging. Map public submission to approved organization and validate rate limits and privacy.
- Acceptance: Authorized enqueue and status audit, abuse and cross-tenant rejection, export scoped; manual link does not imply message sent; no false notification state.
- Evidence: Scope and routing approval PB-Q50/51, runtime intake tests

**P07-W08 · PB-R07-08 / PB-V07-08 — Business Hub provider and service directory** (GATED)

- Implementation: Spoken customer perspective: discover service providers, service guides and referral/contact information. Model only approved listing/search/visibility and content moderation; future paid listings, marketplace settlement and automated referral are excluded until separate scope approval.
- Acceptance: Owner confirms whether existing or new, approved list/search and contact workflow, tenant/public boundary and moderation; no fabricated provider listings or payments.
- Evidence: PB-Q59 decision and user walkthrough if approved

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.

- ST-01: Implement the five preservation-first gated capabilities only to the signed scope boundaries applicable to this phase. Deferred/excluded items require explicit customer and Ziyabo decision; OPEN is not a pass.
