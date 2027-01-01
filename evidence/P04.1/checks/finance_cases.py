#!/usr/bin/env python3
"""P03 finance cases, calculated apart from the app (PB-R03-05, PB-R03-06). Made-up data, throwaway local database.

The expected numbers are NOT taken from the app: every step is written as a balanced journal (debit = credit) with exact decimals, from the rules in
the customer's workbook and the owner's decisions. Then the same steps are done through the API and the normal reports are compared.
NOT signed by finance. Cases marked OPEN depend on a decision that is still missing.

  python finance_cases.py http://localhost:5083 <output folder>
"""
import csv, json, sys, urllib.error, urllib.request, uuid
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

R2 = lambda x: D(x).quantize(D("0.01"), ROUND_HALF_UP)
RATE = D(5)
ACCOUNTS = ("customer", "bank", "agent_payable", "agent_receivable", "vat", "profit")


# ---------------------------------------------------------------- the independent calculation
def net(typed, inclusive): return R2(D(typed) * 100 / (100 + RATE)) if inclusive else R2(typed)


def journal(s):
    """One sale as balanced postings: (account, debit +, credit -)."""
    svc, disc = net(s["service"], s["inclusive"]), net(s["discount"], s["inclusive"])
    fee, com, afee = R2(s["fee"]), R2(s["commission"]), R2(s["agent_fee"])
    vat = R2((svc - disc) * RATE / 100) if s["vat"] else D(0)
    j = [("customer", svc), ("income", -svc), ("income", disc), ("customer", -disc), ("customer", vat), ("vat", -vat)]
    if s["paid_by"] == "own": j += [("bank", -fee), ("customer", fee)]          # we paid the government for the customer
    if s["paid_by"] == "agent": j += [("agent_payable", -fee), ("customer", fee)]  # the agent paid, so we owe the agent
    # paid by the customer's own card: the fee never touches our books
    if s["paid_by"] == "agent" and s["settlement"] == "deducted": j += [("agent_payable", com), ("income", -com)]
    else: j += [("agent_receivable", com), ("income", -com)]
    where = "agent_payable" if s["paid_by"] == "agent" else "agent_receivable"
    j += [(where, -afee), ("income", afee)]
    assert sum(a for _, a in j) == 0, s
    return j


def expected(steps):
    t, sales = defaultdict(D), {}
    def post(s, sign):
        for account, amount in journal(s):
            if account == "income": t["profit"] += -amount * sign if s["done"] else 0
            else: t[account] += amount * sign * (-1 if account in ("agent_payable", "vat") else 1)
    for k, a in steps:
        if k == "sale": sales[a["id"]] = a; post(a, 1)
        elif k == "edit": post(sales[a["id"]], -1); sales[a["id"]] = sales[a["id"]] | a; post(sales[a["id"]], 1)
        elif k in ("reject", "delete", "void"): post(sales[a], -1)
        elif k == "restore": post(sales[a], 1)
        elif k == "finish": post(sales[a], -1); sales[a] = sales[a] | dict(done=True); post(sales[a], 1)
        elif k == "customer pays": t["bank"] += a; t["customer"] -= a
        elif k == "we pay agent": t["bank"] -= a; t["agent_payable"] -= a
        elif k == "agent pays us": t["bank"] += a; t["agent_receivable"] -= a
        elif k != "refused": raise ValueError(k)
    return {k: t[k] for k in ACCOUNTS}


# ---------------------------------------------------------------- the cases
def sale(id="s1", route="bulk", fee="1000", service="100", discount="0", vat=False, inclusive=False, paid_by="own", settlement="deducted", commission="0", agent_fee="0", done=True):
    return "sale", dict(id=id, route=route, fee=D(fee), service=D(service), discount=D(discount), vat=vat, inclusive=inclusive, paid_by=paid_by, settlement=settlement,
                        commission=D(commission), agent_fee=D(agent_fee), done=done)
edit = lambda id="s1", **k: ("edit", dict(id=id, **{a: D(v) for a, v in k.items()}))
pay = lambda a: ("customer pays", D(a)); to_agent = lambda a: ("we pay agent", D(a)); from_agent = lambda a: ("agent pays us", D(a))
A = dict(commission="30", agent_fee="5")
CASES = [
    # id, title, status, steps
    ("F01", "Our bank pays the fee, sale on credit", "", [sale()]),
    ("F02", "Our bank pays, customer pays all", "", [sale(vat=True), pay("1105")]),
    ("F03", "Customer pays in advance, then part of it is used", "", [pay("500"), sale(fee="200", service="50")]),
    ("F04", "Part payment", "", [sale(vat=True, discount="10"), pay("600")]),
    ("F05", "Customer's own card pays the fee, with VAT", "", [sale(paid_by="customer", vat=True, discount="10")]),
    ("F06", "Customer's card, agent gives commission and takes a fee", "", [sale(paid_by="customer", **A)]),
    ("F07", "Our bank, commission given back by the agent", "", [sale(**A), from_agent("25")]),
    ("F08", "Agent's card, commission deducted, then settled", "", [sale(paid_by="agent", **A), pay("1100"), to_agent("975")]),
    ("F09", "Agent's card, commission returned later, then settled both ways", "", [sale(paid_by="agent", settlement="deferred", **A), pay("1100"), to_agent("1005"), from_agent("30")]),
    ("F10", "Agent's card, no agent fee", "", [sale(paid_by="agent", commission="30")]),
    ("F11", "Agent's card, only an agent fee", "", [sale(paid_by="agent", agent_fee="5")]),
    ("F12", "Fee only: no charge and no commission", "", [sale(service="0")]),
    ("F13", "Fee only on the agent's card, commission is all we earn", "", [sale(service="0", paid_by="agent", commission="60", fee="76.14", agent_fee="5")]),
    ("F14", "Service only: no government fee", "", [sale(fee="0", service="50", vat=True)]),
    ("F15", "Quick entry, charge typed with VAT inside", "", [sale(route="quick", service="105", discount="10.5", vat=True, inclusive=True, **A)]),
    ("F16", "Quick entry, charge 10.00 with VAT inside (rounding)", "", [sale(route="quick", fee="0", service="10", vat=True, inclusive=True)]),
    ("F17", "Fils: 33.33 with VAT", "", [sale(fee="0.01", service="33.33", vat=True)]),
    ("F18", "Exact half fils: VAT on 0.10 is 0.005", "", [sale(fee="0", service="0.10", vat=True)]),
    ("F19", "Largest usual amounts", "", [sale(fee="999999.99", service="123456.78", vat=True, paid_by="agent", settlement="deferred", commission="54321.09", agent_fee="1234.56")]),
    ("F20", "Correction: charge and fee were typed wrong", "", [sale(vat=False), edit(fee="900", service="150")]),
    ("F21", "Correction: agent and commission added later", "", [sale(), edit(commission="30", agent_fee="5")]),
    ("F22", "Rejected", "", [sale(paid_by="agent", vat=True, **A), ("reject", "s1")]),
    ("F23", "Rejected and restored", "", [sale(vat=True, **A), ("reject", "s1"), ("restore", "s1")]),
    ("F24", "Entry deleted, another one stays", "", [sale(), sale("s2", service="70"), ("delete", "s1")]),
    ("F25", "Invoice cancelled, another one stays", "", [sale(route="invoice", vat=True), sale("s2", route="invoice", vat=True, service="70"), ("void", "s1")]),
    ("F26", "Rejected after the customer paid: the money stays as an advance", "", [sale(route="invoice", vat=True), pay("1105"), ("reject", "s1")]),
    ("F27", "Invoice work not finished: no income yet", "", [sale(route="invoice", vat=True, done=False, **A)]),
    ("F28", "Invoice work finished later", "", [sale(route="invoice", vat=True, done=False, **A), ("finish", "s1")]),
    ("F29", "Discount as large as the charge", "", [sale(discount="100", vat=True)]),
    ("F30", "Discount above the charge, without VAT", "", [sale(service="50", discount="100")]),
    ("F31", "All four ways to pay on one customer", "", [sale("a", vat=True), sale("b", paid_by="customer", vat=True), sale("c", paid_by="agent", **A), sale("d", paid_by="agent", route="quick", vat=True, **A), pay("2000"), to_agent("1000")]),
    ("F32", "Discount above the charge, with VAT (negative tax)", "OPEN PB-D05, PB-D08: refused until finance decides", [("refused", sale(service="50", discount="100", vat=True)[1])]),
    ("F33", "Agent's card without an agent", "refused: nobody would owe the money", [("refused", sale(paid_by="agent")[1] | dict(no_agent=True))]),
    ("F34", "Negative fee", "refused: use reject or delete", [("refused", sale(fee="-10")[1])]),
    ("F35", "100 charge and 10 discount, both typed with VAT inside", "OPEN PB-Q08: how to round", [sale(route="quick", fee="0", service="100", discount="10", vat=True, inclusive=True)]),
]


# ---------------------------------------------------------------- the app
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class App:
    def __init__(self, base, name, settlement="deducted"):
        self.base, self.token = base.rstrip("/") + "/api/v1", None
        self.token = self.ok("POST", "/auth/register", dict(businessName=name, name="Test owner", email=f"{uuid.uuid4().hex}@example.test", password=uuid.uuid4().hex))["accessToken"]
        self.today = self.ok("GET", "/dashboard")["today"]
        self.customer = self.ok("POST", "/customers", dict(name="Made-up customer"))["id"]
        self.agent = self.ok("POST", "/agents", dict(name="Made-up agent", commissionSettlement=settlement))["id"]
        mk = lambda n, **k: self.ok("POST", "/cash-books", dict(name=n, type="debit", **k))["id"]
        self.book = dict(own=mk("Our bank"), customer=mk("Customer card", isCustomerCard=True), agent=mk("Agent card", isServiceAgentCard=True))
        self.rec, self.inv = {}, {}

    def call(self, method, path, body=None):
        h = {"Content-Type": "application/json"} | ({"Authorization": "Bearer " + self.token} if self.token else {})
        req = urllib.request.Request(self.base + path, method=method, headers=h, data=None if body is None else json.dumps(body, default=str).encode())
        try:
            with OPENER.open(req, timeout=60) as x: s, t = x.status, x.read()
        except urllib.error.HTTPError as e: s, t = e.code, e.read()
        return s, json.loads(t, parse_float=D) if t else None

    def ok(self, *a):
        s, r = self.call(*a); assert s in (200, 204), (a, s, r); return r

    def post_sale(self, s):
        agent = self.agent if (s["commission"] or s["agent_fee"] or s["paid_by"] == "agent") and not s.get("no_agent") else None
        if s["route"] == "bulk":
            return self.call("POST", "/bulk-entry", [dict(date=self.today, customerId=self.customer, application=s["id"], amount=s["fee"], cashBookId=self.book[s["paid_by"]], agentId=agent,
                             cusDiscount=s["discount"], serviceCharge=s["service"], agentCommission=s["commission"], agentFee=s["agent_fee"], vat=s["vat"])])
        if s["route"] == "quick":
            return self.call("POST", "/quick-entry", dict(date=self.today, customerId=self.customer, application=s["id"], amount=s["fee"], serviceCharge=s["service"], cusDiscount=s["discount"],
                             vatApplicable=s["vat"], vatInclusive=s["inclusive"], byAgent=agent is not None, agentId=agent, cashBookId=self.book[s["paid_by"]], agentCommission=s["commission"],
                             agentFee=s["agent_fee"], completeNow=s["done"], paid=0))
        inv = self.ok("POST", "/invoices", dict(kind="invoice", date=self.today, customerId=self.customer, vatApplicable=s["vat"], vatInclusive=s["inclusive"],
                      lines=[dict(description=s["id"], qty=1, govFee=s["fee"], serviceFee=s["service"], discount=s["discount"])]))
        self.inv[s["id"]] = inv["id"]
        line = self.ok("GET", "/invoices/" + inv["id"])["records"][0]["id"]
        self.work = dict(agentId=agent, cashBookId=self.book[s["paid_by"]], agentCommission=s["commission"], agentFee=s["agent_fee"])
        return self.call("POST", "/work-items/" + line, self.work | dict(action="complete" if s["done"] else "save"))

    def record(self, id): return next(r for r in self.ok("GET", "/records") if r["application"] == id)

    def do(self, k, a):
        money = lambda ft, fi, tt, ti: self.ok("POST", "/payments", dict(fromType=ft, fromId=fi, toType=tt, toId=ti, amount=a, date=self.today))
        if k == "sale": s, r = self.post_sale(a); assert s == 200, (a, s, r); self.last = a
        elif k == "refused": s, r = self.post_sale(a); assert s == 400, (a, s, r); return r["error"]
        elif k == "edit":
            r = self.record(a["id"]); v = lambda n, f: a.get(n, r[f])
            agent = self.agent if v("commission", "agentCommission") or v("agent_fee", "agentFee") else r["agentId"]
            self.ok("PUT", "/records/" + r["id"], dict(date=r["date"], customerId=r["customerId"], staffId=None, application=r["application"], amount=v("fee", "amount"), cashBookId=r["cashBookId"], agentId=agent,
                    cusDiscount=v("discount", "cusDiscount"), serviceCharge=v("service", "serviceCharge"), vatAmount=r["vatAmount"], agentCommission=v("commission", "agentCommission"), agentFee=v("agent_fee", "agentFee"), version=r["rowVersion"]))
        elif k == "reject": r = self.record(a); self.ok("POST", f"/records/{r['id']}/reject", dict(reason="Finance case", version=r["rowVersion"]))
        elif k == "restore": r = self.record(a); self.ok("POST", f"/records/{r['id']}/restore", dict(version=r["rowVersion"]))
        elif k == "delete": r = self.record(a); self.ok("DELETE", "/records/" + r["id"], dict(reason="Finance case", version=r["rowVersion"]))
        elif k == "void": self.ok("POST", f"/invoices/{self.inv[a]}/void", dict(reason="Finance case", version=self.ok("GET", f"/invoices/{self.inv[a]}")["invoice"]["rowVersion"]))
        elif k == "finish": self.ok("POST", "/work-items/" + self.record(a)["id"], self.work | dict(action="complete"))
        elif k == "customer pays": money("customer", self.customer, "cashBook", self.book["own"])
        elif k == "we pay agent": money("cashBook", self.book["own"], "agent", self.agent)
        elif k == "agent pays us": money("agent", self.agent, "cashBook", self.book["own"])

    def reports(self):
        """What the user sees in the normal reports."""
        ag = self.ok("GET", "/reports/agents")[0]
        return {k: D(str(v)) for k, v in dict(customer=self.ok("GET", "/reports/customers")[0]["balance"], bank=next(b["balance"] for b in self.ok("GET", "/cash-books/summary") if b["id"] == self.book["own"]),
                agent_payable=ag["payable"], agent_receivable=ag["receivable"], vat=self.ok("GET", "/vat")["output"], profit=self.ok("GET", "/reports/profit-loss")["profit"]).items()}


def cutoff_case(base):
    """PB-R03-06: four invoice lines, one finished before the cutoff, one after, one never, one rejected; one part payment."""
    app = App(base, "Cutoff"); t0 = date.fromisoformat(app.today); day = lambda back: t0 - timedelta(days=back)
    #        fee,     service, finished on, rejected
    lines = [("200", "100", day(38), False), ("300", "50", day(10), False), ("0", "80", None, False), ("400", "70", day(39), True)]
    inv = app.ok("POST", "/invoices", dict(kind="invoice", date=day(40), customerId=app.customer, vatApplicable=True, vatInclusive=False,
                 lines=[dict(description=f"line {i}", qty=1, govFee=f, serviceFee=s, discount=0) for i, (f, s, _, _) in enumerate(lines, 1)]))["id"]
    recs = {r["application"]: r["id"] for r in app.ok("GET", "/invoices/" + inv)["records"]}
    for i, (_, _, done, rejected) in enumerate(lines, 1):
        w = dict(cashBookId=app.book["own"], agentCommission=0, agentFee=0, completedOn=done, action="complete" if done else "save")
        app.ok("POST", "/work-items/" + recs[f"line {i}"], w)
        if rejected: app.ok("POST", f"/records/{recs[f'line {i}']}/reject", dict(reason="Finance case", version=next(r["rowVersion"] for r in app.ok("GET", "/invoices/" + inv)["records"] if r["id"] == recs[f"line {i}"])))
    app.ok("POST", "/payments", dict(fromType="customer", fromId=app.customer, toType="cashBook", toId=app.book["own"], amount=400, date=day(30), allocations=[dict(targetId=inv, amount=400)]))
    out = []
    for cut in (39, 35, 20, 0):
        c = day(cut); live = [(D(f), D(s), d) for f, s, d, rej in lines if not rej]
        done = [x for x in live if x[2] and x[2] <= c]; todo = [x for x in live if x not in done]
        total = lambda xs: sum((f + s + R2(s * RATE / 100) for f, s, _ in xs), D(0))
        paid = D(400) if c >= day(30) else D(0)
        advance = min(max(paid - total(done), D(0)), total(todo))
        exp = dict(customer=total(live) - paid, bank=paid - sum(f for f, _, _ in live), income_finished=sum((s for _, s, _ in done), D(0)), income_open=sum((s for _, s, _ in todo), D(0)),
                   billed_not_finished=total(todo), of_it_paid=advance)
        r = app.ok("GET", f"/reports/finance-check?from={day(40)}&to={c}"); i, u = r["income"], r["unfinished"]
        got = dict(customer=r["accounts"][0]["closing"], bank=r["accounts"][1]["closing"], income_finished=i["byCompletionDate"], income_open=i["notFinishedAtCutoff"], billed_not_finished=u["billed"], of_it_paid=u["paidInAdvance"])
        out.append(dict(cutoff=f"day {40 - cut} after the invoice", expected=exp, app={k: D(str(v)) for k, v in got.items()}))
    a = app.ok("GET", f"/reports/finance-check?from={day(40)}&to={day(20)}")["income"]["byCompletionDate"]; b = app.ok("GET", f"/reports/finance-check?from={day(19)}&to={day(0)}")["income"]["byCompletionDate"]
    whole = app.ok("GET", f"/reports/finance-check?from={day(40)}&to={day(0)}")["income"]["byCompletionDate"]
    return out, dict(first_period=a, next_period=b, together=whole)


def run(base):
    from concurrent.futures import ThreadPoolExecutor
    def one(case):
        id, title, status, steps = case
        app = App(base, id, next((a["settlement"] for k, a in steps if k in ("sale", "refused")), "deducted"))
        said = [app.do(k, a) for k, a in steps]
        return dict(id=id, title=title, status=status, steps=steps, expected=expected(steps), app=app.reports(), said=next((x for x in said if x), ""))
    with ThreadPoolExecutor(6) as p: return list(p.map(one, CASES))


if __name__ == "__main__":
    base, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    rows = run(base); bad = 0
    with open(out / "finance_cases_results.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["case", "title", "policy"] + [f"{p}_{a}" for a in ACCOUNTS for p in ("expected", "app")] + ["result"])
        for r in rows:
            diff = [a for a in ACCOUNTS if r["expected"][a] != r["app"][a]]
            result = ("REFUSED as expected: " + r["said"]) if r["said"] else "MATCH" if not diff else "DIFFERENT: " + ", ".join(f"{a} {r['expected'][a]} / {r['app'][a]}" for a in diff)
            bad += bool(diff) and not r["status"]
            r["result"] = result
            w.writerow([r["id"], r["title"], r["status"]] + [x for a in ACCOUNTS for x in (r["expected"][a], r["app"][a])] + [result]); print(r["id"], r["title"], "->", result, f"[{r['status']}]" if r["status"] else "")
    cuts, periods = cutoff_case(base)
    for c in cuts:
        same = c["expected"] == c["app"]; bad += not same; print("cutoff", c["cutoff"], "MATCH" if same else f"DIFFERENT {c}")
    ok = periods["first_period"] + periods["next_period"] == periods["together"]; bad += not ok
    print("income of two neighbouring periods = income of both together:", periods, "MATCH" if ok else "DIFFERENT")
    (out / "finance_cases_results.json").write_text(json.dumps(dict(cases=rows, cutoffs=cuts, periods=periods), default=str, indent=1), encoding="utf-8")
    m = sum(r["result"] == "MATCH" for r in rows); f = sum(r["result"].startswith("REFUSED") for r in rows)
    print(f"{len(rows)} cases: {m} match, {f} refused as expected, {len(rows) - m - f} different because of an open rule; {len(cuts)} cutoffs; unexpected differences: {bad}")
    sys.exit(bad > 0)
