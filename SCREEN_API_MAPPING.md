# Screen and API Mapping (Observed in P00)

| Screen | Route/URL | Observed API / Backend Feature | Plan |
|--------|-----------|-------------------------------|------|
| Login / Sign in | /#/ | Auth | Basic |
| Start free trial (Register) | /#/register | Auth / Tenant creation | Basic |
| Settings (Business) | /#/settings | SettingsEndpoints | Basic/Full |
| Quick entry | /#/quick | SalesEndpoints / MoneyEndpoints | Basic |
| Bulk entry | /#/bulk | SalesEndpoints (BulkRow) | Basic |
| Work items | /#/work-items | Crud / ListEndpoints | Full |
| Data pool | /#/data-pool | DataEndpoints | Full |
| Enquiries | /#/enquiries | Crud | Full |
| Invoices | /#/invoices | InvoiceService / SalesEndpoints | Basic |
| Quotations | /#/quotations | SalesEndpoints | Full |
| Customers | /#/lists/customers | ListEndpoints / Crud | Basic |
| Receivables | /#/receivables | MoneyEndpoints | Full |
| Payments | /#/payments | MoneyEndpoints | Basic |
| Expenses | /#/expenses | MoneyEndpoints | Basic |
| Cash & bank | /#/cash-bank | OfficeEndpoints | Full |
| Reports — Profit & loss | /#/reports/pl | ReportEndpoints | Basic |
| Reports — VAT | /#/vat | ReportEndpoints / MoneyService | Basic |
| Reports — Staff performance | /#/reports/staff | ReportEndpoints | Full |
| Service agents | /#/service-agents | HrEndpoints | Full |
| Staff / PRO commission | /#/reports/commission | HrEndpoints / ReportEndpoints | Full |

> Note: Plan column (Basic/Full) is provisional based on observed UI and must be confirmed by customer scope decisions.
