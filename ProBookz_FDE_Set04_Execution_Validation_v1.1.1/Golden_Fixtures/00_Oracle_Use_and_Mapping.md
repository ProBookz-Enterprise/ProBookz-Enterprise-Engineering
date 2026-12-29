# Reference fixture use

T01–T28 are extracted from ProBookz-CrossCheck.xlsx Sales check. Column workbook_row locates the labelled case. Values were not rederived by Excel here; independent review is mandatory. Company outflow is stored as a positive magnitude in the workbook. Map to a signed movement before comparing source books, and preserve the separate cash-held vs liability-owed convention. VAT rows separately map worksheet examples. Test scenario P04 reuses equivalent cases through each allowed route and records any semantics that legitimately differ.

| Fixture family | Owning checks | Purpose |
| --- | --- | --- |
| T01–T11 and T12/T15/T18/T19–T22 | PB-V03-01/02 and PB-V04-01 | Cross payment sources, actual due, agent payable/receivable and paid-book movement |
| T27 and completion/approval cases T28 + PRO R05 | PB-V03-03/04, PB-V04-02 and PB-V08-02 | Rejected/uncompleted and earned/referral timing without silently adopting historical P7 |
| VAT register extracts | PB-V03-03 and PB-V08-03 | Expected basis, third-party fees, tax and rounding, gated by approved policy |
| Additional settlement and correction cases | PB-V05-01/02/03/04 and PB-V06-03 | Receipt → allocation → record → reconciled report, preserving original state |
| Payroll and office boundary fixtures | PB-V09-02/03/04 | Synthetic role/cheque/payroll/leave cases with finance approval |

Fixture independence is a review responsibility. Each accepted test has case ID, approved formula, expected signed output, actual API/DB/report proof, exact tested commit and independent reviewer disposition. Follow the reference case but use synthetic parties. Add fractional, boundary and retry tests; no privacy-sensitive data in review packs.

## 43 video-derived proposed test scenarios

Customer_Video_Proposed_Tests.csv maps all IDs to source rule, owning requirement and paired check. No execution, no approval, overlap with original fixture cases possible. Synthetic cases identified. Exact displayed/customer values referenced privately, not published; approve independent expected results and actual input before executing. Test relevant cutoff, reversal, tenant and duplicate/negative invariants.
