# P00 Component Disposition (Keep / Repair / Replace)

| Component | Recommendation | Reason |
|-----------|----------------|--------|
| UI shell (React + Vite) | Keep | Builds cleanly; login, settings, quick/bulk entry screens render and work. |
| Module APIs (ProBookz.Api Features) | Repair | Quick Entry and Invoices work, but Bulk Entry has JSON/Guid defect (GAP-003). |
| Core Ledger (ProBookz.Application Ledger) | Keep with Repair | 29/29 tests pass; negative VAT/discount behavior needs decision (GAP-002). |
| Tenancy | Keep | Tenant isolation verified between Alpha Traders and Beta Stores. |
| File stores | Keep (untested in P00) | Not exercised during P00 smoke; mark for later validation. |
| Build/security hygiene | Repair | Known vulnerable package NU1903, EF version conflicts, dev cert warning. |

Overall: Reuse baseline; repair defects identified in P00-W03; no rebuild required in P00.
