# Received issues and decision trace

Historical labels P1–P7 are source workbook issue identifiers, not FDE phase numbers.

| Source issue | Received evidence | Phase verification / decision |
| --- | --- | --- |
| P1 | Invoice/Quick Entry company funding treated service amounts as cash outflow; reported fixed in live 041 | P03/P04 repeat T12–T14/T16/T17/T23/T24/T26 |
| P2 | Customer card service amount and output VAT dropped; reported fixed in live 041 | P03/P08 repeat T15/T18 |
| P3 | Agent-card payable included business service charge; reported fixed in live 041 | P03/P05 repeat T19–T22 |
| P4 | Agent fee excluded from amount owed on agent-card work; owner decision describes inclusion in latest guide/README section 12 | P03/P05 repeat T10/T11/T21/T22; candidate code and runtime verification still needed |
| P5 | Rejected entries included in legacy balance reports; reported fixed in live 041 | P03/P04/P08 repeat T27 and rejects across effects |
| P6 | Legacy VAT Box 1 taxable and fee components wrong; reported fixed in live 041 | P08 verify original tax rows with approved treatment |
| P7 | Fixed referral posts on saved unfinished line; percentage follows recognized profit | Owner decision PB-D05, verify R05 and both final outcomes in P03/P08 |
| Additional candidate question | README flags a discount with no service charge producing negative output | PB-D05/PB-D08; independent finance decision before P03/P08 acceptance |
| Documentation drift | SaaS README old section says migration pending; exact Initial migration present. P4 pending language predates section 12. | P00 reconcile using candidate source and dated evidence. |
| Release verification | RLS claims, dependency advisory note, file backup boundaries, live source absence | P01/P07/P10/P11: verify deployment controls; no independent advisory or live-system verification inferred. |

The supplied defect list is an intake seed. Add confirmed cases discovered from actual source/test evidence to the canonical register with exact revision and approval disposition. A vendor or workbook report is distinct from a reproduced issue.

## v1.1 observations
VID:PB-D01–04 and VID:PB-I01–09 (source observation IDs, distinct from original PB-D decisions): Customer_Observed_Issues_and_Risks.csv. Monetary wrap and date format visible UX issues (PB-V08-05, PB-V01-06). Customer closing/grand total and staff totals apparent discrepancies (PB-V08-05), not proved ledger defects; same population, date, currency and sign or explain difference. Reproduce source and classify; source unconfirmed risks not confirmed errors. No v1.1 code tested. Retain original P1–P6 reported fixed pending reproduction, P7/negative VAT unresolved.
