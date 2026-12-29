# FDE Execution Acceleration and Engineering Continuity

**Reusable feeder — RealRails v1.3.7 (adapted from FDE Core Team Edition v1.2)**

## 1. Purpose and authority

Accelerate delivery through preparation, reuse, reliable AI context, focused correction and evidence automation, not by weakening engineering or accountability. This feeder runs within the normal authorized phase workflow, not as a new approval process or an unattended autonomous agent.

Read it at onboarding and at each authorized implementation/review phase. Read the approved Product Bible, phase post, relevant feeders and guardrails, accepted decisions, previous phase closure, actual source and fresh sanitized Repomix. Resolve material contradictions with the accountable lead before affected work. Project-specific instructions remain authoritative; this feeder cannot authorize scope, architecture, schema, interfaces, business rules, deployment, customer data access or future-phase implementation.

For ongoing projects, introduce this feeder at the next applicable phase with lead approval; do not regenerate accepted sets, reopen accepted phases, or force a branch or repository restructuring. Preserve project-specific controls, including any read-only transactional-source boundary, security rules and approval requirements.

## 2. Prepare the whole product once; execute the authorized slice

- At entry, understand the business outcome, users, end-to-end journey, all available phases and their dependencies. Use approved documents as they become available; do not generate unapproved later sets. Identify cross-phase dependencies and consolidated clarification questions in the existing decisions/assumptions register. Ask only for decisions that materially affect correctness, scope, authority or risk. Continue independent, approved work when possible.
- At each phase start, reconcile requirements, source baseline and acceptance checks. Identify relevant existing modules, patterns, interfaces, migrations, security boundaries, tests and known findings. Prefer reuse and a small coherent change over a rewrite or speculative abstraction.
- While a phase is under review, prepare the next phase's reading, plan, test scenarios and dependency/clarification list. Do not implement, merge or claim completion of a future phase merely because its documents exist. Only if the lead explicitly authorizes an advanced fast-track experiment may implementation be prepared on isolated, non-production branches or worktrees. Identify the exact provisional base, assumed decisions, and affected dependencies; do not merge, release or treat provisional evidence as final. Reconcile and rerun the affected checks against the formally accepted predecessor before submitting the next phase. Each phase retains its own acceptance gate in the original order.
- Adapt effort to complexity and available evidence. A small low-risk change may need a short plan and targeted tests; a security, transaction, migration, integration, AI authority or cross-tenant change needs deeper inspection and negative/regression evidence. Do not omit any approved mandatory check or silently reduce the intended product.

## 3. Keep AI context small, current and verifiable

Use the existing phase report, tracker, decision log, gap register and accepted source as the source of truth. Maintain a compact execution-context section there; only create a separate `FDE_EXECUTION_CONTEXT.md` if multiple sessions or handoffs make it useful. Do not duplicate full documents, replace Repomix, or create a new reporting gate.

At each closure or handoff, record or link:
- product objective, current authorized phase, controlling document versions and accepted decisions;
- accepted predecessor, exact tested commit, evidence-only commit if separate, and fresh sanitized actual-source Repomix/checksum;
- relevant implementation patterns, module locations, commands, tests, fixtures, interface/security invariants;
- open defects, accepted limitations, deferred gaps and owner/milestone; next approved dependencies and unanswered questions.

At the next session verify these pointers against the actual repository and latest lead disposition. Treat old summaries as historical, not authoritative. Keep credentials, customer records, private conversation logs and unrelated artifacts out of context files and public evidence.

## 4. Work in a short engineering feedback loop

1. Identify what the authorized user can do after the phase and trace it to the approved requirement and acceptance checks. Reuse runnable checks and accepted components.
2. Plan the smallest meaningful source changes, identify foreseeable risk and affected regressions, and implement the approved slice. Batch independent local work safely; do not parallelize conflicting state, migrations, or shared-interface changes.
3. Reproduce a reported defect with a focused test or a recorded observable failure before correction where practicable; distinguish source-derived findings from proven runtime behavior. Identify root cause and correct it within the owner-approved scope. Re-run the reproducer and cumulative affected regression. If reproduction is impossible, disclose why, the evidence available, and the remaining uncertainty.
4. For every material review finding, identify the underlying invariant (e.g., authorization must bind capability to scope; repeat requests must not duplicate effects; background work must use authorized scope). Identify other affected current-phase paths and later owning phases. Correct current-phase required defects and record future-phase obligations for their original phase. Carry the relevant check into later phase prompts and actual regression tests. Do not preemptively implement future functionality.
5. Generate evidence as part of the actual execution: record commands, logs, real outputs, negative cases and representative running-application screens. Reuse the project's test and evidence scripts or extend them when useful. Do not invent passing results, conceal failures, or call unrun checks PASS. Review the outgoing diff, sanitize evidence, group related work into a review-ready push when practical, and record the exact tested commit and Repomix SHA-256. If a later documentation/evidence commit or merge changes runtime source, rerun impacted checks and regenerate the source evidence before closure.
6. Use the existing completion comment and reviewer workflow. The lead formally accepts the phase and authorizes its successor. Keep developer-executed evidence distinct from independently reproduced reviewer evidence. Reconcile a new accepted baseline before next-phase implementation or finalizing any explicitly authorized provisional preparation.

## 5. Handle gaps without delaying delivery

Maintain the project's existing gap register (default `docs/gap-analysis/GAP_REGISTER.csv` when no established location exists). Record unique IDs, phase, source/commit, impact, classification, lead disposition, owner, target milestone and closure evidence or NOT_RUN. Cross-reference rather than duplicate.

- Required current-phase acceptance defects and critical security/data-integrity problems: fix and validate now or stop/contain and escalate the affected work.
- Accepted limitations: keep open with the agreed qualification milestone and any operating restriction; do not claim production readiness before qualification.
- Optional UX/product/engineering improvements: record for actual final-stage reconciliation; do not implement outside authorized scope or create repeated approval cycles.
- Approved future work: retain in its owning phase; escalate a material architectural or scope dependency before editing.

Use established project classifications and report new/updated IDs or `NO_NEW_NONBLOCKING_GAPS`. A useful observation is not by itself a blocker. Do not treat a current required defect as an optional improvement.

## 6. Keep speed accountable to quality

Use existing timestamps, checks, review comments and tracker to identify waiting time, implementation/rework time, initial acceptance, repeated findings and meaningful regression coverage when available. Avoid new mandatory metrics or scorecards; never rank developers solely by phase count, LOC, test count or elapsed time. Preserve developer accountability: ask the engineer to explain the delivered business journey, decisive design choice, negative case and evidence during existing review/demo moments. AI can accelerate delivery, not replace domain ownership.

## Supporting phase-prompt clause

> Read the supplied execution acceleration and continuity feeder along with the controlling phase instructions and latest accepted baseline. Reuse existing patterns and evidence tooling, carry forward applicable review findings and tests, and consolidate material blockers. Implement only the authorized current phase; prepare later-phase understanding/plans without implementing them unless the lead explicitly authorizes isolated provisional work. Preserve every acceptance, security and integrity control. Capture real evidence, update existing reports/gap records, reconcile the accepted predecessor, and follow normal formal phase closure. No additional approval gate or reporting ceremony is created by this feeder.


## RealRails v1.3.7 integration — binding precedence

This reusable feeder is adapted from FDE Core Team Edition v1.2. Apply it under the complete RealRails master, companion and approved project instructions; it does not supersede any existing RealRails control. In particular:

- Keep the five reviewed sets, EAA and adaptive phase complexity, all mandatory validation and acceptance gates, invariant proof, external-action safety, earned autonomy and human authorization. Adapt only the effort and evidence depth to risk, never waive an applicable mandatory check.
- Preserve v1.3.6's pinned instructions/code revisions, fresh sanitized code-only scoped Repomix, SHA-256 coverage manifest, actual diff/dependency/bypass-path inspection, evidence levels and owner acceptance. Keep documents and continuity notes out of code-only snapshots. Use existing authorized repo topology and exceptions; no forced migration.
- Keep technical/UI/UX gaps in the existing authoritative governance register and customer/business-policy questions in the separate Customer Validation Queue. Use the existing classifications, fields, milestones and dispositions. Record additional useful details within existing fields or linked evidence, not mandatory schema changes. No new reports, approval gates or document set.

- Plan future phases without source changes by default. A fast-track implementation experiment is permitted only through a separate explicit owner authorization under existing change control naming the bounded work, provisional predecessor and isolation; no protected action, merge, release, final claim or bypass of original sequential phase acceptance. Reconcile code and governing instructions against the accepted predecessor and re-run affected and mandatory phase checks before submission. No blanket authorization follows from this feeder.
- Preserve the v1.3.5 safe-fallback/affected-work/mandatory-gate distinctions; do not invent policy or accept an unresolved mandatory requirement. Keep the existing status and evidence vocabulary, review report and acceptance decision.

