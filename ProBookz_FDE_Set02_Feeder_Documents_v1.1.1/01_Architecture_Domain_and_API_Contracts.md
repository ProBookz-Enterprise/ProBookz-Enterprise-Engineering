# Architecture, code anchors and data contracts

## Current anchors and target shape

| Seam | Candidate path | Delivery decision |
| --- | --- | --- |
| Composition and authentication | `api/src/ProBookz.Api/Program.cs`, `Auth/`, `Common/Common.cs` | Retain as candidate. Review authentication, tenant scope, plan restrictions and externally visible boundaries. Health returns app liveness; DB readiness to be verified separately. |
| Arithmetic and reports | `ProBookz.Application/Ledger/Ledger.cs`, `Ledger.Assets.cs`, `LedgerSnapshot.cs` and `ProBookz.Infrastructure/LedgerLoader.cs` below api/src | Use as initial calculation seam. Capture normalized input, scope/date and immutable effect outputs. Profile full snapshot loading before changing query strategy. |
| Invoice and money writes | `ProBookz.Api/Features/InvoiceService.cs`, `MoneyService.cs`, corresponding Sales/Money endpoints | Trace work, posting, allocation, report and audit effects; centralize boundaries only when evidence requires it. |
| Tenancy and numbers | `ProBookz.Infrastructure/AppDbContext.cs`, initial migration, `NumberService.cs` | Observed EF tenant filters and numbering seam. Architecture RLS wording is a design claim until DB policies are proved. Define safeguards and tests for all read and write paths. |
| Navigation and screens | `web/src/App.tsx`, `web/src/pages/{Sales,Money,Reports,Office,Hr,Admin}.tsx` | Preserve first-pass task order, posting/printing and user vocabulary. Use authorized design assets. |
| Files and data transfer | `ProBookz.Api/Features/FileEndpoints.cs`, `DataEndpoints.cs` | Existing docs describe PostgreSQL file bytes and JSON data export without attachments. Validate and provide a separate attachment backup/recovery scope before pilot. |

Keep ASP.NET Core, React/TypeScript, EF Core and PostgreSQL as the initial candidate. Prefer modular application, explicit DB transactions and tested migration; no new queue, microservice or store unless a measured operational need justifies it. Azure layout in source is a deployment proposal. Provisioning choice follows approved hosting, resilience and budget decision. Use secure configuration for each environment; separate copies for development, test, pilot and eventual production. Retain current approved live platform independently.

## Domain contract and posting

| Record | Identity and lifecycle | Control |
| --- | --- | --- |
| Tenant, membership, subscription | Tenant plus authorized user grant; plan and activation/expiry | Scope API and DB, deny unknown, audited role/plan changes |
| Party, service, price rule | Scoped customer/agent/staff/referrer, service rate/step revision | Stable identities, backdated setting decisions, no reuse of mutable master values in posted historical output |
| Work line and invoice | Stable source line, invoice identity, entry route, approved states, posting and recognition dates | Decimal amount categories, status, snapshot, exact revision, unique document number |
| Money movement, allocation, expense | Direction, party/book pairs, linked invoice or original event, independent effect ID | Transaction-level atomicity, idempotency scope, preserve original and reversal evidence |
| Bank import/reconciliation | Source references, bounded batch/checkpoint, statement match state | Unmatched and duplicate remain visible; no second movement from matching |
| Documents and payroll | Scoped ownership, file/actor/state and private metadata | Restrict access, size and content checks, retention and evidenced restoration |
| Report evidence | Tenant, period, policy, close state, source inputs, report artifacts | Reproduce or explain intentional accounting deltas |

Current route families under `/api/v1` are source discovery anchors; preserve current supported callers until an approved contract revision. Treat routes with hidden links or mock UI states as unqualified until exercised. API must independently validate company, role, amounts, date, currency, state edges and object ownership. Proposal for new commands: idempotency by tenant/action/intent, reject the same key reused with changed payload, Decimal values and approved precision, exact version/conflict handling, bound lists/exports, source date and confirm GET/print totals with stored truth. Where a transaction touches header/lines/effects/allocations/number/audit, agree atomicity and recoverability at database level. Never silently recalculate earlier transactions under new settings.

## v1.1 bounded domain and API contract extensions (not asserted existing routes)

| Boundary | Canonical contract |
| --- | --- |
| Party and rates | Tenant-scoped company/customer/group/PRO/employee/agent/staff/referrer relationships, effective date and archive retention. Service/rule versions and exact decimal, explicit precedence or reject conflict; snapshot chosen rule. |
| Batch capture | Template/version, input hash, draft/row index, normalized validated rows, exact preview, selected rows, result/reject; archive deletion separate from financial reversal. |
| Approvals | TXN/BILL identifiers, business/submitted/approval/actual work dates; actor, role, row set, expected version, stage, audit, lock/reopen correction. |
| Quote/invoice/work | Quote neutral; one-time conversion, per-line service and pass-through, frozen VAT/rule, independent invoice/payment/work states, due vs expiry, approved cutoff. |
| Money/report | Canonical signed server events and allocations, independent agent payable/receivable, staff custody and referral snapshots; report scope/version/date/currency/approval. |
| Custody | Physical original, owner, holder and immutable receive/transfer/return event; digital file separate and private. |
| Portal/enquiry/Hub/CMS/feedback | GATED; grants/revoke, tenant routing, private draft/public allowlist, audited read-only support, no real outbound effects. |
| Localization | Stable IDs/canonical amounts and dates; locale resource/UI and approved output only, not formula. |

Use existing .NET/EF/React modular boundaries if characterization supports. Actual paths/migrations/DTOs must be traced to authorized source before implementation. Avoid speculative future schema/services. For each material contract verify scope, DB constraints, failure/idempotency, migration, actual tests.
