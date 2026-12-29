# ProBookz customer validation agenda

Open PB-D01–PB-D12 as defined in Set 01. P00 confirms pack identity, owner and legacy Basic vs SaaS Basic. P03 finance reviews P4 source decision, P7 fixed commission and negative tax. P07 data owner reviews retention/sharing. P08 accountant confirms pilot report basis. P09 HR/finance verifies payroll rules and bank format if included. P10 requires authorized live source for live migration and attachment inventory. P11/P12 confirm operational and release limits. Record exact phase, scope, evidence, delegated owner, safe fallback or NONE, and blocked action. No implied production authorization.

## v1.1 question index

Authoritative seed Customer_Clarification_Trace.csv; copy to approved queue once, do not duplicate answers. 58 extracted + 5 supplemental; all OPEN. Record approver, decision, date and evidence. P00 consolidates; affected phase resolves mandatory questions. No blocker for independent authorized work.
| Question | Topic | Owner | Affected phase |
| --- | --- | --- | --- |
| PB-Q01 | Account sign model | Customer owner + Finance | P03 |
| PB-Q02 | Dashboard formula | Customer owner + Finance | P08 |
| PB-Q03 | Customer totals | Customer owner + Finance | P08 |
| PB-Q04 | Staff totals | Customer owner + Finance | P08 |
| PB-Q05 | Service charge equation | Customer owner + Finance | P03 |
| PB-Q06 | Funding scenario matrix | Customer owner + Finance | P03 |
| PB-Q07 | Fee-only row | Customer owner + Finance | P03;P04 |
| PB-Q08 | VAT basis | Customer owner + Finance | P03 |
| PB-Q09 | VAT corrections | Customer owner + Finance | P03;P08 |
| PB-Q10 | Input VAT | Customer owner + Finance | P05;P08 |
| PB-Q11 | Credit timing versus completion | Customer owner + Finance | P03 |
| PB-Q12 | Advance and allocation | Customer owner + Finance | P05 |
| PB-Q13 | Recognition | Customer owner + Finance | P03 |
| PB-Q14 | Work changes | Customer owner + Finance | P04 |
| PB-Q15 | Invoice/package workflow | Customer owner + Operations | P04 |
| PB-Q16 | Numbering | Customer owner + Finance | P04 |
| PB-Q17 | Approval roles | Customer owner + Finance + Admin | P04 |
| PB-Q18 | Approval financial timing | Customer owner + Finance | P03 |
| PB-Q19 | Bulk scope | Customer owner + Finance | P04 |
| PB-Q20 | Correction/reversal | Customer owner + Finance | P03 |
| PB-Q21 | Commission histories | Customer owner + Finance | P02 |
| PB-Q22 | Threshold edges | Customer owner + Finance | P02 |
| PB-Q23 | Agent modes | Customer owner + Finance | P03;P05 |
| PB-Q24 | Agent payment allocation | Customer owner + Finance | P05 |
| PB-Q25 | Settlement ageing | Customer owner + Finance | P05 |
| PB-Q26 | Card liability and limits | Customer owner + Finance | P06 |
| PB-Q27 | Transfer validity | Customer owner + Finance | P05 |
| PB-Q28 | Referral counting | Customer owner + Finance | P08 |
| PB-Q29 | Referral history | Customer owner + Finance | P08 |
| PB-Q30 | Referral payout | Customer owner + Finance | P08 |
| PB-Q31 | Owner finance | Customer owner + Finance | P05;P08 |
| PB-Q32 | Payroll and gratuity | Customer owner + Finance | P09 |
| PB-Q33 | Loans | Customer owner + Finance | P06 |
| PB-Q34 | Reconciliation sides | Customer owner + Finance | P06 |
| PB-Q35 | Balance-only adjustments | Customer owner + Finance | P06 |
| PB-Q36 | Adjustment approval | Customer owner + Finance | P06 |
| PB-Q37 | Opening cutover | Customer owner + Finance | P02 |
| PB-Q38 | Historical migration | Customer owner + Finance + FDE | P10 |
| PB-Q39 | Opening corrections | Customer owner + Finance | P02 |
| PB-Q40 | Document versions | Customer owner + Operations | P07 |
| PB-Q41 | Document data validation | Customer owner + Operations + FDE | P07 |
| PB-Q42 | Expiry reminders | Customer owner + Operations | P07;P09 |
| PB-Q43 | Original custody | Customer owner + Operations | P07 |
| PB-Q44 | Portal boundary | Customer owner + Admin + FDE | P07 |
| PB-Q45 | Portal tickets/documents | Customer owner + Operations | P07 |
| PB-Q46 | Login onboarding and roles | Customer owner + Admin + FDE | P01;P07;P10 |
| PB-Q47 | Organization versus branch | Customer owner + FDE | P10 |
| PB-Q48 | SaaS editions/subscriptions | Customer owner + Product owner | P10 |
| PB-Q49 | Languages | Customer owner + Product owner | P01;P10 |
| PB-Q50 | Website publishing/routing | Customer owner + Product owner | P07;P10 |
| PB-Q51 | Integrations | Customer owner + Product owner + FDE | P07;P12 |
| PB-Q52 | Backup/recovery | Customer owner + FDE | P12 |
| PB-Q53 | Audit/destruction | Customer owner + Admin + FDE | P11 |
| PB-Q54 | Hosting/performance | Customer owner + FDE | P11 |
| PB-Q55 | Mobile/offline | Customer owner + Product owner | P11 |
| PB-Q56 | Handover/IP | Customer owner + Ziyabo | P00;P12 |
| PB-Q57 | Catalog/report UX | Customer owner + Operations + FDE | P01;P04 |
| PB-Q58 | Acceptance/scope | Customer owner + Ziyabo + FDE | P00;P12 |
| PB-Q59 | Business Hub scope | Customer owner + Sahir | P07 |
| PB-Q60 | Work deadlines | Operations owner | P04 |
| PB-Q61 | Bulk productivity | Operations owner + finance | P04 |
| PB-Q62 | PRO and service agents | Customer owner + finance | P02 |
| PB-Q63 | Independent implementation vs adoption | Sahir + technical lead + rights owner | P00 |
