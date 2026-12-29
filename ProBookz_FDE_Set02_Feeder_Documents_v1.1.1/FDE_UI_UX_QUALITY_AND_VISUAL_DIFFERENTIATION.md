# FDE Progressive UI/UX Quality and Visual Differentiation

**Reusable feeder — RealRails v1.3.7 (adapted from FDE Core Team Edition v1.2)**

## 1. Purpose, applicability and precedence

Improve customer-facing usability, visual coherence and product differentiation progressively, without disturbing delivered capabilities or delivery dates. Read this feeder in every phase that introduces or modifies a user-facing interface, including the existing final qualification/implementation phase. For a backend-only phase, acknowledge not applicable and proceed with the phase; do not invent screen work.

The approved Product Bible, current phase post, architecture, API/data contracts, security rules, accepted source, customer decisions and business acceptance checks control. Use UI references as inspiration for presentation choices only; they cannot authorize functionality. Mandatory reading is not a separate acceptance gate. Apply advisory suggestions with engineering judgment, adapt or skip where irrelevant, and use the existing gap workflow. No wholesale redesign, new phase, mandatory cosmetic deliverable or routine styling approval cycle is authorized.

## 2. Establish a product-specific visual direction

When generating the project's Set 02, include a short product-specific visual direction and phase-aligned focus in this feeder or link to its UI and user journey guide. Derive it from approved personas, actual task flows, interaction devices, information density, brand/assets and operating conditions. For an existing application, inspect the implemented shell, components, design tokens and representative screens using the actual accepted baseline before proposing changes.

Describe the intended experience, e.g., fast keyboard-first retail entry, readable evidence-centric operational investigation, or clear mobile field workflows, as appropriate to the product. Do not reuse an unrelated product's branding, terminology or identical layout by default. If references are available, identify the usability principle, not just the screenshot. Create original layouts and assets; references do not permit copying protected branding, artwork or proprietary interfaces. Use approved customer branding or a neutral original identity, not invented endorsements.

## 3. Priority and scope firewall

In order: (1) business correctness and transaction integrity, (2) security, privacy and authorization, (3) approved phase workflows and acceptance criteria, (4) task usability, (5) visual polish.

- Improve only approved screens and presentation surfaces affected by the current phase. Reuse the current stack, shell, components and tokens. Incrementally unify visual conventions when touching screens; avoid unrelated refactoring or a second design system.
- Do not change source-of-record boundaries, architecture, schemas, API/data contracts, permission policies, state transitions, calculations, data ownership, approved navigation/routes or business scope merely to match a reference or make the product look richer. Presentation code must never duplicate authoritative calculations or bypass server controls.
- No invented actions, metrics, screens, fields, charts, data, reports or integrations. Bind displayed values, available actions and state feedback to real backend capabilities. Never equate hiding a control with access enforcement or show an in-progress/failed operation as confirmed.
- Keep responsive rendering, request/query efficiency and portability; avoid unnecessary libraries, decorative animation, polling, repeated queries or heavyweight assets. If presentation work requires an unapproved underlying change, record the user need/impact in the existing gap register and obtain the applicable scope decision before implementing it.
- Preserve accepted workflows and artifacts, including historically posted records and internal identifiers. Product-facing terminology may be updated on in-scope surfaces only when consistent with approved domain language; do not silently change business semantics.

## 4. Progressive presentation and usability

Use task-appropriate layout, readable type and contrast, consistent spacing, component states and navigation grouping. Make the primary user action discoverable; keep meaningful secondary actions unobtrusive. Avoid decorative labels, redundant headings, filler copy and arbitrary visual density.

Keep real state distinctions visible: loading, empty, error, validation, permission denied, partial/stale/unavailable data, draft, pending and completed where applicable. Do not invent states or present missing values as measured zero. Present key business values and context (such as tenant/site/service, as applicable) consistently using approved contracts.

Preserve relevant keyboard, focus, input, barcode, search/filter, print/export and small-screen workflows. Prioritize efficient task completion rather than novelty. Check supported desktop and narrow layouts where applicable; do not claim accessibility compliance or supported-device coverage without evidence.

Use meaningful synthetic demonstration data reflecting the customer domain, realistic task flows and approved terminology. Preserve regression fixtures, unresolved customer decisions and historical records. Do not introduce business rules through synthetic values or expose real customer information, credentials or sensitive records in screenshots or public evidence.

## 5. Fit presentation improvements into phase delivery

For each relevant phase:
1. Identify the in-scope screens, role, representative task and accepted starting point in the existing implementation plan. Select suitable low-risk improvements from the project-specific visual direction. If no screen changes are approved, record SKIP with the reason.
2. Implement approved functionality, then improve the touched presentation surfaces incrementally. Inspect the diff for reference-driven scope drift and unintended changes to accepted screens, business contracts and role restrictions.
3. Run or reuse existing phase validation and affected regression checks. Review a real representative task on the running application where practical, including loading/empty/error/permission feedback and keyboard/narrow-layout behavior relevant to the affected task. A concept image, static mock or passing backend test alone does not prove UI completion. Record actual results and NOT_RUN honestly; do not invent a separate visual test suite or new gate.
4. Include representative screenshots/recording and a concise visual-change or SKIP note in the normal evidence tied to the tested commit, with gap IDs or `NO_NEW_NONBLOCKING_GAPS`. Record useful optional enhancements in the existing register rather than implementing them out of phase.
5. At the actual planned final stage, review the integrated user journey, visual consistency, readability, approved branding and actual remaining gaps using the existing qualification process. Reconcile optional gaps and implement separately approved post-stage corrections only; do not automatically reopen accepted screens or delay delivery for optional cosmetic work.

If UI work discovers a required functional/security/integrity defect or regression, use the existing current-phase corrective mechanism; the discovery source does not make it optional. Preserve all approved validation and release gates.

## Supporting phase-prompt clause

> Read the supplied progressive UI/UX feeder and the project's screen/visual direction for the approved current phase. Use actual accepted source, existing components and real backend data. Improve only in-scope screens progressively, applying relevant advisory practices with engineering judgment and preserving business rules, API contracts, security, performance, state transitions and accepted workflows. Do not introduce functionality, redesign architecture, or change scope to match design references. Record optional gaps, inspect the real representative task where practical, and include actual evidence in the existing phase completion comment. Skip if no approved UI work applies. No separate design approval or phase gate.


## RealRails v1.3.7 integration — binding precedence

This reusable feeder is adapted from FDE Core Team Edition v1.2. Apply it under the complete RealRails master, companion and approved project instructions; it does not supersede any existing RealRails control. In particular:

- Keep the five reviewed sets, EAA and adaptive phase complexity, all mandatory validation and acceptance gates, invariant proof, external-action safety, earned autonomy and human authorization. Adapt only the effort and evidence depth to risk, never waive an applicable mandatory check.
- Preserve v1.3.6's pinned instructions/code revisions, fresh sanitized code-only scoped Repomix, SHA-256 coverage manifest, actual diff/dependency/bypass-path inspection, evidence levels and owner acceptance. Keep documents and continuity notes out of code-only snapshots. Use existing authorized repo topology and exceptions; no forced migration.
- Keep technical/UI/UX gaps in the existing authoritative governance register and customer/business-policy questions in the separate Customer Validation Queue. Use the existing classifications, fields, milestones and dispositions. Record additional useful details within existing fields or linked evidence, not mandatory schema changes. No new reports, approval gates or document set.

- Keep existing RealRails commercial UI quality gate, screen contract, original design foundation, applicable reference input and Adopt/Adapt/Reject decisions, actual browser/role/negative-state evidence, accessibility and reference-drift checks. “Where practical” and SKIP apply only to genuinely non-applicable or unavailable advisory checks; record required unrun checks as NOT_RUN/BLOCKED and do not certify them.
- Improve presentation only as part of approved current-phase UI delivery. Once a screen is accepted, optional polish or newly discovered nonblocking ideas are register-only until the real final stage and separately approved correction; fix required defects and critical security/integrity issues under existing controls.

