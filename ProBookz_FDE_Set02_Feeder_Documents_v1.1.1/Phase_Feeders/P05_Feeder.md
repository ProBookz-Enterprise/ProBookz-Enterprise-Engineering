# P05 · Payments, expenses and settlement

Settle real-world transaction obligations accurately within the application.

Witness: Accountant and office manager. Boundary: No bank execution, gateway or automatic transfer.

Entry: Accepted P04, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P05.

## Ordered work

1. **P05-W01 · PB-R05-01 / PB-V05-01 — Allocate customer payments.** Validate partial/full payment, multiple invoices, advances, refund approvals and oldest-first defaults under approved rule. Retain aPI, storage and statement evidence.
2. **P05-W02 · PB-R05-02 / PB-V05-02 — Settle service agents.** Keep agent payable and receivable distinct, with payment direction, reasoned adjustments and period roll forward. Retain agent fixture, payments history and statement.
3. **P05-W03 · PB-R05-03 / PB-V05-03 — Record expenses and approved tax evidence.** Track expense category, funding, eligible example input-tax evidence and controlled corrections. Retain expense and tax fixture outcomes.
4. **P05-W04 · PB-R05-04 / PB-V05-04 — Post safely across money changes.** Make transaction, allocation, audit and version changes consistent; recognize staged cash/card warnings and policy gates. Retain real PostgreSQL failure/replay proof and approved audit.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R05-01 | PB-V05-01 | Allocation conservation, overpayment and reversal tie out to receipt, open amount and statement. | API, storage and statement evidence |
| PB-R05-02 | PB-V05-02 | All three card cases and an approved settlement example tie out without folding service fee into agent amount. | Agent fixture, payments history and statement |
| PB-R05-03 | PB-V05-03 | Stored amount and actual outgoing book movement reconcile; unapproved supplier tax evidence cannot enter approved totals. | Expense and tax fixture outcomes |
| PB-R05-04 | PB-V05-04 | Concurrent retries, double submit and mid-write failure leave a consistent net state; duplicate payroll/referral payouts disallowed. | Real PostgreSQL failure/replay proof and approved audit |

## Cumulative demonstration

Walk an approved sale through partial and final settlement. Tie payment/receipt, balances and ledger. Validate retries and corrections.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R062; PB-R063; PB-R064; PB-R065; PB-R066; PB-R067; PB-R068; PB-R069; PB-R070; PB-R071; PB-R072; PB-R073; PB-R074; PB-R085; PB-R086; PB-R087; PB-R088; PB-R089; PB-R090; PB-R091; PB-R096; PB-R097. **Questions:** PB-Q10; PB-Q12; PB-Q23; PB-Q24; PB-Q25; PB-Q27; PB-Q31. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P05-W05 · PB-R05-05 / PB-V05-05 — Staff cash custody and independent counterparty settlements** (CORE)

- Implementation: Allow reviewed internal transfer/customer receipt into staff custody and handoff; actual money paths separate customer, own accounts, service-agent payable and commission receivable, staff and referral payments. PAY IDs, receipts, imports and reversal policy.
- Acceptance: Received and handed-off amounts conserve funds; agent payment and receipt reconcile independently; wrong sign, same-account, double-submit and invalid role denied; aging per approved terms.
- Evidence: Staff/agent roll-forward, receipt, transfer replay and role tests

**P05-W06 · PB-R05-06 / PB-V05-06 — Business expenses versus owner withdrawals** (CORE)

- Implementation: Separate business-cost and owner drawings; categorized funding, note, date, approved input VAT and per-owner totals; secure list/export and reversal; no owner deletion when history exists.
- Acceptance: Same sample expense vs withdrawal impacts distinct approved report categories, operating P&L not changed by owner drawing; approved reversal retains evidence.
- Evidence: Finance-approved posting and list/print reconciliation


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
