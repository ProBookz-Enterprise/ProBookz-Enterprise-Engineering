# Evidence — P00 Phase Validation and Regression

## Tested Source
- **Tested commit SHA:** `f789e2ae9ffb704caa7beb565a20a0506cde120e`
- **Repository:** ProBookz-Enterprise-Business-Management
- **Baseline:** ProBookz_SaaS_Source_Baseline_v1.0.0

## Repomix
- **File:** `repomix-output.xml`
- **Total files:** 75
- **Total tokens:** 218,897
- **Security check:** No suspicious files detected

## Test Environment
- .NET SDK: 10.0.401
- Node.js: v24.12.0
- npm: 11.6.2
- PostgreSQL: 18.4
- OS: Windows

## Test Summary
- `dotnet build`: Succeeded with 9 warnings
- `dotnet test`: Total 29, Failed 0, Succeeded 29, Skipped 0
- Database migration: `20261219014207_Initial` applied successfully
- API: started on `http://localhost:5080` and `https://localhost:7080`
- Web: `npm ci` (0 vulnerabilities), `npm run build` succeeded, `npm run dev` on `http://localhost:5173`
- Tenant isolation: Verified — Beta Stores could not see Alpha Traders invoices/data
- Negative VAT reproduced: Service charge 50, Discount 100 -> Customer total -52.50 (GAP-002)
- Bulk Entry blank customer: Failed with BadHttpRequestException (GAP-003); succeeded when customer selected

## Screenshots / Evidence Files
- `01_bulk_entry_error.png` — Bulk Entry error with blank customer
- `02_settings_business.png` — Business settings (Alpha Traders)
- `03_customers_list.png` — Customers list (Test Customer, Walk-in Customer)
- `04_bulk_entry_saved.png` — Bulk Entry saved successfully
- `05_vat_report.png` — VAT report (Taxable 90.00, VAT 4.50)
- `06_negative_tax_quick_entry.png` — Negative tax / negative total reproduction
- `07_profit_and_loss.png` — Profit & loss report
- `08_staff_performance.png` — Staff performance report
- `09_quick_entry_normal.png` — Quick Entry normal calculation (152.50)

## Known Gaps
See root `GAP_REGISTER.md` for GAP-001 through GAP-010.

## Notes
- No real customer data, passwords, keys, or confidential documents are stored in this folder.
- Repositories remain private pending source publication approval.
