# Engineering applicability assessment

Required foundations: tenant/role/plan scope, exact money, reliable posting, migrations, financial parity, audit, independent validation, private document handling and recovery. Required by named phases: versioned checkout and dual-repo FDE evidence; repeat-safe imports/postings and signed reconciliation; operational admin and portfolio risk review before pilot.

Start with one API and PostgreSQL, explicit config and existing React shell. Proposed hosting scale follows P11 measured capacity. Assess current ledger snapshot loading before query redesign. A separate integration service, microservices or broker require measured need and signed deviation. Automated payments, WPS bank handoff, statutory filing, online subscription, chat automations and any agentic AI functionality require separate approval when external financial or operational effects would result.

Pending production inputs: formal approval of design asset use, live source and schema, real transaction sample permission, policy owners, jurisdiction, document retention, workload and release ownership. Server side authorization is required irrespective of visual route availability. Any external action scope is denied by default.

## RealRails v1.3.7 EAA decisions

Known: multitenant SaaS, financial correctness, roles, documents, high-frequency entry. Actual first-year tenants/users, peak concurrency, data/attachment volume, retention and recovery budget UNKNOWN (PB-Q52/54/61); customer and technical lead confirm. Technical lead owns implementation decisions; finance owns money policy; data owner owns access. Revisit only for material changes. Deferred items require observed trigger and lead approval.
| Theme | Decision | Minimum approach/trigger | Phase/check |
| --- | --- | --- | --- |
| Shared tokens/components | REQUIRED_NOW | Multiple role workspaces; original compact theme and shared controls | P01 / PB-V01-05 |
| Editable tenant branding | LIGHTWEIGHT_NOW | Scoped brand/document identity; no theme editor | P02 / PB-V02-07 |
| Typed config/secret references | REQUIRED_NOW | Validated env/options, credentials outside runtime code | P01 / PB-V01-03 |
| Authorized config UI | REQUIRED_NOW | Business rules/version and permission/audit | P02 / PB-V02-04 |
| Provider adapter | DEFER_WITH_TRIGGER | Approved external provider contract required | P12 / PB-V12-05 |
| Shared abstractions | LIGHTWEIGHT_NOW | Canonical money, scope and tested second uses; avoid speculative abstraction | P03 / PB-V03-01 |
| ORM/indexes/query | REQUIRED_NOW | EF Core bounded scoped reads, plans and tenant indexes measured | P11 / PB-V11-03 |
| Dapper | DEFER_WITH_TRIGGER | Measured bottleneck after EF tuning; benchmark equivalent parameterized query | P11 / PB-V11-03 |
| Batching/streaming | REQUIRED_NOW | Bounded imports/exports, chunk lookups, retries; ~200 rows/day hypothesis, verify | P04 / PB-V04-05 |
| Caching | DEFER_WITH_TRIGGER | Measured repeated expensive reads + freshness and tenant invalidation | P11 / PB-V11-03 |
| Queue/background work | DEFER_WITH_TRIGGER | Measured slow work or failure isolation requires durable state | P11 / PB-V11-03 |
| Load/concurrency | REQUIRED_NOW | Agree realistic users, file/record volume, p95/errors, latency budget | P11 / PB-V11-03 |
| Backup/upgrade/restore | REQUIRED_NOW | Durable ledger and files, recovery, upgrade/rollback | P10/P12 / PB-V12-03 |
| Observability | REQUIRED_NOW | Correlation ID, sanitized logs and bounded metrics | P12 / PB-V12-01 |
| Multitenancy | REQUIRED_NOW | API scope, DB constraints, role/plan/attachment isolation | P01 / PB-V01-01 |
| AI in app | NOT_APPLICABLE | AI development assistance only; no agentic feature | N/A |
| External action governance | REQUIRED_NOW | No messages, publishing, payout or filing without authority; audit/dedupe | P07/P10/P12 / PB-V10-05 |
| CI/dependency security | REQUIRED_NOW | Reproducible builds, pins and real evidence | P00/P11 / PB-V11-01 |
| Simplicity/longevity | REQUIRED_NOW | Modular single service; no microservices/broker without actual evidence and approval | P00/P11 / PB-V11-04 |
