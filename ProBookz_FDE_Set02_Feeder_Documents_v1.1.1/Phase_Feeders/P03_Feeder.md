# P03 · Financial calculation engine and independent oracles

Prove monetary effects before broadening finance workflows.

Witness: Finance reviewer. Boundary: Synthetic cases only. Open P7 and negative-tax policy block affected conclusions.

Entry: Accepted P02, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P03.

## Ordered work

1. **P03-W01 · PB-R03-01 / PB-V03-01 — Establish canonical monetary effects.** Start from Ledger and InvoiceService seams; define decimal scale, line rounding and signed changes across customer, cash, vendor and profit. Retain independent workbook, unit tests and result diffs.
2. **P03-W02 · PB-R03-02 / PB-V03-02 — Prove payment source and agent cases.** Run source workbook scenarios for business cash/bank/card, customer card and deducted/deferred agent card including agent fee. Retain case-by-case financial outcomes and regression logs.
3. **P03-W03 · PB-R03-03 / PB-V03-03 — Resolve recognition and tax policy.** Separate invoice calculation, posted effect and recognition. Cover tax inclusive/exclusive, no tax, period boundaries and potential negative taxable base. Retain decision records, fixtures and finance disposition.
4. **P03-W04 · PB-R03-04 / PB-V03-04 — Characterize corrections, retries and state.** Define reversals, approved adjustments, rejects, duplicate keys and state-transition rules across transactions. Retain invariant tests and crossover golden scenarios.

## Acceptance

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R03-01 | PB-V03-01 | Same approved facts through normalized inputs produce equal numeric effects; rounding and presentation agree with locked oracle. | Independent workbook, unit tests and result diffs |
| PB-R03-02 | PB-V03-02 | Expected customer due, business outflow, agent payable, receivable and profit all equal signed examples. Approve P4 evidence for adoption. | Case-by-case financial outcomes and regression logs |
| PB-R03-03 | PB-V03-03 | Approved effective policy and financial evidence govern each outcome. Block unresolved P7 or tax cases from signed acceptance. | Decision records, fixtures and finance disposition |
| PB-R03-04 | PB-V03-04 | Rejected work has no unauthorized report or balance effect; retry produces a single transaction; reversal preserves original evidence. | Invariant tests and crossover golden scenarios |

## Cumulative demonstration

Use T01–T28, VAT reference cases, independent finances and duplicate/recognition fixtures. Keep P7/negative tax open until signed.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R014; PB-R015; PB-R016; PB-R017; PB-R018; PB-R019; PB-R020; PB-R032; PB-R033; PB-R034; PB-R035; PB-R036; PB-R037; PB-R038; PB-R039; PB-R040; PB-R048; PB-R049; PB-R050; PB-R051; PB-R052; PB-R053; PB-R054; PB-R055; PB-R056; PB-R057; PB-R058; PB-R059; PB-R060; PB-R061; PB-R085; PB-R086; PB-R087; PB-R088; PB-R089; PB-R090; PB-R091. **Questions:** PB-Q01; PB-Q05; PB-Q06; PB-Q07; PB-Q08; PB-Q09; PB-Q11; PB-Q13; PB-Q18; PB-Q20; PB-Q23. **UI applicability:** SKIP — calculation backend only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work items

**P03-W05 · PB-R03-05 / PB-V03-05 — Expand independent financial decision matrix** (CORE)

- Implementation: Approve explicit posting effects for business funding, customer card, service-agent card, commission/fee separately deducted or returned, fee-only rows, credit/advance and negative tax; include sale, correction and rejection snapshots. Never infer from old UI sign alone.
- Acceptance: Each approved scenario reconciles component totals and signed ledger effects across all relevant accounts; missing or contradictory rules block affected financial paths, including P7 and negative VAT.
- Evidence: Finance-signed matrix, old workbook plus new case register, executable oracle traces

**P03-W06 · PB-R03-06 / PB-V03-06 — Separate document, work, approval and recognition time** (CORE)

- Implementation: Model business date, submission, invoice issue, per-line actual completion, manager and finance approval and posted/report cutoff independently. Define pending credit/advance, earned fees, rejected and final-approved population via policy.
- Acceptance: A multi-line case plus rejection, partial completion and final approval reproduces approved balances and income at selected cutoff without double recognition or unapproved retroactive alteration.
- Evidence: State/ledger transition tests, cutoff trace and approval decision


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.

- ST-04: Apply Set 04 06_Representative_Data_and_Oracle_Protocol.md and Representative_Data_Register.csv; obtain approved fixture and independent expected results for this phase, record actual reconciliation and evidence. Missing oracle blocks affected acceptance.
