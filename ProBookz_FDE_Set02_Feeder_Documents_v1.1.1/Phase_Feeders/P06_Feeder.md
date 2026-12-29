# P06 · Banking, cards, loans and reconciliation

Prove liability signs and statement matching before the reporting gate.

Witness: Finance reviewer. Boundary: Manual import and internal matching for the baseline.

Entry: Accepted P05, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P06.

## Ordered work

1. **P06-W01 · PB-R06-01 / PB-V06-01 — Reconcile bank statement imports.** Validate bounded import, duplicate detection, matching and unmatched review. Preserve source references and import evidence. Retain fixture statements and control totals.
2. **P06-W02 · PB-R06-02 / PB-V06-02 — Track cash book and card balances.** Prove cash/book signs, credit liability, statement versus current owed, payment due and warnings. Retain computed roll-forward and statements.
3. **P06-W03 · PB-R06-03 / PB-V06-03 — Qualify reconciliation and adjustments.** Require maker-checker for material adjustments and preserve explanation/source date for reconciled snapshot. Retain signed reconciliation sheet and reversal evidence.
4. **P06-W04 · PB-R06-04 / PB-V06-04 — Validate loans and transfers.** Classify transfers, liability principal, interest and repayment using approved product rule settings. Retain transfers and loan schedule oracles.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R06-01 | PB-V06-01 | Duplicate import and replay do not create extra money. Separately classify unmatched, duplicate and approved match counts. | Fixture statements and control totals |
| PB-R06-02 | PB-V06-02 | Compare opening, new charges, payment and close to independent schedule; warned overrides follow policy. | Computed roll-forward and statements |
| PB-R06-03 | PB-V06-03 | Unexplained differences stay open; corrections append linked history, not silent changes. | Signed reconciliation sheet and reversal evidence |
| PB-R06-04 | PB-V06-04 | Two-book transfer balances; separate principal and interest, correct overdue display per approved schedule. | Transfers and loan schedule oracles |

## Cumulative demonstration

Seed one bank duplicate and an unmatched statement row. Reconcile cards, loans and book signs against static ledgers.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R062; PB-R063; PB-R064; PB-R065; PB-R066; PB-R067; PB-R068; PB-R069; PB-R075; PB-R076; PB-R077; PB-R078; PB-R079; PB-R092; PB-R093; PB-R094; PB-R095. **Questions:** PB-Q26; PB-Q33; PB-Q34; PB-Q35; PB-Q36. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P06-W05 · PB-R06-05 / PB-V06-05 — Balance-only adjustments and reconciliation trace** (CORE)

- Implementation: Show verified and system balances by account/date; classify error correction vs permitted balance-only adjustments, require explanation and approved exact version. Keep immutable history and opposite-entry reversal, no hidden P&L effect by default.
- Acceptance: Disputed balance remains open; correction does not conceal source; replay or unauthorized approval denied; independent opening/movement/closing ties for cash/card/loan.
- Evidence: Reconciliation worksheet, adjustment audit and reversal tests


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
