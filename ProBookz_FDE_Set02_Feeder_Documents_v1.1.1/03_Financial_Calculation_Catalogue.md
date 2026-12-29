# Financial calculation catalogue

## Formula authority and cataloguing

Workbook examples and the business guide are reference evidence. Finance approves the independent expected result, sign convention, taxable basis, precision/rounding level, effective policy, and posting/recognition date before sign-off. Product policy, statutory interpretation and versioned output vary by jurisdiction and use. No rule below certifies legal filing, eligibility or payroll compliance. Label test data and use synthetic amounts.

| Rule ID | Area | Observed reference and required proof |
| --- | --- | --- |
| CAL-01 | Third-party fee vs service income | Source Ledger uses separate government cost and business charge fields. Test field mapping for invoices and entries; P1 prevents charging service amount to the funding book. |
| CAL-02 | Customer-card sale | Customer-funded government fee is excluded from billed amount in reference logic. Test service, discount and tax under source cases T15/T18; company book remains unchanged for customer-funded fee. |
| CAL-03 | Agent card, deducted vs deferred | Documented examples retain separate payable and receivable. Verify fee addition to payable for P4, and service charges excluded from payable in P3. |
| CAL-04 | Signed VAT split and period | Source workbook fixture supports inclusive, exclusive and no VAT. Verify taxable basis, expense register, period cutoff and reconciliation. PB-D05/PB-D08 must resolve negative-basis and applicable jurisdiction policy. |
| CAL-05 | Completion and approval | Candidate Ledger excludes rejected records, filters approvals for selected reporting, and recognizes invoice-line profit on completion. Prove effects differ by approved state without losing audit. |
| CAL-06 | Customer & agent settlement | Preserve direction, explicit outstanding/advance and oldest-first rule where approved. Settlement is a separate event, with a correction referencing original allocation. |
| CAL-07 | Cash, credit and loans | Distinguish cash held from liability owed. Validate opening amount, statement cut, interest/principal and payment against independent schedules. |
| CAL-08 | Profit, referrals and partners | Compare earned vs payout, loss/override behavior and owner withdrawals. P7 fixed referral remains pending; do not treat percentage and fixed paths as equivalent. |
| CAL-09 | Payroll and cheques | Qualify accruals and approve deductions/overtime/advances, approval/payout separation, and cheque clear trigger with expert review. |
| CAL-10 | Edition parity | Standalone legacy Basic includes different agent / PRO and wallet concepts. Map before implementation. No cross-edition assumption from similar labels. |

## Reconciled synthetic checkpoint

Use T10 reference amounts: government fee 1,000.00, service charge 100.00, discount 10.00, commission 30.00, deducted agent card, agent fee 5.00, no VAT. The expected examples are customer due 1,090.00, business-book outflow 0.00, agent payable 975.00, agent receivable 0.00, recognized profit 115.00 under the workbook's completed/approved case. Enter equivalent approved invoices and normalized entries where both routes allow identical economic facts. For an independent settlement, collect exactly the due amount, pay the 975.00 obliged agent balance and verify remaining business cash movement 115.00 after those two settlements, before unrelated expenses. In a separate test apply an approved reversal/partial payment. Display source route, stage, policy/version, report date and expected versus observed by account. Cases needing approval remain separate from completed acceptance.

Use the extracted T01–T28 expectations as provisional oracles. Validate formulas independently and record direct worksheet origin, reviewer and date. Workbook's reported legacy/offline outcomes must not be inherited as SaaS runtime truth. Keep discrepancies open with a minimal fixture, exact failing paths, affected outputs and correction/phase owner.

## Added finance decision and oracle catalogue

Customer_Financial_Rule_Reconciliation.csv maps all 37 source rule observations, Set 04 Golden_Fixtures/Customer_Video_Proposed_Tests.csv maps 43 proposed checks; not all unique relative to old fixtures and no executed outcomes. Independently sign each scenario with input meaning, explicit account signed deltas, customer due, government/pass-through, business service, tax, staff/agent liability/receivable, referral, rounding, recognition and approval stage. Example synthetic candidate only: service 100.00, government 400.00, exclusive 5% VAT on service only, total 505.00 IF approved; do not assume statutory applicability. Unknown rule blocks affected acceptance, not default zero.

Explicit decision cases: fee-only import, threshold/fine edges, customer-card and service-agent-card funding, deducted upfront or separate commission, partial/advance/credit timing, final-approved reporting, staff custody, effective referral history, opening/adjustment, loan principal/interest, negative VAT and P7. Use decimal and approved rounding/version at server. Reconcile common scope of dashboard, statements, staff and agent reports: tenant/account/group, date/timezone, opening/movement/close, currency, population, policy version and final approval. If different populations explain differences, never force false equality. No source UI sign or calculator output may create its own expected result. For restricted exact examples use authorized source workbook privately or approved synthetic equivalents. Never propagate private financial records into public evidence.
