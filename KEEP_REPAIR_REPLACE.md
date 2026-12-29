# P00-W04: keep, repair or replace

**Proposal for the project lead. Nothing here is approved.** Keep all five parts as the starting point and repair the points listed. No part needs replacing on this evidence.

- Source: `ProBookz_SaaS_Source_Baseline_v1.0.0.zip`. The ZIP names no Git commit, so this is **not** a run of commit `f789e2ae`.
- Link to the commit: 74 of the 75 source files in the submitted Repomix match this ZIP in text. `web/package-lock.json` was left out of the Repomix.
- Tools: Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, PostgreSQL 16.16 (the instructions name 17).
- Data: synthetic only, in a throwaway local database. Date: 2026-12-28.
- The app code was not changed.
- Build passed with 9 warnings. 29 of 29 tests passed. The web app built. See `evidence/P00_component_probes/environment_and_build.txt`.

| Part | Proposal | What worked | Repair before relying on it | Phase | Lead decision | Date |
| --- | --- | --- | --- | --- | --- | --- |
| Shell (menu, routes, screens) | **KEEP and REPAIR** | Menus follow plan and role. Business switching exists. A nine-digit amount stayed on one line at three widths. | Broken alert links, no staff reminder screen, no search, and a misleading question in Quick entry (GAP-010, GAP-024, GAP-025, GAP-026) | P01, P04, P07, P09 | | |
| Module APIs | **KEEP and REPAIR** | Staff were refused approval, profit, VAT and audit. 40 parallel invoices got 40 numbers. | Adding an invoice line fails; edit rights; double conversion; bulk checks; approval log; blank customer; package with a known vulnerability (GAP-003, GAP-004, GAP-011, GAP-012, GAP-013, GAP-014, GAP-018, GAP-021, GAP-022, GAP-023, GAP-027, GAP-029, GAP-031) | P01, P02, P03, P04 | | |
| Core ledger | **KEEP and REPAIR** | 43 of 43 workbook runs match. Balances are calculated, not stored. | P7, negative tax and invoice VAT rate after decisions (GAP-001, GAP-002, GAP-019), and one rounding rule (GAP-032). Every report loads the whole business, so test speed at real volume (GAP-030) | P03, P08, P11 | | |
| Tenancy (separate businesses) | **KEEP and REPAIR** | Another business could not read or change records, invoices or files. | Foreign cash book ID accepted; no row-level security; pay data visible to staff (GAP-015, GAP-016, GAP-017) | P01 | | |
| File stores | **KEEP and REPAIR** | PDF round trip gave the same bytes. A false PDF and a file over 10 MB were refused. Another business was refused. | Files are not in the backup; role rules for files (GAP-020, GAP-022). Files sit in the PostgreSQL database, so confirm size and hosting | P07, P12 | | |

GAP numbers are explained in `GAP_REGISTER.md`.

## Main source files

| Part | Files |
| --- | --- |
| Shell | `web/src/App.tsx:15`, `web/src/App.tsx:77` |
| Module APIs | `api/src/ProBookz.Api/Features/`, `api/src/ProBookz.Api/Features/InvoiceService.cs:22` |
| Core ledger | `api/src/ProBookz.Application/Ledger/Ledger.cs:21`, `api/src/ProBookz.Infrastructure/LedgerLoader.cs:10` |
| Tenancy | `api/src/ProBookz.Infrastructure/AppDbContext.cs:134`, `api/src/ProBookz.Infrastructure/AppDbContext.cs:153` |
| File stores | `api/src/ProBookz.Api/Features/FileEndpoints.cs:16`, `api/src/ProBookz.Domain/Entities/Files.cs` |

## Documents that do not match the source

| Document | It says | The source shows |
| --- | --- | --- |
| `README.md` | The first migration is not generated yet | The migration `Initial` is present and ran |
| `README.md` section 10 | P4 is still open | Section 12 says it is decided, and the app includes the fee |
| `docs/ARCHITECTURE.md` | Row-level security is a second guard | 0 of 50 tables have it |

## Still open

- Source ownership and reuse rights: **PENDING** (PB-D01, PB-Q63).
- The source and database of the old live system were not supplied. No live migration is implied.
- The accepted scope for P01 must be written by the project lead.

## Approval (leave blank until signed)

| Role | Name | Approved parts | Accepted P01 scope | Date |
| --- | --- | --- | --- | --- |
| Project lead | | | | |
| Code owner | | | | |
