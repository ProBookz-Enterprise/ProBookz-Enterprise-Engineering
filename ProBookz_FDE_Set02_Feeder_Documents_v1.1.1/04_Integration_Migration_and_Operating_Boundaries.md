# Integration ownership and operational controls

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

## Customer transition

Azure preference and commercial handover require owner confirmation. Source export authorization/schema/version required for historical migration. Preserve original references/IDs, documents, counts by type, rejected mappings, opening/ending balances and report/VAT evidence. Exact preview, idempotent posting, atomic approved batch and rollback rehearsal. No production cutover on unexplained variance. Manual link is not automated messaging; public website/Hub, e-invoice, payment and government integrations require explicit authority. Training and migration commercial arrangements separate from correctness and release sign-off.
