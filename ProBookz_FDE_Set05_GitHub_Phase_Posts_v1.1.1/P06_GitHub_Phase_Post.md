# P06 · Banking, cards, loans and reconciliation

Prove liability signs and statement matching before the reporting gate.

Witness: Finance reviewer. Boundary: Manual import and internal matching for the baseline.

Entry: Accepted P05, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P06.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P06_Feeder.md, Set 03 safeguards and Set 04 P06_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P06-W01 · PB-R06-01 / PB-V06-01 — Reconcile bank statement imports.** Validate bounded import, duplicate detection, matching and unmatched review. Preserve source references and import evidence. Retain fixture statements and control totals.
2. **P06-W02 · PB-R06-02 / PB-V06-02 — Track cash book and card balances.** Prove cash/book signs, credit liability, statement versus current owed, payment due and warnings. Retain computed roll-forward and statements.
3. **P06-W03 · PB-R06-03 / PB-V06-03 — Qualify reconciliation and adjustments.** Require maker-checker for material adjustments and preserve explanation/source date for reconciled snapshot. Retain signed reconciliation sheet and reversal evidence.
4. **P06-W04 · PB-R06-04 / PB-V06-04 — Validate loans and transfers.** Classify transfers, liability principal, interest and repayment using approved product rule settings. Retain transfers and loan schedule oracles.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R06-01 | PB-V06-01 | Duplicate import and replay do not create extra money. Separately classify unmatched, duplicate and approved match counts. | Fixture statements and control totals |
| PB-R06-02 | PB-V06-02 | Compare opening, new charges, payment and close to independent schedule; warned overrides follow policy. | Computed roll-forward and statements |
| PB-R06-03 | PB-V06-03 | Unexplained differences stay open; corrections append linked history, not silent changes. | Signed reconciliation sheet and reversal evidence |
| PB-R06-04 | PB-V06-04 | Two-book transfer balances; separate principal and interest, correct overdue display per approved schedule. | Transfers and loan schedule oracles |

## Demonstration and regression

Seed one bank duplicate and an unmatched statement row. Reconcile cards, loans and book signs against static ledgers.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P06: Banking, cards, loans and reconciliation. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Prove liability signs and statement matching before the reporting gate. Manual import and internal matching for the baseline. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R062; PB-R063; PB-R064; PB-R065; PB-R066; PB-R067; PB-R068; PB-R069; PB-R075; PB-R076; PB-R077; PB-R078; PB-R079; PB-R092; PB-R093; PB-R094; PB-R095. **Questions:** PB-Q26; PB-Q33; PB-Q34; PB-Q35; PB-Q36. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P06-W05 · PB-R06-05 / PB-V06-05 — Balance-only adjustments and reconciliation trace** (CORE)

- Implementation: Show verified and system balances by account/date; classify error correction vs permitted balance-only adjustments, require explanation and approved exact version. Keep immutable history and opposite-entry reversal, no hidden P&L effect by default.
- Acceptance: Disputed balance remains open; correction does not conceal source; replay or unauthorized approval denied; independent opening/movement/closing ties for cash/card/loan.
- Evidence: Reconciliation worksheet, adjustment audit and reversal tests

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
