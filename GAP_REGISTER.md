# Cumulative Gap Register

**32 gaps: 12 High, 12 Medium, 8 Low.** All were found in P00 and all are Open. No fix was made.

- **GAP-001 to GAP-010** come from the manual P00 test. The original description is kept, and the category follows the lead's list. GAP-009 and GAP-010 have a correction beside it.
- **GAP-011 to GAP-032** come from the extra P00 checks.
- Importance, correction and target phase are proposals. The project lead decides them and names the owners.

## Register

| ID | Category | Gap | Phase identified | Importance | Target phase | Status | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GAP-001 | Financial | Fixed commission counts before the work is finished | P00 | Medium | P03 | Open | TBD |
| GAP-002 | Financial | VAT goes negative when the discount is above the service charge | P00 | High | P03 | Open | TBD |
| GAP-003 | Functional | Bulk entry fails with a blank customer | P00 | Medium | P04 | Open | TBD |
| GAP-004 | Security | A package has a known high severity vulnerability | P00 | High | P01 | Open | TBD |
| GAP-005 | Engineering | Mixed EF Core versions | P00 | Low | P01 | Open | TBD |
| GAP-006 | Engineering | EF tools are older than the runtime | P00 | Low | P01 | Open | TBD |
| GAP-007 | Engineering | Development certificate is not trusted | P00 | Low | P01 | Open | TBD |
| GAP-008 | Engineering | Build files are saved in Git | P00 | Medium | P01 | Open | TBD |
| GAP-009 | Engineering | PostgreSQL version differs from the README | P00 | Low | P01 | Open | TBD |
| GAP-010 | UI/UX | Quick entry offers to save a negative total, then refuses | P00 | Low | P04 | Open | TBD |
| GAP-011 | Functional | Cannot add a line to a saved invoice or quotation | P00 | High | P04 | Open | TBD |
| GAP-012 | Security | Approved rows can be edited by staff | P00 | High | P04 | Open | TBD |
| GAP-013 | Financial | One quotation can become several invoices | P00 | High | P03 | Open | TBD |
| GAP-014 | Security | Approve all leaves no audit record | P00 | High | P04 | Open | TBD |
| GAP-015 | Security | Bulk entry accepts another business's cash book | P00 | High | P01 | Open | TBD |
| GAP-016 | Security | Pay data is visible to every staff login | P00 | High | P01 | Open | TBD |
| GAP-017 | Security | No row-level security in the database | P00 | High | P01 | Open | TBD |
| GAP-018 | Financial | Bulk entry skips the negative-amount and credit checks | P00 | High | P03 | Open | TBD |
| GAP-019 | Financial | Editing an issued invoice changes its VAT rate | P00 | High | P03 | Open | TBD |
| GAP-020 | Engineering | Backup leaves out uploaded files | P00 | High | P12 | Open | TBD |
| GAP-021 | Security | One person can give both approvals | P00 | Medium | P04 | Open | TBD |
| GAP-022 | Security | PRO login has wide rights | P00 | Medium | P01 | Open | TBD |
| GAP-023 | Security | Settings changes are not logged | P00 | Medium | P02 | Open | TBD |
| GAP-024 | UI/UX | Five dashboard alert links are broken | P00 | Medium | P01 | Open | TBD |
| GAP-025 | UI/UX | Expiry link opens the list, not the company | P00 | Low | P07 | Open | TBD |
| GAP-026 | UI/UX | Staff cannot see their reminders | P00 | Medium | P09 | Open | TBD |
| GAP-027 | Financial | Same bulk entry can be saved twice | P00 | Medium | P03 | Open | TBD |
| GAP-028 | Engineering | Documents do not match the source | P00 | Low | P01 | Open | TBD |
| GAP-029 | Clean Architecture | Business rules sit in the API layer | P00 | Medium | P01 | Open | TBD |
| GAP-030 | Performance | Reports load the whole business | P00 | Medium | P11 | Open | TBD |
| GAP-031 | Engineering | No warning when two people edit one record | P00 | Medium | P03 | Open | TBD |
| GAP-032 | Financial | Two rounding rules are used | P00 | Low | P08 | Open | TBD |

| Category | Gaps |
| --- | --- |
| Functional | 2 |
| Clean Architecture | 1 |
| Engineering | 8 |
| Security | 9 |
| Performance | 1 |
| Financial | 7 |
| UI/UX | 4 |

## How the extra checks were run

- Source: `ProBookz_SaaS_Source_Baseline_v1.0.0.zip`. The ZIP names no Git commit, so this is **not** a run of commit `f789e2ae`.
- Link to the commit: 74 of the 75 source files in the submitted Repomix match this ZIP in text. `web/package-lock.json` was left out of the Repomix.
- Tools: Ubuntu 24.04, .NET SDK 10.0.116, Node 22.24.0, PostgreSQL 16.16 (the instructions name 17).
- Data: synthetic only, in a throwaway local database. Date: 2026-12-28.
- The app code was not changed.

## Details

### GAP-001: Fixed commission counts before the work is finished

- **Category:** Financial
- **Original description:** Fixed referral commissions counted before job completion
- **Expected:** The commission counts at the moment that the owner and finance approve.
- **Impact:** Profit is reduced before the work is done. In the test, unfinished work showed a net of -20.00.
- **Evidence:** `evidence/P00_workbook/decision_and_defect_results.json`. This is workbook issue P7
- **Source:** `api/src/ProBookz.Application/Ledger/Ledger.cs:217`
- **Proposed correction:** Apply one rule after the owner and finance decide (PB-D05). Keep the rule by date, so old figures do not change.
- **Target phase:** P03
- **Requirement:** PB-R08-06
- **Proposed importance:** Medium
- **Status:** Open

### GAP-002: VAT goes negative when the discount is above the service charge

- **Category:** Financial
- **Original description:** VAT goes negative when discount exceeds service charge (Tested: Service charge 50, Discount 100 -> Customer total -52.50, VAT -2.50)
- **Expected:** The same approved rule on every entry route.
- **Impact:** Bulk entry saves this row, so output VAT and the customer balance become too low. Quick entry and invoice refuse it with error 400.
- **Evidence:** Manual P00 test (reported); `evidence/P00_workbook/decision_and_defect_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`
- **Proposed correction:** After finance decides (PB-D05, PB-D08), use one shared check for every entry route.
- **Target phase:** P03
- **Requirement:** PB-R03-05
- **Proposed importance:** High
- **Status:** Open

### GAP-003: Bulk entry fails with a blank customer

- **Category:** Functional
- **Original description:** Bulk Entry fails when Customer is left blank/walk-in: API throws BadHttpRequestException because empty customerId cannot be parsed as Guid. Frontend shows "Something went wrong. Please try again."
- **Expected:** A clear message on the row, or a walk-in customer if the customer wants that.
- **Impact:** Staff cannot save a walk-in row and are not told why. The extra checks also got error 500, not 400, for any badly formed request.
- **Evidence:** Manual P00 test (reported), `evidence/01_bulk_entry_error.png`; `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:18`, `api/src/ProBookz.Api/Common/Common.cs:28`
- **Proposed correction:** Check for a blank customer before sending. Return error 400 with a clear message for bad input. Add walk-in only after the customer answers.
- **Target phase:** P04
- **Requirement:** PB-R04-05
- **Proposed importance:** Medium
- **Status:** Open

### GAP-004: A package has a known high severity vulnerability

- **Category:** Security
- **Original description:** Build warning NU1903: Package 'Microsoft.Bcl.Cryptography' 10.0.2 has a known high severity vulnerability (GHSA-jhxf-6qff-p2jg)
- **Expected:** No package with a known high severity vulnerability.
- **Impact:** The app ships a package with a published security problem. Whether this app can be attacked through it was not checked.
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`. The NuGet vulnerability list names versions 10.0.0 to 10.0.15 as affected (checked 2026-12-29)
- **Source:** `api/src/ProBookz.Api/ProBookz.Api.csproj`. The package comes in through the JWT sign-in package
- **Proposed correction:** Use version 10.0.16 or later, which is outside the affected range. Then run the tests and check that NU1903 is gone.
- **Target phase:** P01
- **Requirement:** PB-R11-01
- **Proposed importance:** High
- **Status:** Open

### GAP-005: Mixed EF Core versions

- **Category:** Engineering
- **Original description:** EF Core version conflicts during build/test: Microsoft.EntityFrameworkCore 10.0.15 vs 10.0.16 (and Relational, Abstractions)
- **Expected:** One version everywhere and no conflict warnings.
- **Impact:** The build works, but the version used at run time is not obvious. This causes 3 of the 9 build warnings.
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`
- **Source:** `api/src/ProBookz.Infrastructure/ProBookz.Infrastructure.csproj`
- **Proposed correction:** Set one EF Core version for all projects and run the tests again.
- **Target phase:** P01
- **Requirement:** PB-R00-02
- **Proposed importance:** Low
- **Status:** Open

### GAP-006: EF tools are older than the runtime

- **Category:** Engineering
- **Original description:** EF tools version 10.0.14 is older than runtime 10.0.16 during migration
- **Expected:** The tools and the runtime use the same version.
- **Impact:** The migration ran. A later migration could behave differently on another computer.
- **Evidence:** Manual P00 test (reported)
- **Source:** Local tool on the test computer
- **Proposed correction:** Fix the tool version in the repository, so that everyone uses the same one.
- **Target phase:** P01
- **Requirement:** PB-R00-02
- **Proposed importance:** Low
- **Status:** Open

### GAP-007: Development certificate is not trusted

- **Category:** Engineering
- **Original description:** ASP.NET Core developer certificate is not trusted (warning during API startup)
- **Expected:** No warning on a prepared development computer.
- **Impact:** Local only. HTTPS on the test computer shows a warning.
- **Evidence:** Manual P00 test (reported)
- **Source:** Local computer setup
- **Proposed correction:** Add `dotnet dev-certs https --trust` to the setup steps. No app change.
- **Target phase:** P01
- **Requirement:** PB-R00-02
- **Proposed importance:** Low
- **Status:** Open

### GAP-008: Build files are saved in Git

- **Category:** Engineering
- **Original description:** Initial baseline commit included build artifacts (`obj/`, `bin/`) instead of ignoring them
- **Expected:** Only source files are in Git.
- **Impact:** Reviews are noisy, and some files show a local Windows folder path.
- **Evidence:** `git ls-files` counted 64 tracked `bin` and `obj` files in commit `f789e2ae` (reported 2026-12-29)
- **Source:** Repository files
- **Proposed correction:** Add a root `.gitignore` for `bin`, `obj` and `*.tsbuildinfo`, and untrack those files in P01. **Not now**, because that would change the tested commit.
- **Target phase:** P01
- **Requirement:** PB-R00-04
- **Proposed importance:** Medium
- **Status:** Open

### GAP-009: PostgreSQL version differs from the README

- **Category:** Engineering
- **Original description:** PostgreSQL 18.4 used locally instead of README's PostgreSQL 17 (minor version difference)
- **Expected:** Tests run on the version that will be used in production.
- **Impact:** A result could differ on another version. The extra checks passed on 16.16. Correction: 17 to 18 is a major version change, not a minor one.
- **Evidence:** Manual P00 test (reported); `evidence/P00_component_probes/environment_and_build.txt`
- **Source:** `README.md`
- **Proposed correction:** The project lead chooses one version. Run the tests again on it.
- **Target phase:** P01
- **Requirement:** PB-R00-02
- **Proposed importance:** Low
- **Status:** Open

### GAP-010: Quick entry offers to save a negative total, then refuses

- **Category:** UI/UX
- **Original description:** Quick Entry allows saving negative customer total and negative profit with only a red text warning (Discount > Service charge)
- **Expected:** The screen says that this entry cannot be saved, and why.
- **Impact:** **Correction: the negative total is not saved in the supplied source.** The screen shows the red text and asks "Save anyway?", but the server then refuses with "A discount can't be more than the service charge." This misleads staff. From the code, a loss caused by an agent fee can still be saved after the same question.
- **Evidence:** Manual P00 test (reported); `evidence/P00_workbook/decision_and_defect_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:194`, `web/src/pages/Sales.tsx:343`
- **Proposed correction:** Show the refusal on the screen before saving. Ask finance whether a loss from an agent fee needs approval.
- **Target phase:** P04
- **Requirement:** PB-R04-05
- **Proposed importance:** Low
- **Status:** Open

### GAP-011: Cannot add a line to a saved invoice or quotation

- **Category:** Functional
- **Description:** Adding a new line to a saved invoice or quotation fails with error 500. Editing or removing existing lines works.
- **Expected:** Add a line and save.
- **Impact:** Users cannot extend a saved document. The server log says "Cross-tenant write blocked".
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:86`
- **Proposed correction:** Save the new line as a new record with its business ID. Add a test that adds, edits and removes lines.
- **Target phase:** P04
- **Requirement:** PB-R04-04
- **Proposed importance:** High
- **Status:** Open

### GAP-012: Approved rows can be edited by staff

- **Category:** Security
- **Description:** STAFF and PRO logins can edit a finally approved row. It stays approved.
- **Expected:** Only authorised roles can reopen and change an approved row, with a reason.
- **Impact:** Approved amounts can change without a new approval.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:144`
- **Proposed correction:** Lock approved rows. Let only approved roles reopen them, with a reason and an audit entry. Roles need PB-Q17.
- **Target phase:** P04
- **Requirement:** PB-R04-06
- **Proposed importance:** High
- **Status:** Open

### GAP-013: One quotation can become several invoices

- **Category:** Financial
- **Description:** Six simultaneous conversions of one quotation created six invoices.
- **Expected:** One quotation makes one invoice.
- **Impact:** Customer can be billed more than once.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:99`
- **Proposed correction:** Make the conversion a single atomic step and add a database rule: one invoice per quotation.
- **Target phase:** P03
- **Requirement:** PB-R03-04
- **Proposed importance:** High
- **Status:** Open

### GAP-014: Approve all leaves no audit record

- **Category:** Security
- **Description:** Approve all changes rows without writing to the audit log. It also ignores the dates and filters on screen.
- **Expected:** Every approval is logged and the exact rows are known.
- **Impact:** No record of who approved. The filter part was read in source, not run.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:194`
- **Proposed correction:** Send the exact row IDs or the filters shown on screen, and write one audit entry per row. Scope needs PB-Q19.
- **Target phase:** P04
- **Requirement:** PB-R04-06
- **Proposed importance:** High
- **Status:** Open

### GAP-015: Bulk entry accepts another business's cash book

- **Category:** Security
- **Description:** Bulk entry accepts another business's cash book ID and saves it. The other business's balance did not change.
- **Expected:** IDs from another business are refused.
- **Impact:** Tenant boundary check is missing on this field.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:169`
- **Proposed correction:** Check that every ID in a request belongs to the current business. Add a two-business test for each field.
- **Target phase:** P01
- **Requirement:** PB-R01-01
- **Proposed importance:** High
- **Status:** Open

### GAP-016: Pay data is visible to every staff login

- **Category:** Security
- **Description:** Any staff login receives the staff list with salary and IBAN.
- **Expected:** Pay data is limited to approved roles.
- **Impact:** Private pay data is exposed.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/ListEndpoints.cs:16`
- **Proposed correction:** Remove salary and IBAN from the general staff list. Return them only to approved roles.
- **Target phase:** P01
- **Requirement:** PB-R09-04
- **Proposed importance:** High
- **Status:** Open

### GAP-017: No row-level security in the database

- **Category:** Security
- **Description:** No database table has row-level security, but the architecture document says it is a second guard.
- **Expected:** Add it or correct the document.
- **Impact:** One missed filter has no second protection.
- **Evidence:** `evidence/P00_component_probes/environment_and_build.txt`
- **Source:** `api/src/ProBookz.Infrastructure/AppDbContext.cs:134`
- **Proposed correction:** Add PostgreSQL row-level security to business tables, or correct the document if the lead chooses one guard only.
- **Target phase:** P01
- **Requirement:** PB-R01-04
- **Proposed importance:** High
- **Status:** Open

### GAP-018: Bulk entry skips the negative-amount and credit checks

- **Category:** Financial
- **Description:** Bulk entry saves negative fees and charges. It also saves work for a customer who is over a BLOCK credit limit, which the invoice route refuses.
- **Expected:** The same rule on every entry route, once approved.
- **Impact:** Wrong amounts and unapproved credit can enter the books. The discount part of the same problem is GAP-002.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`
- **Proposed correction:** Use one shared check for every entry route, after finance confirms the rules (PB-D06, PB-D08).
- **Target phase:** P03
- **Requirement:** PB-R03-04; PB-R04-03
- **Proposed importance:** High
- **Status:** Open

### GAP-019: Editing an issued invoice changes its VAT rate

- **Category:** Financial
- **Description:** Editing only the note of an issued invoice changed its VAT rate from 5% to 10% after Settings changed.
- **Expected:** The issued rate stays unless an approved correction changes it.
- **Impact:** Links to PB-Q09.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:79`
- **Proposed correction:** Keep the rate that was used at issue. Change it only by an approved correction, after PB-Q09 is answered.
- **Target phase:** P03
- **Requirement:** PB-R03-03
- **Proposed importance:** High
- **Status:** Open

### GAP-020: Backup leaves out uploaded files

- **Category:** Engineering
- **Description:** The backup file does not include uploaded documents.
- **Expected:** Backup scope covers files or clearly says it does not.
- **Impact:** Documents would be lost if this were the only backup.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/DataEndpoints.cs:46`
- **Proposed correction:** Include the files, or state clearly that they need a separate backup. Prove it with a restore test. Scope needs PB-Q52.
- **Target phase:** P12
- **Requirement:** PB-R12-03
- **Proposed importance:** High
- **Status:** Open

### GAP-021: One person can give both approvals

- **Category:** Security
- **Description:** The same login can give both approvals.
- **Expected:** Separate people, if the customer wants that.
- **Impact:** Needs answer PB-Q17.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/SalesEndpoints.cs:172`
- **Proposed correction:** If the customer wants two people, refuse the second approval from the same login. Needs PB-Q17.
- **Target phase:** P04
- **Requirement:** PB-R04-06
- **Proposed importance:** Medium
- **Status:** Open

### GAP-022: PRO login has wide rights

- **Category:** Security
- **Description:** A PRO login can bulk-enter work, create a customer with a 5000 opening balance and open a customer's file.
- **Expected:** The permission matrix defines this.
- **Impact:** Needs answers PB-Q17 and PB-Q46.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/ListEndpoints.cs:32`
- **Proposed correction:** Write a permission matrix with the customer, then check it on the server for each action. Needs PB-Q17 and PB-Q46.
- **Target phase:** P01
- **Requirement:** PB-R01-02
- **Proposed importance:** Medium
- **Status:** Open

### GAP-023: Settings changes are not logged

- **Category:** Security
- **Description:** Settings changes are not in the audit log.
- **Expected:** Settings changes are logged.
- **Impact:** VAT and approval switches can change unseen.
- **Evidence:** `evidence/P00_component_probes/history_probe_results.json`
- **Source:** `api/src/ProBookz.Infrastructure/AppDbContext.cs:139`
- **Proposed correction:** Add settings to the audited types, with old value, new value and user.
- **Target phase:** P02
- **Requirement:** PB-R02-04
- **Proposed importance:** Medium
- **Status:** Open

### GAP-024: Five dashboard alert links are broken

- **Category:** UI/UX
- **Description:** Five dashboard alert links open "Page not found": cards, cheques, expiry, reminders and enquiries.
- **Expected:** Each alert opens its page.
- **Impact:** The work-item alert uses `/work-items`, which is also missing from the routes (read, not run).
- **Evidence:** `evidence/P00_component_probes/ui_probe_results.txt`
- **Source:** `api/src/ProBookz.Application/Ledger/Ledger.Assets.cs:139`
- **Proposed correction:** Point each alert to an existing page and add a test that opens every alert link.
- **Target phase:** P01
- **Requirement:** PB-R01-03
- **Proposed importance:** Medium
- **Status:** Open

### GAP-025: Expiry link opens the list, not the company

- **Category:** UI/UX
- **Description:** A company link in Expiry opens the Companies list, not that company.
- **Expected:** The link opens the named company.
- **Impact:** The employee link has the same pattern (read, not run).
- **Evidence:** `evidence/P00_component_probes/ui_probe_results.txt`
- **Source:** `api/src/ProBookz.Application/Ledger/Ledger.Assets.cs:99`
- **Proposed correction:** Open the named company or employee from the link.
- **Target phase:** P07
- **Requirement:** PB-R07-04
- **Proposed importance:** Low
- **Status:** Open

### GAP-026: Staff cannot see their reminders

- **Category:** UI/UX
- **Description:** Staff have no screen to see, answer or finish reminders sent to them.
- **Expected:** Recipients can see and answer reminders.
- **Impact:** The server part exists.
- **Evidence:** source read only, not run
- **Source:** `web/src/App.tsx:56`
- **Proposed correction:** Add a reminder screen for staff that uses the existing server part.
- **Target phase:** P09
- **Requirement:** PB-R09-05
- **Proposed importance:** Medium
- **Status:** Open

### GAP-027: Same bulk entry can be saved twice

- **Category:** Financial
- **Description:** The same bulk row sent twice is saved twice.
- **Expected:** A repeated submission is detected.
- **Impact:** A retry can duplicate money.
- **Evidence:** `evidence/P00_component_probes/component_probe_results.json`
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:154`
- **Proposed correction:** Send a unique key with each submission and refuse a repeat.
- **Target phase:** P03
- **Requirement:** PB-R03-04
- **Proposed importance:** Medium
- **Status:** Open

### GAP-028: Documents do not match the source

- **Category:** Engineering
- **Description:** README section 10 and the migration note are out of date, and ARCHITECTURE.md describes parts that are not in the source.
- **Expected:** Documents match the source.
- **Impact:** A new developer can be misled.
- **Evidence:** `KEEP_REPAIR_REPLACE.md`
- **Source:** `README.md:46`
- **Proposed correction:** Correct the README and architecture document.
- **Target phase:** P01
- **Requirement:** PB-R00-04
- **Proposed importance:** Low
- **Status:** Open

### GAP-029: Business rules sit in the API layer

- **Category:** Clean Architecture
- **Description:** All 13 files in the API `Features` folder use the database class directly. Invoice and money rules sit in the API project, not in the Application project.
- **Expected:** Business rules sit in the Application layer and can be tested without the web or the database.
- **Impact:** Rules are harder to test and can differ between entry routes, as GAP-018 shows.
- **Evidence:** source read only, not run
- **Source:** `api/src/ProBookz.Api/Features/InvoiceService.cs:22`
- **Proposed correction:** Move the invoice, bulk entry and money rules into the Application project step by step, when each one is repaired. No large rewrite.
- **Target phase:** P01
- **Requirement:** PB-R01-03
- **Proposed importance:** Medium
- **Status:** Open

### GAP-030: Reports load the whole business

- **Category:** Performance
- **Description:** Each report loads the full ledger data of the business into memory.
- **Expected:** Reports stay fast at the approved data volume.
- **Impact:** Reports may slow down as data grows. No load test was run.
- **Evidence:** source read only, not run
- **Source:** `api/src/ProBookz.Infrastructure/LedgerLoader.cs:10`
- **Proposed correction:** Measure with the approved volume (PB-Q54). Then filter and total in the database where needed.
- **Target phase:** P11
- **Requirement:** PB-R11-03
- **Proposed importance:** Medium
- **Status:** Open

### GAP-031: No warning when two people edit one record

- **Category:** Engineering
- **Description:** No table has a version check for simultaneous edits. If two people edit the same record, the last save should win without a warning.
- **Expected:** The second person is told that the record changed.
- **Impact:** One person's change can be lost unseen. The error handler exists, but no version field is configured. Not run.
- **Evidence:** source read only, not run
- **Source:** `api/src/ProBookz.Api/Common/Common.cs:20`
- **Proposed correction:** Add a version field to records that carry money and return the existing "someone else changed this" message.
- **Target phase:** P03
- **Requirement:** PB-R03-04
- **Proposed importance:** Medium
- **Status:** Open

### GAP-032: Two rounding rules are used

- **Category:** Financial
- **Description:** Percentage commission rounds an exact half to the nearest even fils. Other money amounts round the half up.
- **Expected:** One rounding rule, approved by finance.
- **Impact:** 5% of 100.10 gives 5.00 here and would give 5.01 with the other rule. Worked out from the code, not run.
- **Evidence:** source read only, not run
- **Source:** `api/src/ProBookz.Application/Ledger/Ledger.cs:218`
- **Proposed correction:** Use one rounding rule after finance chooses it.
- **Target phase:** P08
- **Requirement:** PB-R08-06
- **Proposed importance:** Low
- **Status:** Open
