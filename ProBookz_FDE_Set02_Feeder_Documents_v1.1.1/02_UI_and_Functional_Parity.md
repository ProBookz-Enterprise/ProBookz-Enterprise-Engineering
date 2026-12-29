# UI and functional parity

## Functional parity feeder

Use customer-authorized references to preserve step order, data entry vocabulary and recognizable task grouping. Obtain explicit permission for reuse of proprietary visual assets. Existing guide/offline artifacts describe workflow, source screens define candidate behavior, and the approved Product Bible defines implementation. Screenshot/reference artifacts do not authorize feature, permission, data model or logic changes; review actual diffs for unsolicited changes.

| Persona / journey | Source entry and witness | Accepted outcome / evidence | Failure case |
| --- | --- | --- | --- |
| Staff, daily transaction | App Quick Entry, Bulk, Work Items, Data Pool and candidate Sales pages | Same normalized amount and reviewed status with browser walkthrough, exact record and invoice | Rejected work, missing fields, blocked credit, authorization |
| Accountant, settlement | Payments, receipts, agent and cash book statements | Partial allocation and correction give same balances in UI, API and reports | Duplicate submit, overpayment and stale state |
| Customer operator, expiries | Companies, Employees, document tracker and portal/reference | Tenant-scoped customer docs, expiry and statement share per accepted scope | Cross-tenant file, revoked link or expired document |
| Finance, period review | VAT, P&L, referrals, bank import, cards and audit | Reconciled rows and report filter/evidence | Stale export, unapproved correction and filtered reject |
| HR, payroll and cheque review | Office and HR candidate views | Approval hierarchy and signed ordinary payroll/cheque case | Payout replay and wrong-role access |
| Owner, licensing and migration | Plan, team, opening setup, backup | Distinguish SaaS Basic/Full and separate legacy Basic; qualified migration | Suspend/revoke, conflicting IDs and expired trial |

Keep first release navigation, error, loading, status and empty states understandable on desktop and narrow browser, with focus/order and readable decimal signs. Capture original role journeys in P00. Record Adopt/Adapt/Reject against authorized references, and check actual screen/API parity in owning phases. The archive is not a visual approval proof.

## v1.1 UI continuity

Use 05_Role_Workspaces_and_Transition_UX.md, UI_REFERENCE_REGISTER.csv and FDE_UI_UX_QUALITY_AND_VISUAL_DIFFERENTIATION.md. Independently design task-led screens, preserve approved sequence and terms, shared components and truthful role states. No image-driven schema/API/security/business-rule changes or additional features. Actual UI/role evidence required; no pixel parity. Optional gaps go to final-stage register.


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
