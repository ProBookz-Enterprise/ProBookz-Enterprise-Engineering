# P02 · Master data and opening balances

Establish governed setup for customers, agents, staff, pricing and cash books.

Witness: Tenant owner and accountant. Boundary: No production opening balances without reconciliation approval.

Entry: Accepted P01, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P02.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P02_Feeder.md, Set 03 safeguards and Set 04 P02_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P02-W01 · PB-R02-01 / PB-V02-01 — Set up parties and role-owned master data.** Retain customer groups and credit controls, agent settlement mode, staff and departments, and authorized updates. Retain party CRUD, permission and history scenarios.
2. **P02-W02 · PB-R02-02 / PB-V02-02 — Configure services and packages.** Implement approved pricing precedence, value rules and package steps with line overrides and actor audit. Retain pricing cases and saved line snapshots.
3. **P02-W03 · PB-R02-03 / PB-V02-03 — Initialize financial books.** Record opening cash/bank and liability balances, separate customer advances and agent payable/receivable, and confirm balances before applying. Retain opening control totals and audit.
4. **P02-W04 · PB-R02-04 / PB-V02-04 — Version operational policies.** Record warning/block modes, credit limits, approval and financial settings with effective dates and reviewer approval. Retain decision IDs, signed setting revisions and boundary tests.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R02-01 | PB-V02-01 | Invalid or cross-tenant references rejected; agent changes preserve history and privileges protect commission fields. | Party CRUD, permission and history scenarios |
| PB-R02-02 | PB-V02-02 | Customer/agent/default decisions match approved examples; old posted lines preserve price and commission snapshots. | Pricing cases and saved line snapshots |
| PB-R02-03 | PB-V02-03 | Known balances reconcile once, repeated import does not create another opening entry, edit trail retained. | Opening control totals and audit |
| PB-R02-04 | PB-V02-04 | Role access correct; status and rate changes affect only policy-authorized records; empty or missing settings explicit. | Decision IDs, signed setting revisions and boundary tests |

## Demonstration and regression

Confirm rule precedence, dates and role-owned opening balances. Basic versus Full decisions are a dependency.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P02: Master data and opening balances. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Establish governed setup for customers, agents, staff, pricing and cash books. No production opening balances without reconciliation approval. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R021; PB-R022; PB-R023; PB-R024; PB-R025; PB-R026; PB-R027; PB-R028; PB-R029; PB-R030; PB-R031; PB-R092; PB-R093; PB-R094; PB-R135; PB-R136; PB-R137; PB-R138; PB-R139; PB-R140; PB-R141; PB-R142; PB-R143; PB-R144; PB-R145; PB-R146; PB-R147; PB-R148; PB-R149. **Questions:** PB-Q21; PB-Q22; PB-Q37; PB-Q39; PB-Q62. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P02-W05 · PB-R02-05 / PB-V02-05 — Model customer/PRO hierarchies and independent service-agent relations** (CORE)

- Implementation: Separate tenant staff, customer accounts/groups, customer PRO representative, employee beneficiary, independent processing agents and referrers; one PRO can represent many companies. Maintain independent payable and receivable commission defaults; archive without losing history.
- Acceptance: Company/customer grouping and one-to-many PRO example maintain independent statements; archived party cannot be picked for new work but historical links remain; tenant crossing denied.
- Evidence: Master-data scenarios and role/API tests

**P02-W06 · PB-R02-06 / PB-V02-06 — Version catalog, fee and commission rule selection** (CORE)

- Implementation: Define service category, catalog alias, amount bands, agent-specific overrides, disabled defaults, rule precision and historical effective date; validate conflict and threshold edges. Keep automatic protected values server-derived; unapproved mappings cannot be posted.
- Acceptance: Below/at/above threshold and overlapping/malformed rule samples produce approved outcome or reject with reason; prior posted results unaffected by later changes.
- Evidence: Rule decision table, effective version snapshots, boundary checks

**P02-W07 · PB-R02-07 / PB-V02-07 — Controlled opening balance workbench and settings** (CORE)

- Implementation: Provide separate tabs for account types and common cutover date; enter/paste/import, validate mapping, preview exact version and Save All atomically; preserve prior batch log; owner corrections with audit. Store branded document identity, defaults and wording with versioning.
- Acceptance: Changed file/row invalidates preview, duplicate batch idempotent, partial failure leaves no effects, P&L excludes cutover entries, settings do not reprice issued invoices.
- Evidence: Preview/failure/replay evidence and independent book schedule

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
