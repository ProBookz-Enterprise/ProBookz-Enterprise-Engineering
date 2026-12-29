# P09 · Office, cheques, HR and payroll

Qualify administrative functionality and compensation with separate oversight.

Witness: HR reviewer, office manager and finance reviewer. Boundary: No real bank salary instruction without qualified payroll and approval.

Entry: Accepted P08, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P09.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P09_Feeder.md, Set 03 safeguards and Set 04 P09_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P09-W01 · PB-R09-01 / PB-V09-01 — Reproduce office workflows.** Validate renewals, rent, recurring bills, licence reminders, partner operations and staff services by edition. Retain office journeys and due-date test log.
2. **P09-W02 · PB-R09-02 / PB-V09-02 — Control cheque lifecycle.** Approve cheque issue, deposit, clear, bounce and cancel rules and linked accounting event trigger. Retain status transition and account assertions.
3. **P09-W03 · PB-R09-03 / PB-V09-03 — Validate attendance, leave and payroll calculations.** Approve salaries, allowances, deductions, overtime, leave, advances and gratuity with jurisdiction-specific inputs. Retain independently reviewed payroll calculator and expected payslip.
4. **P09-W04 · PB-R09-04 / PB-V09-04 — Secure payroll runs and exports.** Require authorization for draft, approval, payout or correction and confidential payslips/WPS export if in scope. Retain payout replay, file acceptance and privacy evidence.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R09-01 | PB-V09-01 | Owner signs workflow parity or approved deviation. Expiry and linked expense states remain consistent. | Office journeys and due-date test log |
| PB-R09-02 | PB-V09-02 | Clearing creates one money entry; repeated clear and bounced/returned cases produce approved effects. | Status transition and account assertions |
| PB-R09-03 | PB-V09-03 | Payroll fixture includes approved work/leave/advance policy and rounding; unresolved jurisdictional cases block affected scope. | Independently reviewed payroll calculator and expected payslip |
| PB-R09-04 | PB-V09-04 | No double pay; salary advance recovery reconciles, role export denied, approved bank/file format independently validated. | Payout replay, file acceptance and privacy evidence |

## Demonstration and regression

Use owner-approved payroll/overtime/leave/gratuity fixtures and test sensitive role protections. Bank/WPS remains separate qualification.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P09: Office, cheques, HR and payroll. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Qualify administrative functionality and compensation with separate oversight. No real bank salary instruction without qualified payroll and approval. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R006; PB-R106; PB-R132; PB-R133; PB-R134. **Questions:** PB-Q32; PB-Q42. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P09-W05 · PB-R09-05 / PB-V09-05 — Staff reminders and follow-up lifecycle** (CORE)

- Implementation: Target selected/all authorized recipients, track seen/done/reply with sender closure and history; keep reminders distinct from actual completion/renewal; confirm channels and role scope.
- Acceptance: Sender and recipient tasks support approved status transitions, unauthorized user cannot see unrelated reminder, no implicit financial or government action.
- Evidence: Role task walk-through and audit, due-state tests

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
