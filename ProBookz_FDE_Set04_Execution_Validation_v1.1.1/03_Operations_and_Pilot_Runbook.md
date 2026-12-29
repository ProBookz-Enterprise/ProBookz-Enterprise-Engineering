# Migration and pilot runbook

## Migration, recovery and pilot runbook

Inventory legacy live contracts, tenant, customer, agent, staff, service IDs, invoices, payments, expenses, documents, opening/balances, reports and transaction states. Distinguish source tables and report logic from the candidate. Record last export date, policy/period, legacy operational state and mapping; retain lineage. Use restricted sanitized fixture clone for rehearsal. Preserve immutable backup and record count, monetary control totals and reject sheet. Check individual customer balance, agent payable and receivable, cash-book close, VAT and payroll opening/control totals. Compare counts, disposition and coverage per tenant/period. File bytes/links need separate backup and migration proof; source SaaS JSON export omits documents. Do not promise live data migration until missing source/export/ownership evidence is supplied. Document controlled rollback to authoritative source before actual cutover.

| Signal | Operating response |
| --- | --- |
| Accounting reconciliation difference | Stop dependent pilot posting; preserve artifacts and affected source/target periods; finance owner approves correction and repeated reconciliation |
| Cross-tenant or unauthorized access | Isolate affected services, preserve sanitized evidence, revoke affected grants, route incident handling and verify corrected authorization |
| Storage or migration failure | Preserve current authoritative state, restore isolated DB and selected documents, compare digests/control totals, resume after owner approval |
| Duplicate or incomplete payment effects | Halt impacted flows, verify IDs, approved reversal/recovery, and run replay/concurrency regression |
| Subscription or approval incident | Inspect audit and plan state, use only approved admin path, record support changes and verify user visibility |

Deploy exact runtime build and migration plan on approved hosting with versioned configuration. Rehearse snapshot restoration, migration rollback/forward fix, reconciliation, observability and cost controls. P12 includes tax/payroll UAT only on approved scope. Capture hours/on-call contacts, restore objectives and owner signoffs. A pilot and a separately authorized full commercial launch have distinct acceptance boundaries.

## User transition witness

P11/P12 run agreed staff bulk error recovery, manager/CFO review, finance payments/agent/staff reconciliation, owner report drilldown, document custody/expiry and optional portal/CMS only if approved. Compare old/new task sequence, terms and errors, assess language and supported device. Training handoff and commercial scope signed; no old wrong calculations preserved. Verify source-to-target counts, signed opening/closing, attachments and role access, backup/restore/rollback; customer/finance sign approved scope. Azure resources, real data, production release and external operations are separate decisions.


## v1.1.1 strengthened acceptance
ST-01 scope authority (Set 01 07_Customer_Scope_and_Transition_Authority.md); ST-02 screen reference and ST-03 productivity (Set 02 06/07); ST-04 representative data and ST-05 witnessed UAT (Set 04 06/07). Apply phase-specific gates in feeders, validation and posts. Set 03 03_Customer_Transition_Acceptance_Guardrails.md governs. All gates NOT_RUN; five gated capabilities preservation-first, not automatically approved.
