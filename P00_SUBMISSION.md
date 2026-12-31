# P00 submission

How to use this file:

1. Copy the text below the line into the P00 thread in Google Classroom.
2. In Google Classroom, replace the one blank, `c45cb1b0f1a642564289c925d83ea3208097b8fa`. Leave this file unchanged, because a new commit would change the engineering SHA.
3. Remove the lines you do not agree with. Lines marked "reported" are your own results.

---

P00 SUBMISSION: ProBookz, adopt and characterize the supplied SaaS

RECOMMENDATION: PASS WITH ACCEPTED LIMITATIONS
This is our recommendation. The independent reviewer makes the decision.

QUESTION FOR THE REVIEWER
We propose 12 of the 32 gaps as High (list below). Does any of them block P00? If yes, please name it.

REPOSITORIES (both private)
Application: https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Business-Management
Engineering: https://github.com/ProBookz-Enterprise/ProBookz-Enterprise-Engineering
App HEAD SHA (tested commit): f789e2ae9ffb704caa7beb565a20a0506cde120e
App starting SHA: f789e2ae9ffb704caa7beb565a20a0506cde120e
The application repository has one commit. It holds the supplied source plus 64 build files (bin and obj), so it is not an unchanged copy of the baseline.
Engineering SHA: [PASTE ENGINEERING SHA]
Earlier phase: none, P00 is the first.

REVIEWER ACCESS
Please send the reviewer's GitHub username. I will give read-only access to both repositories. Please confirm that this works for the Codex review.

SOURCE CHECK
Repomix: evidence/repomix-output.xml
SHA-256: 1c9a0dd87739bcb5c61a7cc84818f30ee0cc040e518f2957a0d766bff8c6bccc
74 of the 75 supplied source files are in it and their text matches the baseline ZIP v1.0.0.
Left out by a Repomix rule: web/package-lock.json. Extra: web/tsconfig.tsbuildinfo, made by the build.
The Repomix file does not name its commit.
The 64 build files were left out of the Repomix. They stay in the repository for now, so that the tested commit does not change (GAP-008).
The only untracked files in the app folder were repomix-output.xml and web/tsconfig.tsbuildinfo.

RESULTS FROM MY COMPUTER (reported, PostgreSQL 18.4)
dotnet build: passed, 9 warnings
dotnet test: 29 passed, 0 failed
Migration 20261219014207_Initial: applied
API and web app: running
Web: npm ci passed with 0 vulnerabilities, npm run build passed (evidence/web_build.txt)
Separate businesses: Beta Stores could not see Alpha Traders data
Negative tax: discount 100 on service charge 50 showed customer total -52.50 (GAP-002)
Bulk entry with a blank customer failed (GAP-003)
Screenshots: evidence/01_bulk_entry_error.png to evidence/09_quick_entry_normal.png

EXTRA CHECKS (run separately on the baseline ZIP v1.0.0, not on this commit, with PostgreSQL 16.16 and made-up data)
Build passed, 29 of 29 tests passed
Workbook: 43 of 43 runs match, 28 cases (WORKBOOK_RESULTS.md)
P1 to P5: match. P6: partly checked. P7 and negative tax: behaviour recorded, decision OPEN
Negative tax: bulk entry saves it, quick entry and invoice refuse it
File stores: upload, download, wrong type, over 10 MB and access from another business were tested. The backup does not include uploaded files
All app code is unchanged

DOCUMENTS
Gap register: GAP_REGISTER.md (32 gaps, each with impact, evidence, proposed correction and target phase)
Customer register: CUSTOMER_REGISTER.md (questions, scope choices, assumptions and feedback, all OPEN)
Mapping: 176 candidates, 23 workflows and 30 screens (PARITY_SUMMARY.md and three CSV files). Of the 176, 34 were run in part, 131 were checked by reading the code only and 11 were not run
Keep, repair or replace: KEEP_REPAIR_REPLACE.md. Proposal: keep all five parts and repair them
Also: SCREEN_API_MAPPING.md, DECISIONS.md, OWNERSHIP.md, evidence/README.md

PROPOSED HIGH GAPS
GAP-002: VAT goes negative when the discount is above the service charge (P03)
GAP-004: A package has a known high severity vulnerability (P01)
GAP-011: Cannot add a line to a saved invoice or quotation (P04)
GAP-012: Approved rows can be edited by staff (P04)
GAP-013: One quotation can become several invoices (P03)
GAP-014: Approve all leaves no audit record (P04)
GAP-015: Bulk entry accepts another business's cash book (P01)
GAP-016: Pay data is visible to every staff login (P01)
GAP-017: No row-level security in the database (P01)
GAP-018: Bulk entry skips the negative-amount and credit checks (P03)
GAP-019: Editing an issued invoice changes its VAT rate (P03)
GAP-020: Backup leaves out uploaded files (P12)

ACCEPTANCE CHECKS THAT CANNOT BE COMPLETED YET
PB-V00-01, source and ownership: ownership and publication permission are PENDING CONFIRMATION. One file, web/package-lock.json, was not compared. The commit also holds 64 build files.
PB-V00-03, workbook results: P6 government fees could not be compared. Case R05 was NOT_RUN because its figures were not supplied. P7 and negative tax need the owner and finance.
PB-V00-04, component decision: needs the project lead's decision and the accepted P01 scope. The old live system's source was not supplied.
PB-V00-05, customer mapping: all rows are mapped, but the customer and project lead have not signed.
ST-01, scope: SC-01 to SC-05 are OPEN and the scope is not signed. This prevents an unconditional P00 closure.
PB-V00-02, build and run: evidence is submitted. The PostgreSQL version differs from the 17 in the instructions.

SIGNATURES STILL NEEDED
Project lead: component decisions, P01 scope and gap priorities
Finance: workbook figures, P7, negative tax and VAT
Customer: scope choices and mapping
Code owner: ownership, reuse and publication permission

OTHER LIMITATIONS
The development certificate is not trusted on my computer.
No load test was run.
P01 has not started and will wait for written acceptance of P00.
