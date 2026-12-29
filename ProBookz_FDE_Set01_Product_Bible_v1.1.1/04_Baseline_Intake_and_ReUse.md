# Extracted baseline – ownership, evidence and adoption

Source `probookz.zip` SHA-256 `651095056faf30470e0fb6c4adadb3845d0c696780f688ed88922fd1cbf7f9bd`. CRC checked; 86 file entries. The standalone `ProBookz_SaaS_Source_Baseline_v1.0.0.zip` is the versioned implementation candidate with documented packaging differences. Workbook-derived scenario extracts and source inventories travel with it. This is a reported live/reference product and observed SaaS candidate; no claimed production parity.

| Evidence ID | Source material | Use and finding |
| --- | --- | --- |
| SRC-01 | `probookz-saas/api/ProBookz.slnx` and C# source | Candidate .NET 10 API, application ledger/domain, EF/Npgsql and xUnit tests. Initial migration present despite stale quickstart text in README. |
| SRC-02 | `probookz-saas/web/` | React/TypeScript/Vite route navigation and actual pages listed in Set 02. Locked frontend build reproduced. |
| SRC-03 | `ProBookz-Business-Guide.pdf`, §§1–21 | Familiar user journeys, money categories, actors, Basic edition distinction, worked examples. Business-policy claims require separate owner review. |
| SRC-04 | `ProBookz-CrossCheck.xlsx`, Summary, Problems found, Sales check, VAT check, PRO & group commission, Warnings | 28 labelled sales fixtures, VAT and referral cases. P1–P6 reported corrected; P7 pending. Extracted numerical expected values are historical examples. |
| SRC-05 | `ProBookz-Sample-Transactions.xlsx`, Sales, Payments, Expenses, Balances, Payroll, Office, Basic, Setup | Domain examples for test discovery and opening checks; original kept restricted. |
| SRC-06 | Full/Basic offline HTML and separate sample variants | Reference journeys and edition difference; use owner-authorized screenshot/setup. |
| SRC-07 | README and source-local run instructions/archive | Local build reports and prior decisions. Source readme describes absent live repository and cross-check scripts classified as missing inputs. |

| Candidate area | Starting decision | P00 or first owning evidence |
| --- | --- | --- |
| React shell and ordinary workflow paths | Keep as candidate, confirm with operations | Route walkthrough and approved parity deviations |
| PostgreSQL + EF Core structure | Keep as candidate, validate integrity/tenancy | Existing migration reviewed/reproduced and access matrix |
| Ledger functions and money/numbering services | Characterize and harden from evidence | T01–T28 differential, atomicity and exact runtime proof |
| Docs and legacy file import | Scope, verify and repair based on evidence | Export mappings, lease/retry, attachment proof and policy flags |
| Unsupported or contradictory behavior | Pending decision | Workbook/guide/code delta proof and owner disposition |

No original Git commit was supplied. Review source custody, baseline diff, build/runtime constraints, privacy/classification, original screens and financial semantics. Record original archive SHA, accepted initial Git SHA, instructions SHA, repo links, fresh scoped Repomix and package disposition before P01. Reuse or replace decisions must cite actual call paths and evidence.

## Independent engineering and continuity

Adopt only rights-cleared, characterized, maintainable components. Inspect actual source routes, ledger services, persistence, UI components, trust boundaries and migrations at P00; record keep/repair/replace decisions with evidence. Independent rebuild is allowed only through explicit lead baseline decision, not a wholesale copy or rewrite driven by images. No proprietary UI imitation. Existing defects are reproduction targets, not established root causes; do not inherit old financial logic because a demo appears correct. Current source, live migration exports and runtime were not independently inspected in this document revision; original source archive remains separate.
