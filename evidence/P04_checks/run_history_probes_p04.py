#!/usr/bin/env python3
"""P00-W04 probes: audit history, issued-invoice VAT rate and opening corrections. Synthetic data, disposable database.

  python run_history_probes.py http://localhost:5080 <output folder>
"""
import json, sys, urllib.error, urllib.request, uuid
from pathlib import Path

BASE, OUT = sys.argv[1].rstrip("/") + "/api/v1", Path(sys.argv[2])
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
log = []


def ok(tok, method, path, body=None):
    h = {"Content-Type": "application/json"} | ({"Authorization": "Bearer " + tok} if tok else {})
    req = urllib.request.Request(BASE + path, method=method, headers=h, data=None if body is None else json.dumps(body).encode())
    with OPENER.open(req, timeout=60) as x: t = x.read()
    return json.loads(t) if t else None


def note(tried, seen): log.append(dict(area="history", tried=tried, observed=seen)); print(f"{tried} -> {seen}")


t = ok(None, "POST", "/auth/register", dict(businessName="History probe", name="Owner", email=f"{uuid.uuid4().hex}@example.test", password=uuid.uuid4().hex))["accessToken"]
today = ok(t, "GET", "/dashboard")["today"]
cust = ok(t, "POST", "/customers", dict(name="Synthetic"))
audit = lambda: ok(t, "GET", "/team/audit?take=500")

n = len(audit()); ok(t, "PUT", "/settings", ok(t, "GET", "/settings") | dict(approvals=True))
note("audit rows added by a settings change", len(audit()) - n)

row = dict(date=today, customerId=cust["id"], application="Synthetic", amount=0, cashBookId=None, agentId=None, cusDiscount=0, serviceCharge=100, agentCommission=0, agentFee=0, vat=False)
ok(t, "POST", "/bulk-entry", [row, row]); ids = [r["id"] for r in ok(t, "GET", "/records")]
n = len(audit()); ok(t, "POST", f"/records/{ids[0]}/approve")
note("audit rows added by approving one row", len(audit()) - n)
n = len(audit()); found = ok(t, "GET", "/records/review-set?step=final")["rows"]; done = ok(t, "POST", "/records/review", dict(step="final", rows=[dict(id=x["id"], version=x["rowVersion"]) for x in found]))["decided"]
note("final approval of all found: rows approved, audit rows added", [done, len(audit()) - n])

inv = dict(kind="invoice", date=today, customerId=cust["id"], vatApplicable=True, lines=[dict(description="X", qty=1, govFee=0, serviceFee=100, discount=0)])
i = ok(t, "POST", "/invoices", inv); before = [i["vatRate"], i["vat"]]
ok(t, "PUT", "/settings", ok(t, "GET", "/settings") | dict(vatRate=10))
kept = ok(t, "GET", f"/invoices/{i['id']}")["invoice"]; same = [dict(id=x["id"]) | inv["lines"][0] for x in kept["lines"]]
e = ok(t, "PUT", f"/invoices/{i['id']}", inv | dict(note="only the note changed", lines=same))
note("issued invoice [rate, VAT]: when issued, after Settings changed to 10%, after editing only the note", [before, [kept["vatRate"], kept["vat"]], [e["vatRate"], e["vat"]]])

for kind in ("invoice", "quotation"):
    d = ok(t, "POST", "/invoices", inv | dict(kind=kind, lines=inv["lines"] * 2)); own = [dict(id=x["id"]) | inv["lines"][0] for x in d["lines"]]
    def edit(lines):
        try: return [200, len(ok(t, "PUT", f"/invoices/{d['id']}", inv | dict(kind=kind, lines=lines))["lines"])]
        except urllib.error.HTTPError as x: return [x.code, json.loads(x.read())]
    note(f"saved {kind}: edit both lines / remove one line / add one new line", [edit(own), edit(own[:1]), edit(own[:1] + inv["lines"])])

n = len(audit()); 
try: c = ok(t, "PUT", f"/customers/{cust['id']}", cust | dict(openingBalance=5000)); seen = c["openingBalance"]
except urllib.error.HTTPError as e: seen = [e.code, json.loads(e.read())["error"]]
note("P02: customer opening changed on the normal form without a reason: answer, audit rows added", [seen, len(audit()) - n])
c = ok(t, "GET", f"/customers/{cust['id']}")
OUT.mkdir(parents=True, exist_ok=True); (OUT / "history_probe_results.json").write_text(json.dumps(log, indent=1), encoding="utf-8")
