# ProBookz invariants and review guardrails

## Mandatory engineering and review safeguards

| Invariant | Rule | Required proof |
| --- | --- | --- |
| PB-I01 Scope | Tenant selection through authenticated membership and server-enforced role and plan; protect raw queries, exports, tenant files, jobs and support access | Two synthetic tenants, access revocation and role/module checks with PostgreSQL and actual file operations |
| PB-I02 Financial integrity | Decimal money, versioned approved policy, immutable original results and explicit status-specific calculation | Golden financial checks, independent workbook, full API/persistence/UI and report reconciliation |
| PB-I03 Atomicity | Money, numbering, allocation, reconciliation and required audit changes converge after retry or partial failure | Test duplicate, concurrent numbering and fail/rollback outcomes on real PostgreSQL |
| PB-I04 Correctability | Approved adjustments or reversals reference original event and retain author, reason and amounts | History and before/after report comparison; unauthorized direct mutation rejected by design |
| PB-I05 Retention and access | Private documents, redacted logs, explicit request scopes, expired/revoked shares and validated backups | Restore DB plus document inventory. Synthetic examples only in public review |
| PB-I06 Policy and compliance ownership | Accountant or HR reviewer approves tax/payroll policy and regulatory basis, version and effective date | Rule decision record, evidence and scoped acceptance for intended deployment |
| PB-I07 Migration fidelity | Source snapshots read-only, tenant mapping deterministic, imports dry-run first, track rejects, documents and balances | Rehearsed recovery, running totals and owner roll-forward signoff |
| PB-I08 UI and scope | References guide presentation inside approved scope; correction does not adopt incompatible Basic or older behavior blindly | Actual role journey, approved parity decision, exact diff and contract linkage |

Use separate approved instructions/governance repository and application repo. Record both URLs, exact instructions SHA, accepted predecessor code SHA, tested SHA, evidence commit and merge/reference SHA if different. Review actual source with fresh sanitized bounded Repomix and include coverage, exclusions and digest; no nested archives, data, secrets, live invoices, ID docs, payroll details or raw customer backups. Start only the authorized phase. Scope, sequence, framework, schema, access, integration or policy changes require same-post owner approval before implementation.

Run local checks and inspect the outgoing diff. Commit safely and group related code/checks/evidence in one review-ready push where practical. Diagnose CI failures before another push. Maintain canonical GAP_REGISTER.csv for evidence-backed implementation and UI gaps. Fix in-scope critical safety/correctness defects or block dependent work. Log unresolved customer business questions separately with decision owner, approved fallback and gated capability. Reconcile final gaps and decisions at final release; proposed corrections have their own approval. No checks claimed from screenshots alone.

## v1.1 engineering controls

FDE_EXECUTION_ACCELERATION_AND_CONTINUITY.md applies within master/companion/current phase; no additional approval gate. Apply EAA to use typed config, shared components, measured ORM/index/volume, operational longevity and simplest maintainable architecture. Root cause/invariant and affected paths carried forward with regression in owning phase. No speculative microservices/cache/Dapper/queue. Keep/repair/replace actual source only after rights and P00 decisions; old UI and results not an oracle.
Set 02 FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md applies progressively in-scope only; task first, actual backend data and authorization, meaningful states, accessibility, no proprietary layout copying, no concept-driven schema/API/security/workflow/feature changes. Log nonblocking ideas for actual final-stage reconciliation; correct required acceptance defects now.
Ziyabo Google Classroom communication/review plus approved GitHub code/instructions/evidence repository. Preserve exact pins and code-only sanitized scoped Repomix coverage/hashes; reviewer inspects actual source and tests. No unauthorized source/PII public. Separate customer queue/gap register. Future phase plan only by default; separately authorized isolated provisional code needs reconciliation and rerun, no merge/release or inferred acceptance.


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
