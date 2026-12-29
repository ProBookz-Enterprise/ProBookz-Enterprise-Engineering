# Execution and calculation assurance

## How to test and reconcile

Use three distinct levels of proof. Source extraction establishes observed files and candidate behavior. Preparation logs report tests actually run on the supplied candidate. Enterprise acceptance requires exact tested code SHA, DB version, environment and real command/results; all initial phase acceptance states are NOT_RUN. Keep prior owner-reported results separate.

For each financial case, record case ID, approved policy, input units, payment mode and state, independently calculated effects, reason/period, then compare against actual API decision, persisted effects and final UI/statement/export. Show differences and evidence. Use precise Decimal strings and disclose rounding rule and comparison scale. Reuse prior phase golden regression and change impact on customer due/advances, cash movements, agent payable and receivable, P&L, recognized referral and VAT where relevant. Use synthetic data unless authorizations approve masked customer extracts.

- Run duplicate/idempotency, stale edit, concurrency and mid-operation failure tests on isolated PostgreSQL. Inspect number series, money entries/allocations and audit post-failure.
- Test two synthetic tenants across role/plan switch, exports, reads/writes, file download, scoped staff documents, stale authorization and migration handling.
- Exercise finance correction, negative base, reject, partial payment, overpayment, cash-book signs, inclusive rounding and payroll states separately. Validate oracles with accountant/HR reviewer, and trace against authoritative policies for intended release jurisdiction at the owning phase.
- Verify traceability and scope of release claims. Where candidate checks are not run or authority absent, record NOT_RUN/BLOCKED. Archive and documentation QA do not qualify the application.
- Use frontend screenshot comparison for approved usability workflows, alongside API-to-screen parity. Record language/theme/design changes as proposed scope if beyond approved scope.

## v1.1 continuity and commercial UI qualification

Apply the two supplied v1.3.7 feeders, actual approved instructions/code pins, current source and dependency/bypass inspection, fresh sanitized code-only Repomix coverage and SHA-256. Developer execution distinct from independent reviewer reproduction. Existing completion report links product/phase, accepted predecessor, tested SHA and evidence commit, relevant modules/patterns, commands/fixtures, applicable invariants/root-cause tests, accepted limitation/gaps and decision owner. Reconcile before next phase; no extra report/gate. Isolated future implementation only with separate explicit owner authorization; no merge/release until accepted predecessor reconciliation and mandatory rerun.

| UI control | Concrete proof in existing phase evidence |
| --- | --- |
| UI-01 task clarity | Real authorized persona completes next job |
| UI-02 backend truth | API/DB and financial scope/values match screen |
| UI-03 hierarchy | Essential first view and intentional detail |
| UI-04 states | Loading/empty/error/denial/partial/stale not success |
| UI-05 responsive/accessibility | Keyboard/focus/labels/width, monetary readability, approved RTL |
| UI-06 references | Actual permitted source/date and Adopt/Adapt/Reject or justified fallback |
| UI-07 continuity | Regression of accepted role tasks and transition map |
| UI-08 real evidence | Actual app captures at tested SHA; synthetic data |
| UI-09 consistency | Existing shared components/tokens and context |
| UI-10 maturity | Original task-first visual system, no proprietary copying |
| UI-11 firewall | Actual diff to approved requirements; no image-driven scope change |

UI reviewer PASS/PASS_WITH_LIMITATIONS/CORRECTIONS_REQUIRED/NOT_APPLICABLE as appropriate. Mandatory checks PASS/FAIL/BLOCKED/NOT_RUN. No separate visual approval or fake evidence; actual final qualification reconciles optional gaps; separately authorized correction only afterward. Required current defects fixed now.


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
