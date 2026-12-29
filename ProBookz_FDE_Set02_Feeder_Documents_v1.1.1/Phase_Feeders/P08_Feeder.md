# P08 · Reports, period control and tax evidence

Tie every key report total to signed financial events.

Witness: Finance reviewer and accountant. Boundary: No live statutory submissions or universal tax certification.

Entry: Accepted P07, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P08.

## Ordered work

1. **P08-W01 · PB-R08-01 / PB-V08-01 — Reconcile customer, agent, staff and cash reports.** Build report proofs for filters, period opening, event signs and date-effective scope. Retain signed reconciled report pack.
2. **P08-W02 · PB-R08-02 / PB-V08-02 — Qualify P&L, referral and partner reporting.** Separate pass-through and recognized service effects, referral earned vs payouts, and owner distributions. Retain completed/uncompleted and payout comparison.
3. **P08-W03 · PB-R08-03 / PB-V08-03 — Qualify VAT period and source registers.** Use owner/accountant-approved configuration, source categories, rounding and period/report snapshots; resolve negative tax case. Retain approved basis, register reconciliation and filing-state audit.
4. **P08-W04 · PB-R08-04 / PB-V08-04 — Preserve report reproducibility.** Pin dataset/date/filter, policy/rule version and signed close; restrict changes to adjustments under approved policy. Retain versioned report manifest and exact record trace.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R08-01 | PB-V08-01 | Report API, render, print/export and independent controls agree; empty and rejected states are clear. | Signed reconciled report pack |
| PB-R08-02 | PB-V08-02 | No duplicate expense or payout effect; P7 signed and independently tested before claiming referral parity. | Completed/uncompleted and payout comparison |
| PB-R08-03 | PB-V08-03 | Output and input registers tie out to approved fixtures. Report labels and corrections verified for intended jurisdiction. | Approved basis, register reconciliation and filing-state audit |
| PB-R08-04 | PB-V08-04 | Historical reports reproduce or display approved revision with delta. Scoped downloads match on-screen results. | Versioned report manifest and exact record trace |

## Cumulative demonstration

Check approved report dates and totals against ledgers and book/VAT fixtures. No filing certification or automatic submission.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R001; PB-R002; PB-R003; PB-R004; PB-R005; PB-R080; PB-R081; PB-R082; PB-R083; PB-R084; PB-R096; PB-R097; PB-R098; PB-R099; PB-R100; PB-R101; PB-R102; PB-R103; PB-R104; PB-R105; PB-R106; PB-R167. **Questions:** PB-Q02; PB-Q03; PB-Q04; PB-Q09; PB-Q10; PB-Q28; PB-Q29; PB-Q30; PB-Q31. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P08-W05 · PB-R08-05 / PB-V08-05 — Explain dashboard, statements and rankings from reconciled facts** (CORE)

- Implementation: Use common period, population, signs, currency and approval cutoff across KPI, statement, staff/agent and cash reports; drill down by account/group, show meaningful customer ranking on approved metric, truthful missing/partial state.
- Acceptance: Dashboard and account report tie on same scope or explain explicit population difference; reproduce discrepancy in sanitized fixture; no digit wrapping; export equals view, no unapproved formula.
- Evidence: Independent reconciled schedules, source-to-report proof and readable screens

**P08-W06 · PB-R08-06 / PB-V08-06 — Version referral eligibility and payments** (CORE)

- Implementation: Track independent PRO/referrer vs salaried staff, fixed or percentage rule, start/effective dates, eligible non-rejected entries/work lines and earned/paid/owed separately. Resolve retrospective alteration explicitly and keep referral out of client statement.
- Acceptance: Approved fixed and percentage fixtures, rejected excluded, payout reduces only approved referral obligation, old rate snapshot retained unless signed retroactive correction, P7 independently resolved.
- Evidence: Finance decision PB-Q28-30/PB-D05, sample earned/paid ledger and history tests


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
