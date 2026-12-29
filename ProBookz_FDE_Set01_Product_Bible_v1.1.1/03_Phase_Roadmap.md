# ProBookz delivery roadmap

| Phase | Outcome | Witness | Boundary |
| --- | --- | --- | --- |
| P00 | Adopt and characterize the supplied SaaS | Project lead, technical lead and finance reviewer | Discovery, safe local characterization and defect decisions only. |
| P01 | Application shell, tenancy and permission foundation | Technical lead and tenant owner | No money posting or live customer invite. |
| P02 | Master data and opening balances | Tenant owner and accountant | No production opening balances without reconciliation approval. |
| P03 | Financial calculation engine and independent oracles | Finance reviewer | Synthetic cases only. Open P7 and negative-tax policy block affected conclusions. |
| P04 | Sales, invoices and daily work | Operations manager and finance reviewer | No automatic messaging or external transactions. |
| P05 | Payments, expenses and settlement | Accountant and office manager | No bank execution, gateway or automatic transfer. |
| P06 | Banking, cards, loans and reconciliation | Finance reviewer | Manual import and internal matching for the baseline. |
| P07 | Customer and document operations | Operations manager and data owner | No public data export or automatic messaging by default. |
| P08 | Reports, period control and tax evidence | Finance reviewer and accountant | No live statutory submissions or universal tax certification. |
| P09 | Office, cheques, HR and payroll | HR reviewer, office manager and finance reviewer | No real bank salary instruction without qualified payroll and approval. |
| P10 | Subscription operations and migration rehearsal | Data owner, SaaS operator and finance reviewer | No direct production source modifications or real cutover. |
| P11 | Security, performance and integrated regression | Independent reviewer and technical lead | No go-live based on test counts alone. |
| P12 | Cloud deployment and controlled pilot | Customer owner, operations lead and finance reviewer | Separate authorization required for production and customer data. |

Cumulative checkpoints. P00 verified source with an adopted starting commit. P03 calculation oracle and approved policy. P04–P06 reconciled core workflow. P07–P09 feature and report parity. P10–P12 migration, candidate qualification and controlled pilot. P00 adoption and all phase starts need explicit authorization.

## v1.1 additions to the existing phase order
| Phase | New customer-focused capabilities | Scope gates |
| --- | --- | --- |
| P00 | Reconcile customer evidence and source adoption decisions | Policy gates still apply |
| P01 | Original role-first shell and transition navigation; Localization foundation | Policy gates still apply |
| P02 | Model customer/PRO hierarchies and independent service-agent relations; Version catalog, fee and commission rule selection; Controlled opening balance workbench and settings | Policy gates still apply |
| P03 | Expand independent financial decision matrix; Separate document, work, approval and recognition time | Policy gates still apply |
| P04 | High-productivity daily Bulk Entry workspace; Maker/manager/CFO review and controlled locking; Quote, package, invoice line and work deadline journey | Policy gates still apply |
| P05 | Staff cash custody and independent counterparty settlements; Business expenses versus owner withdrawals | Policy gates still apply |
| P06 | Balance-only adjustments and reconciliation trace | Policy gates still apply |
| P07 | Physical original document custody; Customer portal service workspace; Website enquiries and manual follow-up; Business Hub provider and service directory | PB-R07-06; PB-R07-07; PB-R07-08 |
| P08 | Explain dashboard, statements and rankings from reconciled facts; Version referral eligibility and payments | Policy gates still apply |
| P09 | Staff reminders and follow-up lifecycle | Policy gates still apply |
| P10 | Bilingual website content management and publication; Tenant feedback and controlled support workflow | PB-R10-05; PB-R10-06 |
| P11 | Integrated user-experience and volume qualification | Policy gates still apply |
| P12 | Customer transition, pilot and handover qualification | Policy gates still apply |


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
