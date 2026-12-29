# P00-W05: customer mapping summary

All **176 candidates, 23 workflows and 30 screen families** are mapped. Nothing is approved by this file. Customer confirmation is "Not established" for every row.

| File | Rows |
| --- | --- |
| `CUSTOMER_PARITY_MAPPING.csv` | 176 |
| `WORKFLOW_PARITY_MAPPING.csv` | 23 |
| `SCREEN_PARITY_MAPPING.csv` | 30 |

- Source: `ProBookz_SaaS_Source_Baseline_v1.0.0.zip`. The ZIP names no Git commit, so this is **not** a run of commit `f789e2ae`.
- Link to the commit: 74 of the 75 source files in the submitted Repomix match this ZIP in text. `web/package-lock.json` was left out of the Repomix.
- Tools: Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, PostgreSQL 16.16 (the instructions name 17).
- Data: synthetic only, in a throwaway local database. Date: 2026-12-28.
- The app code was not changed.

## Result

| Class | Candidates | Workflows | Screens |
| --- | --- | --- | --- |
| PRESERVE: the app has it, keep it | 36 | 3 | 1 |
| GAP: missing or incomplete, or evidence is missing | 120 | 17 | 26 |
| SCOPE_DECISION: waits for one of the open scope choices | 17 | 3 | 3 |
| DEFERRED: later language, integration or handover decision | 3 | 0 | 0 |

| Found in the app | Candidates | Workflows | Screens |
| --- | --- | --- | --- |
| PRESENT | 35 | 3 | 1 |
| PARTIAL | 89 | 13 | 25 |
| ABSENT | 41 | 7 | 4 |
| NOT_COMPARABLE: a decision or customer data is needed first | 11 | 0 | 0 |

| How it was checked | Candidates | Workflows | Screens |
| --- | --- | --- | --- |
| RUN_IN_PART: the app was run for part of it | 34 | 10 | 10 |
| SOURCE_READ_NOT_RUN: only the code was read | 131 | 13 | 20 |
| NOT_RUN | 11 | 0 | 0 |

Each candidate row has its owning requirement, phase, evidence type, open questions and one source line. "Present" does not mean accepted. The owning requirement is the first one listed in Set 01. The links from workflows and screens to candidates use the shared video evidence numbers. PB-R054 has no matching screen number; it belongs with Work Items.

## Five scope choices (ST-01)

| Choice | What | In the app now | Status |
| --- | --- | --- | --- |
| SC-01 | Customer portal | Absent | OPEN |
| SC-02 | Website enquiries and WhatsApp follow-up | Manual enquiry list only | OPEN |
| SC-03 | Business Hub | Service guide and contact lists exist, inside one business | OPEN |
| SC-04 | English/Arabic website content | Absent | OPEN |
| SC-05 | Feedback and support across businesses | Absent | OPEN |

## Priorities the customer spoke about

| Need | In the app now | Requirement | Question |
| --- | --- | --- | --- |
| About 200 rows a day, with spreadsheet help | Typed bulk rows only, no import. Speed not tested | PB-R04-05 | PB-Q61 |
| Staff enter, manager checks, CFO gives final approval, then locked | Two approvals exist. No lock, and approved rows can be edited | PB-R04-06 | PB-Q17 to PB-Q19 |
| PRO people working for many companies; separate service agents | Agents have payable and receivable. No PRO-to-company structure | PB-R02-05, PB-R03-05, PB-R05-05 | PB-Q62 |
| Work due date is different from expiry; packages with steps | Both dates are stored. A package is only a list of priced lines | PB-R04-07 | PB-Q60 |
| Referrer with fixed or percentage commission | Both exist. P7 and rate history are undecided | PB-R08-06 | PB-Q28 to PB-Q30 |
| Business Hub | Basic lists only | PB-R07-08 | PB-Q59 |
| Website enquiries and manual WhatsApp | Manual list. No website intake or WhatsApp button on enquiries | PB-R07-07, PB-R10-05 | PB-Q50, PB-Q51 |

The call was paraphrased in Set 01 and not certified. Kasim still has to confirm the meaning.

## Source and reuse

Source ownership, reuse rights and publication permission are **PENDING** (PB-D01, PB-Q63). No old-system screens or code were copied for this work.

## Review (leave blank until signed)

| Role | Name | Decision | Date |
| --- | --- | --- | --- |
| Project lead | | | |
| Customer owner | | | |
