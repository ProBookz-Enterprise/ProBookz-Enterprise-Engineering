# P01 · Application shell, tenancy and permission foundation

Stand up private multi-company SaaS and familiar work navigation.

Witness: Technical lead and tenant owner. Boundary: No money posting or live customer invite.

Entry: Accepted P00, fresh scoped actual-source Repomix at accepted starting SHA, governing instructions SHA and project-lead authorization for P01.

## Authority and mandatory feeders

Proposed phase post. Provide approved instructions repository URL/SHA, application repository starting and final tested SHA, Google Classroom phase thread link, predecessor acceptance and bounded source Repomix. Use Set 01 Product Bible, decisions, adoption inventory and scope. Use Set 02 architecture/UI/finance/migration contracts and P01_Feeder.md, Set 03 safeguards and Set 04 P01_Validation.md plus golden fixtures. Verify actual relevant source and dependent paths before changing code.

## Ordered implementation sequence

1. **P01-W01 · PB-R01-01 / PB-V01-01 — Verify auth and tenant membership.** Retain usable identity flows, require verified tenant membership and role checks at API, queries and file boundary. Retain postgreSQL role matrix, response and state evidence.
2. **P01-W02 · PB-R01-02 / PB-V01-02 — Enforce plan and administrative scope.** Separate tenant owner, staff/finance, limited personal views and platform admin roles; resolve Basic and Full entitlements explicitly. Retain role and plan fixture, grant/revoke and audit tests.
3. **P01-W03 · PB-R01-03 / PB-V01-03 — Stabilize the shell and configuration.** Preserve the workflow navigation with authenticated business selection, dashboard shell and visible role context. Move live credentials to approved configuration. Retain actual screenshot, component/API mapping and config review.
4. **P01-W04 · PB-R01-04 / PB-V01-04 — Pin persistence and auditable foundations.** Review existing EF migration and tenant indexes; record health and persistent audit writes with approved roles and immutable links. Retain migration logs, constraints, health and audit checks.

## Planned acceptance checks

| Requirement | Validation | Expected | Evidence |
| --- | --- | --- | --- |
| PB-R01-01 | PB-V01-01 | Two synthetic businesses cannot read or mutate each other's records. Revoked and expired access is refused. Document test environment. | PostgreSQL role matrix, response and state evidence |
| PB-R01-02 | PB-V01-02 | Server denies modules outside entitlement with truthful navigation. Admin activity is attributable and scoped. | Role and plan fixture, grant/revoke and audit tests |
| PB-R01-03 | PB-V01-03 | No mismatch between active organization and displayed data; unauthenticated and unknown tenant states have useful errors. | Actual screenshot, component/API mapping and config review |
| PB-R01-04 | PB-V01-04 | Fresh install and upgrade replay work on PostgreSQL; audit contains correct tenant/actor; baseline application evidence is reproducible. | Migration logs, constraints, health and audit checks |

## Demonstration and regression

Inspect actual two-tenant authentication, plan validation, file and API scope. No RLS claim without PostgreSQL evidence.

## Copyable implementation prompt

```text
Act as the ProBookz FDE for P01: Application shell, tenancy and permission foundation. Begin with the approved instructions SHA and actual starting source/Repomix and test evidence. Summarize intended affected paths, role tasks, decision dependencies and the ordered work items above before edits. Implement only this approved phase: Stand up private multi-company SaaS and familiar work navigation. No money posting or live customer invite. Apply Work Item IDs and acceptance checks exactly as written. Source availability never establishes production readiness. Preserve documented inputs, accounting scope, tenant and role checks and accepted outcomes. Treat reference images or layouts as presentation guidance within approved scope only. Do not transfer unidentified legacy defects or authorize new schema, work stages, business rules or integrations from a visual reference. Ask the project lead in the Google Classroom phase thread before any material phase split, architecture, contract, data or scope change. Keep financial truth derived from approved independent examples and actual executed evidence. Commit locally as needed. Run relevant checks locally, review outgoing diff and group related code, tests and evidence in one review-ready push when practical. Diagnose CI failures before pushing again. Follow required repository checks and approvals. Run relevant validation and previous regression, record test environment and evaluated source SHA, and collect fresh bounded Repomix with omissions and hashes. Read Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md and Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md and 05_Role_Workspaces_and_Transition_UX.md. UI applicability: IN_SCOPE — progressively improve approved current UI only. Apply added work below only as authorized; GATED scope requires explicit decision. Consolidate blockers and reuse applicable accepted patterns and root-cause regression. No future phase implementation by default; separate explicit bounded provisional experiment only on isolated branch and reconcile/retest against accepted predecessor. No unauthorized image-driven changes. Capture real evidence, exact source pin and compact continuation context in existing report. Submit evidence and gap/customer-queue updates. Wait for explicit next-phase authorization.
```

## Source-first review and closure

Review actual approved instructions, predecessor and tested source, affected direct/indirect call paths, negative cases, assertions and evidence metadata. Record both repository pins, clean/adopted source, exact test commands, results, skipped or blocked checks, Repomix source coverage, important differences, reviewer outcome and approval record. Distinguish owner-reported, runtime reproduced and design-only input. For each blocked customer question, record governing decision owner and conservative fallback or NONE. Reconcile product gaps in the CSV. Release and financial signoffs are separate from code merge or draft approval.

## v1.1 customer and RealRails v1.3.7 overlay

Retain all original phase work items. The added items below apply after pack and phase approval; GATED needs explicit scope decision; unknown finance or authority policy blocks affected checks. Read Set 01 06_Customer_Perspective_and_Scope_Reconciliation.md and Customer_Evidence_Reconciliation.csv; Set 02 05_Role_Workspaces_and_Transition_UX.md and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md; Set 03 FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md; Set 04 Customer_Clarification_Trace.csv and phase validation.
**Candidate evidence:** PB-R007; PB-R008; PB-R009; PB-R010; PB-R011; PB-R012; PB-R013; PB-R135; PB-R136; PB-R137; PB-R138; PB-R139; PB-R140; PB-R141; PB-R142; PB-R155; PB-R156; PB-R157; PB-R158; PB-R159; PB-R160; PB-R161; PB-R162; PB-R163; PB-R164; PB-R165; PB-R168; PB-R169. **Questions:** PB-Q46; PB-Q49; PB-Q57. **UI applicability:** IN_SCOPE — progressively improve approved current UI only. Actual source and previous accepted scope control. No reference-only source or unauthorized functionality. Optional UX gaps register-only; fix required defects now. Plan later phases while review pending; no future implementation except separately authorized isolated provisional experiment with reconciliation and rerun.

## Added ordered work and acceptance

**P01-W05 · PB-R01-05 / PB-V01-05 — Original role-first shell and transition navigation** (CORE)

- Implementation: Provide task-based navigation for Staff, Manager, Finance, Owner and Platform Admin; authorized global search and New Entry routes are discoverable, only enabled when the capability exists. Establish shared original responsive visual language and persistent tenant context.
- Acceptance: Role-specific task walkthrough; direct API denied for unauthorized modules; search results scoped; no fake dashboard values, stale success or unauthorized features.
- Evidence: Role/browser proof, design tokens, keyboard and negative checks

**P01-W06 · PB-R01-06 / PB-V01-06 — Localization foundation** (CORE)

- Implementation: Externalize UI strings and format AED numbers and dates consistently; implement locale-aware layout and output rendering boundaries. English and Arabic website evidence is not proof of all backoffice translations; backoffice English/Arabic RTL enablement and document languages require PB-Q49. Malayalam/Hindi remain decision-gated.
- Acceptance: No broken labels or truncation; stable canonical amounts and dates across locale; when Arabic is approved, representative RTL and exported documents checked, locale does not change accounting or permissions.
- Evidence: Resource inventory, locale fixture, actual browser/PDF tests or scoped BLOCKED

## Classroom handoff
Post exact approved instructions/code repository pins, tested SHA, accepted predecessor, actual evidence, code-only sanitized scoped Repomix plus coverage/hash, gaps and customer queue links in assigned Google Classroom thread. GitHub stores approved code and instructions/evidence. Reviewer independently inspects actual paths, diff, dependencies and evidence before phase acceptance. No public proprietary source/customer data absent permission.


## v1.1.1 binding transition acceptance gates (proposed; NOT_RUN)

These gates strengthen existing work items; do not create new feature scope or bypass v1.3.7. Read before executing the ordered work above.

- ST-02: Before affected UI implementation use Set 02 06_Actual_Screen_Reference_and_Transition_Protocol.md and Screen_Reference_Intake.csv; obtain authorized captures or approved fallback, compare task sequence and original design, record actual role evidence and gap disposition.
