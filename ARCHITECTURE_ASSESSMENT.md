# Architecture boundary assessment (P01)

The review asked for an assessment, not a rewrite. The target stays one application with clear layers.

## What is there

| Project | Content | Judgement |
| --- | --- | --- |
| `ProBookz.Domain` | Entities, statuses, roles, plans | Independent. Keep |
| `ProBookz.Application` | Ledger, HR and money calculations as plain functions over loaded data | Good base, testable without a database. Keep and extend |
| `ProBookz.Infrastructure` | Database context, migrations, `ReferenceGuard`, row security, ledger loading | Keep. Loading is too broad (GAP-030) |
| `ProBookz.Api` | Routes, sign-in, and also business rules, money checks and saving. All 14 files in `Features` use the database context directly | Keep and repair (GAP-029) |

## What P01 placed in one shared place

| Rule | Place |
| --- | --- |
| Membership, role and plan on every request | `SessionMiddleware`, `RequireRoles`, `RequireModule` |
| Ids must belong to the same business | `ReferenceGuard`, at every save |
| Separation of businesses in the database | Row security, migration `TenantRowSecurity` |
| Who may change an approved entry | `Db.MayChange` |

## What moves later, and when

| Part | Today | Move to | Phase | Gaps |
| --- | --- | --- | --- | --- |
| Amount, discount, VAT and credit checks | Different in `CreateAsync` and `BulkAsync` | One set of rules in Application, used by every entry route | P03 | GAP-002, 018, 029 |
| Rounding and invoice totals | `InvoiceService.Totals`, screens | Application, with approved expected figures | P03 | GAP-019, 032 |
| Quotation conversion and repeated saves | Several saves without one lock | One use case in one transaction, with a unique rule in the database | P03, P04 | GAP-013, 027 |
| Approval, rejection, reopening | Routes in `SalesEndpoints` | One use case with audit | P04 | GAP-012, 014, 021, 031 |
| Reports | Load all rows of a business | Queries for the needed period and totals | P03 onward, P11 | GAP-030 |

## Rules for the next phases

- A route reads the request, calls a use case and returns the answer. New money rules do not go into a route.
- Move a rule only when its phase changes it, with tests before and after.
- No repository layer, no extra services and no microservices only for a pattern.
