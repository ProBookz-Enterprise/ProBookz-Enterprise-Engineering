#!/usr/bin/env python3
"""Runs the Set 04 workbook cases (T01-T28, VAT rows, P5, P7, negative tax) against a
running ProBookz API and compares the reports with the workbook's expected values.

Changed for P03 in one place: a bulk row with negative VAT is now refused, so there is no saved row to read.

Use a DISPOSABLE local database only: every case signs up its own synthetic business.
Start the API with App__AuthAttemptsPerMinute=1000 (the default of 10 sign-ups a minute
would stop the run). No application code is changed.

  python run_workbook_cases.py http://localhost:5080 <folder with the Set 04 Golden_Fixtures CSVs> <output folder>
"""
import csv, json, sys, urllib.error, urllib.request, uuid
from decimal import Decimal as D
from pathlib import Path

BASE, FIX, OUT = sys.argv[1].rstrip("/") + "/api/v1", Path(sys.argv[2]), Path(sys.argv[3])
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # local calls only


class Biz:
    """One synthetic business, signed in as its owner."""
    def __init__(self, name, settlement="deducted", approvals=False):
        s, r = self.call("POST", "/auth/register", dict(businessName=name, name="Test Owner",
                         email=f"{uuid.uuid4().hex}@example.test", password=uuid.uuid4().hex))
        assert s == 200, r
        self.token = r["accessToken"]
        if approvals:
            st = self.ok("GET", "/settings"); st["approvals"] = True
            self.ok("PUT", "/settings", st)
        self.cust = self.ok("POST", "/customers", dict(name="Synthetic Customer"))["id"]
        self.agent = self.ok("POST", "/agents", dict(name="Synthetic Agent", commissionSettlement=settlement))["id"]
        mk = lambda n, **k: self.ok("POST", "/cash-books", dict(name=n, type="debit", **k))["id"]
        self.books = {"Our book": mk("Our bank"), "Customer's card": mk("Customer card", isCustomerCard=True),
                      "Agent's card": mk("Agent card", isServiceAgentCard=True), "None": None}
        self.today = self.ok("GET", "/dashboard")["today"]

    token = None

    def call(self, method, path, body=None):
        h = {"Content-Type": "application/json"}
        if self.token: h["Authorization"] = "Bearer " + self.token
        req = urllib.request.Request(BASE + path, method=method, headers=h,
                                     data=None if body is None else json.dumps(body).encode())
        try:
            with OPENER.open(req, timeout=60) as x: s, t = x.status, x.read()
        except urllib.error.HTTPError as e: s, t = e.code, e.read()
        return s, (json.loads(t, parse_float=D) if t else None)

    def ok(self, *a):
        s, r = self.call(*a)
        assert s in (200, 204), (a, s, r)
        return r

    def bulk(self, **k):
        row = dict(date=self.today, customerId=self.cust, application="Synthetic service", amount=0, cashBookId=None,
                   agentId=None, cusDiscount=0, serviceCharge=0, agentCommission=0, agentFee=0, vat=False)
        return self.call("POST", "/bulk-entry", [row | k])

    def record(self): return self.ok("GET", "/records")[0]

    def totals(self):
        """The same figures the reports show the user."""
        books = {b["id"]: b["balance"] for b in self.ok("GET", "/cash-books/summary")}
        ag = self.ok("GET", "/reports/agents")[0]; vat = self.ok("GET", "/vat")
        return dict(customer_due=self.ok("GET", "/reports/customers")[0]["balance"], book_outflow=-sum(books.values()),
                    agent_payable=ag["payable"], agent_receivable=ag["receivable"],
                    profit=self.ok("GET", "/reports/profit-loss")["profit"], output_vat=vat["output"], taxable=vat["taxable"])


_enc = json.JSONEncoder.default
json.JSONEncoder.default = lambda self, o: float(o) if isinstance(o, D) else _enc(self, o)
rd = lambda f: list(csv.DictReader(open(FIX / f, encoding="utf-8-sig")))
vat_rows = {r["case_id"]: r for r in rd("VAT_Workbook_Reference_Cases.csv")}
EXP = dict(customer_due="expected_customer_due", book_outflow="expected_company_book_outflow_unsigned",
           agent_payable="expected_agent_payable", agent_receivable="expected_agent_receivable",
           profit="expected_recognized_profit", output_vat="expected_vat_report")
results = []


def enter(c, route):
    b = Biz(f"{c['case_id']} {route}", c["agent_settlement"] or "deducted", approvals=c["approval_status"] == "pending")
    f = lambda k: float(c[k])
    book, has_agent = b.books[c["book_type"]], bool(c["agent_settlement"])
    agent = b.agent if has_agent else None
    done = c["work_status"] == "completed"
    vat, inc = c["vat_enabled"] == "Yes", c["vat_inclusive"] == "Yes"
    if route == "bulk-entry":
        s, r = b.bulk(amount=f("government_fee"), cashBookId=book, agentId=agent, cusDiscount=f("discount_typed"),
                      serviceCharge=f("service_charge_typed"), agentCommission=f("agent_commission"), agentFee=f("agent_fee"), vat=vat)
        assert s == 200, r
    elif route == "quick-entry":
        b.ok("POST", "/quick-entry", dict(date=b.today, customerId=b.cust, application="Synthetic service", amount=f("government_fee"),
             serviceCharge=f("service_charge_typed"), cusDiscount=f("discount_typed"), vatApplicable=vat, vatInclusive=inc, byAgent=has_agent,
             agentId=agent, cashBookId=book, agentCommission=f("agent_commission"), agentFee=f("agent_fee"), completeNow=done, paid=0))
    else:
        b.ok("POST", "/invoices", dict(kind="invoice", date=b.today, customerId=b.cust, vatApplicable=vat, vatInclusive=inc,
             lines=[dict(description="Synthetic service", qty=1, govFee=f("government_fee"), serviceFee=f("service_charge_typed"), discount=f("discount_typed"))]))
        b.ok("POST", f"/work-items/{b.record()['id']}", dict(agentId=agent, cashBookId=book, agentCommission=f("agent_commission"),
             agentFee=f("agent_fee"), action="complete" if done else "save"))
    if c["approval_status"] == "rejected": r = b.record(); b.ok("POST", f"/records/{r['id']}/reject", dict(reason="fixture", version=r["rowVersion"]))
    st = b.record()["status"]
    assert st == c["approval_status"], (c["case_id"], st)
    return b


for c in rd("Sales_Workbook_Reference_Cases.csv"):
    routes = ["bulk-entry"] if c["entry_route"].startswith("Bulk") else ["quick-entry", "invoice+work-item"]
    for route in routes:
        obs = enter(c, route).totals()
        exp = {k: D(c[v]) for k, v in EXP.items()}
        if c["case_id"] in vat_rows: exp["taxable"] = D(vat_rows[c["case_id"]]["provisional_taxable_supplies"])
        bad = [k for k in exp if exp[k] != obs[k]]
        row = dict(case_id=c["case_id"], route=route, funding=c["book_type"], settlement=c["agent_settlement"], work=c["work_status"], approval=c["approval_status"])
        for k in list(EXP) + ["taxable"]: row[f"expected_{k}"], row[f"observed_{k}"] = exp.get(k, "not in fixture"), obs[k]
        results.append(row | dict(result="MATCH" if not bad else "DIFFERENT", differing=";".join(bad)))

OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "sales_vat_results.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, results[0].keys()); w.writeheader(); w.writerows(results)

extra = {}
# P5: enter, note the reports, reject, and look at the reports again (entry and invoice line)
b = Biz("P5 rejected"); start = b.totals()
b.ok("POST", "/referral-groups", dict(name="G", to="Synthetic", type="fixed", perEntry=20, customerIds=[b.cust]))
for route in ("bulk-entry", "invoice line"):
    if route == "bulk-entry":
        b.bulk(amount=1000, cashBookId=b.books["Our book"], agentId=b.agent, serviceCharge=100, cusDiscount=10, agentCommission=30, agentFee=5, vat=True)
    else:
        b.ok("POST", "/quick-entry", dict(date=b.today, customerId=b.cust, application="Synthetic", amount=1000, serviceCharge=100, cusDiscount=10,
             vatApplicable=True, byAgent=True, agentId=b.agent, cashBookId=b.books["Our book"], agentCommission=30, agentFee=5, completeNow=True, paid=0))
    rec = next(r for r in b.ok("GET", "/records") if r["status"] != "rejected")
    full = lambda: b.totals() | dict(referral=b.ok("GET", "/reports/commission")[0]["earned"], receivables=sum(r["balance"] for r in b.ok("GET", "/reports/receivables")),
                                     today_sales=b.ok("GET", "/dashboard")["todaySales"])
    before = full(); b.ok("POST", f"/records/{rec['id']}/reject", dict(reason="fixture", version=rec["rowVersion"]))
    extra[f"P5 {route}"] = dict(before_reject=before, after_reject=full())

# P7: when does a referral commission appear? fixed 20 per entry against 10 percent of profit
b = Biz("P7 referral")
for t, k in (("fixed", dict(perEntry=20)), ("percent", dict(percent=10))):
    b.ok("POST", "/referral-groups", dict(name=t, to="Synthetic", type=t, customerIds=[b.cust], **k))
earned = lambda: {r["group"]["type"]: r["earned"] for r in b.ok("GET", "/reports/commission")} | \
    {k: v for k, v in b.ok("GET", "/reports/profit-loss").items() if k in ("profit", "referral", "net")}
b.ok("POST", "/quick-entry", dict(date=b.today, customerId=b.cust, application="Synthetic", amount=0, serviceCharge=100, cusDiscount=0,
     vatApplicable=False, byAgent=False, agentCommission=0, agentFee=0, completeNow=False, paid=0))
p7 = {"work pending": earned()}; rec = b.record()["id"]
w = dict(agentId=None, cashBookId=None, agentCommission=0, agentFee=0)
b.ok("POST", f"/work-items/{rec}", w | dict(action="complete")); p7["work completed"] = earned()
b.ok("POST", f"/records/{rec}/reject", dict(reason="fixture", version=b.record()["rowVersion"])); p7["rejected"] = earned()
extra["P7"] = p7

# Negative tax: discount larger than the service charge, by each entry route
neg = {}
for sc, disc in ((50, 100), (0, 40)):
    b = Biz("Negative tax")
    neg[f"bulk-entry service {sc} discount {disc}"] = dict(zip(("http", "reply"), b.bulk(serviceCharge=sc, cusDiscount=disc, vat=True)))  # P03: refused
    b = Biz("Negative tax")
    q = dict(date=b.today, customerId=b.cust, application="Synthetic", amount=0, serviceCharge=sc, cusDiscount=disc, vatApplicable=True,
             byAgent=False, agentCommission=0, agentFee=0, completeNow=True, paid=0)
    s, r = b.call("POST", "/quick-entry", q); neg[f"quick-entry service {sc} discount {disc}"] = dict(http=s, reply=r)
    s, r = b.call("POST", "/invoices", dict(kind="invoice", date=b.today, customerId=b.cust, vatApplicable=True,
                  lines=[dict(description="Synthetic", qty=1, govFee=0, serviceFee=sc, discount=disc)]))
    neg[f"invoice service {sc} discount {disc}"] = dict(http=s, reply=r)
b = Biz("Negative with normal sale"); b.bulk(serviceCharge=100, vat=True); b.bulk(serviceCharge=50, cusDiscount=100, vat=True)
v = b.ok("GET", "/vat"); neg["VAT report: normal 100 sale plus the negative row"] = {k: v[k] for k in ("output", "taxable", "net")} | dict(rows_listed=len(v["sales"]))
extra["Negative tax"] = neg

# Set 02 checkpoint: T10 followed by both settlements leaves 115 of business cash
t10 = next(c for c in rd("Sales_Workbook_Reference_Cases.csv") if c["case_id"] == "T10"); b = enter(t10, "bulk-entry")
pay = lambda ft, fi, tt, ti, a: b.ok("POST", "/payments", dict(fromType=ft, fromId=fi, toType=tt, toId=ti, amount=a, date=b.today))
our = b.books["Our book"]
pay("customer", b.cust, "cashBook", our, 1090); pay("cashBook", our, "agent", b.agent, 975)
extra["T10 settled"] = b.totals() | dict(business_cash=next(x["balance"] for x in b.ok("GET", "/cash-books/summary") if x["id"] == our))

(OUT / "decision_and_defect_results.json").write_text(json.dumps(extra, indent=1), encoding="utf-8")
n = sum(r["result"] == "MATCH" for r in results)
print(f"{len({r['case_id'] for r in results})} cases, {len(results)} runs: {n} match, {len(results) - n} different")
for r in results:
    if r["result"] != "MATCH": print(r["case_id"], r["route"], r["differing"])
