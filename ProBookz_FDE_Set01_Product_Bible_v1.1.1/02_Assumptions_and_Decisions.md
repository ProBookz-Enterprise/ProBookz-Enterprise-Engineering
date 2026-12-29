# Owner decisions and customer validation

| ID | Decision | Owner | Dependency and fallback |
| --- | --- | --- | --- |
| PB-D01 | Approved source/rights, reuse decision, environment and exact starting Git SHA | Project lead and code owner | P00. Continue sanitized characterization; no inferred production approval or public republishing. |
| PB-D02 | Full launch and SaaS Basic entitlements versus standalone Basic parity/data import | Product owner and finance | P00–P02. List observed profile differences. Keep legacy Basic data/formulas separately flagged pending decision. |
| PB-D03 | Price precedence, packaged step rules, billing currency, decimals, thresholds and effective dates | Owner and finance | P02/P03. Use synthetic documented defaults; unknown policy holds affected signed business acceptance. |
| PB-D04 | Historical P4 agent-owned card fee behavior in candidate and all posting contexts | Finance reviewer | P03. Source guide and latest README section record fee in payable; reproduce workbook scenarios before final adoption. |
| PB-D05 | P7 fixed referral trigger and tax base behavior for discount with no service charge | Owner and finance reviewer | P03/P08. Compare options and block affected production calculation until approved. Version by effective date. |
| PB-D06 | Recognition timing, ledger corrections, approvals, credit warning/block and issued invoice edit role | Finance and product owner | P03–P06. Preserve characterization; disallow acceptance on unapproved mutation/override. |
| PB-D07 | Data classification, document access, statement link model, hosting/storage/residency and notification permissions | Data/security owner | P01/P07/P12. Synthetic private environment only pending approvals. |
| PB-D08 | VAT classification, recoverability, period/tax dates/export wording, review identity and report close controls | Authorized accountant | P03/P08. Workbook tax rate and scenarios are test assumptions, no statutory claim. Jurisdiction check at phase execution. |
| PB-D09 | Payroll, leave, overtime/gratuity basis, rounding, WPS/bank acceptance and payout roles | HR/finance reviewer | P09. No production payroll or bank submission on unapproved basis. |
| PB-D10 | Real source repository/version, approved extracts, stop/freeze window, attachment treatment and migration signoff | Source owner and finance | P10/P12. Rehearse offline/SaaS synthetic migration independently; no live cutover without evidence. |
| PB-D11 | Pilot branches, transaction/update volumes, RPO/RTO, latency, cloud subscription budget and escalation | Product lead and operations | P11/P12. Size pilot with approved targets. Avoid gate claims from proposed numbers. |
| PB-D12 | Authorizes pilot vs commercial release, accepted limitations, support and notice owners | Sponsor and operations | P12. Pilot invitation, data consent, deployment and publication authorization distinct. |

Proposed load for owner review: two tenants, 20 concurrent operators and 50,000 representative historical lines, with mixed reads, invoice posting, payment allocation and report export. Propose p95 interactive read under 2 seconds, zero duplicate financial effects and RPO 24 hours/RTO 4 hours in test plan; record actual architecture, volumes, measured thresholds and owner acceptance. These are sizing hypotheses, not a service commitment.

## v1.1 decision overlay

Original PB-D01–12 remain. Set 04 Customer_Clarification_Trace.csv contains PB-Q01–63; close only with named decision owner, answer, approval and effective scope. Confirm adoption/source rights, proposal scope, edition/branch and language boundary. GATED requirements PB-R07-06/07/08 and PB-R10-05/06 need explicit scope decision; record exclusions and adjust approved contract/acceptance if not included. Missing finance or authorization policy = no safe fallback for affected work; continue unrelated approved work. P7 and negative tax stay unresolved. PB-Q49 distinguishes EN/AR site evidence, backoffice/portal/print RTL and additional languages. PB-Q59 is untimed call priority, not proven existing feature. Do not mark unresolved mandatory acceptance PASS.


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
