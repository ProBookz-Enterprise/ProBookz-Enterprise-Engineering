# P09 · Office, cheques, HR and payroll

Qualify administrative functionality and compensation with separate oversight.

Witness: HR reviewer, office manager and finance reviewer. Boundary: No real bank salary instruction without qualified payroll and approval.

Entry: Accepted P08, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P09.

## Ordered work

1. **P09-W01 · PB-R09-01 / PB-V09-01 — Reproduce office workflows.** Validate renewals, rent, recurring bills, licence reminders, partner operations and staff services by edition. Retain office journeys and due-date test log.
2. **P09-W02 · PB-R09-02 / PB-V09-02 — Control cheque lifecycle.** Approve cheque issue, deposit, clear, bounce and cancel rules and linked accounting event trigger. Retain status transition and account assertions.
3. **P09-W03 · PB-R09-03 / PB-V09-03 — Validate attendance, leave and payroll calculations.** Approve salaries, allowances, deductions, overtime, leave, advances and gratuity with jurisdiction-specific inputs. Retain independently reviewed payroll calculator and expected payslip.
4. **P09-W04 · PB-R09-04 / PB-V09-04 — Secure payroll runs and exports.** Require authorization for draft, approval, payout or correction and confidential payslips/WPS export if in scope. Retain payout replay, file acceptance and privacy evidence.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R09-01 | PB-V09-01 | Owner signs workflow parity or approved deviation. Expiry and linked expense states remain consistent. | Office journeys and due-date test log |
| PB-R09-02 | PB-V09-02 | Clearing creates one money entry; repeated clear and bounced/returned cases produce approved effects. | Status transition and account assertions |
| PB-R09-03 | PB-V09-03 | Payroll fixture includes approved work/leave/advance policy and rounding; unresolved jurisdictional cases block affected scope. | Independently reviewed payroll calculator and expected payslip |
| PB-R09-04 | PB-V09-04 | No double pay; salary advance recovery reconciles, role export denied, approved bank/file format independently validated. | Payout replay, file acceptance and privacy evidence |

## Cumulative demonstration

Use owner-approved payroll/overtime/leave/gratuity fixtures and test sensitive role protections. Bank/WPS remains separate qualification.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R006; PB-R106; PB-R132; PB-R133; PB-R134. **Questions:** PB-Q32; PB-Q42. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P09-W05 · PB-R09-05 / PB-V09-05 — Staff reminders and follow-up lifecycle** (CORE)

- Implementation: Target selected/all authorized recipients, track seen/done/reply with sender closure and history; keep reminders distinct from actual completion/renewal; confirm channels and role scope.
- Acceptance: Sender and recipient tasks support approved status transitions, unauthorized user cannot see unrelated reminder, no implicit financial or government action.
- Evidence: Role task walk-through and audit, due-state tests


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
