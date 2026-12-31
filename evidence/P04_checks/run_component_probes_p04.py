#!/usr/bin/env python3
"""P00-W04 probes: tenancy, roles, file store, numbering, input checks. Synthetic data, disposable local
database only. Each line states what was tried and what the running application answered.

  python run_component_probes.py http://localhost:5080 <output folder>
"""
import json, sys, urllib.error, urllib.request, uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE, OUT = sys.argv[1].rstrip("/") + "/api/v1", Path(sys.argv[2])
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
log = []


def call(tok, method, path, body=None, raw=None, ctype="application/json"):
    h = {"Content-Type": ctype} | ({"Authorization": "Bearer " + tok} if tok else {})
    req = urllib.request.Request(BASE + path, method=method, headers=h, data=raw if raw is not None else None if body is None else json.dumps(body).encode())
    try:
        with OPENER.open(req, timeout=60) as x: s, t = x.status, x.read()
    except urllib.error.HTTPError as e: s, t = e.code, e.read()
    try: return s, json.loads(t) if t else None
    except ValueError: return s, t


def ok(*a, **k):
    s, r = call(*a, **k)
    assert s in (200, 204), (a[1:], s, r)
    return r


def note(area, tried, seen): log.append(dict(area=area, tried=tried, observed=seen)); print(f"[{area}] {tried} -> {seen}")


def register(name):
    return ok(None, "POST", "/auth/register", dict(businessName=name, name="Owner", email=f"{uuid.uuid4().hex}@example.test", password=uuid.uuid4().hex))["accessToken"]


def invite(owner, role):
    link = ok(owner, "POST", "/team/invitations", dict(email=f"{uuid.uuid4().hex}@example.test", role=role))["link"]
    return ok(None, "POST", "/auth/accept-invite", dict(token=link.rsplit("/", 1)[1], name=role, password=uuid.uuid4().hex))["accessToken"]


def upload(tok, typ, oid, name, data):
    b = uuid.uuid4().hex
    body = b"".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in (("ownerType", typ), ("ownerId", oid)))
    body += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\nContent-Type: application/pdf\r\n\r\n'.encode() + data + f"\r\n--{b}--\r\n".encode()
    return call(tok, "POST", "/files", raw=body, ctype="multipart/form-data; boundary=" + b)


A, B = register("Tenant A"), register("Tenant B")
today = ok(A, "GET", "/dashboard")["today"]
ca = ok(A, "POST", "/customers", dict(name="A customer"))["id"]; cb = ok(B, "POST", "/customers", dict(name="B customer"))["id"]
bookA = ok(A, "GET", "/cash-books")[0]["id"]; bookB = ok(B, "GET", "/cash-books")[0]["id"]
row = lambda c, **k: dict(date=today, customerId=c, application="Synthetic", amount=0, cashBookId=None, agentId=None, cusDiscount=0, serviceCharge=100, agentCommission=0, agentFee=0, vat=False) | k
ok(A, "POST", "/bulk-entry", [row(ca)]); recA = ok(A, "GET", "/records")[0]["id"]
invA = ok(A, "POST", "/invoices", dict(kind="invoice", date=today, customerId=ca, vatApplicable=False, lines=[dict(description="X", qty=1, govFee=0, serviceFee=100, discount=0)]))["id"]

# --- tenancy
for m, p, body in (("GET", f"/customers/{ca}", None), ("GET", f"/invoices/{invA}", None), ("POST", f"/invoices/{invA}/void", {"reason": "Probe"}), ("POST", f"/records/{recA}/reject", {"reason": "Probe"}), ("DELETE", f"/customers/{ca}", None),
                   ("GET", f"/reports/customers/{ca}/statement", None)):
    note("tenancy", f"B: {m} A's {p.split('/')[1]}", call(B, m, p, body)[0])
note("tenancy", "B list of records / customers contains A's rows", [len(ok(B, "GET", "/records")), any(c["id"] == ca for c in ok(B, "GET", "/customers"))])
note("tenancy", "B bulk entry using A's customer id", call(B, "POST", "/bulk-entry", [row(ca)]))
s, r = call(B, "POST", "/bulk-entry", [row(cb, cashBookId=bookA, amount=70)]); note("tenancy", "B bulk entry paid from A's cash book id", [s, r])
note("tenancy", "A's cash book balance after that", next(x["balance"] for x in ok(A, "GET", "/cash-books/summary") if x["id"] == bookA))
note("tenancy", "B's saved row still holds A's cash book id", any(r["cashBookId"] == bookA for r in ok(B, "GET", "/records")))
s, r = call(B, "POST", "/payments", dict(fromType="customer", fromId=ca, toType="cashBook", toId=bookB, amount=5, date=today)); note("tenancy", "B payment from A's customer id", [s, r])
note("tenancy", "no token", call(None, "GET", "/records")[0])

# --- roles, approval and locking
staff, pro, acct = (invite(A, r) for r in ("staff", "pro", "accountant"))
st = ok(A, "GET", "/settings"); st["approvals"] = True; ok(A, "PUT", "/settings", st)
ok(A, "POST", "/bulk-entry", [row(ca)]); rec = next(r for r in ok(A, "GET", "/records") if r["status"] == "pending")["id"]
note("roles", "staff approves", call(staff, "POST", f"/records/{rec}/approve")[0])
ok(A, "POST", f"/records/{rec}/approve"); ok(A, "POST", f"/records/{rec}/approve")
note("roles", "status after two approvals by the same owner login", next(r for r in ok(A, "GET", "/records") if r["id"] == rec)["status"])
edit = dict(date=today, customerId=ca, application="Changed", amount=0, cusDiscount=0, serviceCharge=999, vatAmount=0, agentCommission=0, agentFee=0)
s, r = call(staff, "PUT", f"/records/{rec}", edit); note("roles", "STAFF edits a finally approved row (100 to 999)", [s, r.get("serviceCharge"), r.get("status")])
s, r = call(pro, "PUT", f"/records/{rec}", edit | dict(serviceCharge=555)); note("roles", "PRO edits a finally approved row", [s, r.get("serviceCharge"), r.get("status")])
note("roles", "PRO posts bulk entry", call(pro, "POST", "/bulk-entry", [row(ca)])[0])
s, r = call(pro, "POST", "/customers", dict(name="Made by PRO", openingBalance=5000)); note("roles", "PRO creates a customer with a 5000 opening balance", s)
note("roles", "staff opens P&L / VAT / audit", [call(staff, "GET", p)[0] for p in ("/reports/profit-loss", "/vat", "/team/audit")])
s, r = call(staff, "GET", "/records"); note("roles", "staff record list returns profit figures", "profit" in r[0])
sid = ok(A, "POST", "/staff", dict(name="Synthetic staff", basic=4000, iban="SYNTHETIC"))["id"]
s, r = call(staff, "GET", "/staff"); note("roles", "staff list seen by a staff login shows salary", [s, r[0].get("basic"), r[0].get("iban")])
note("roles", "accountant approves", call(acct, "POST", f"/records/{rec}/approve")[0])

# --- file store
pdf = b"%PDF-1.4 synthetic " + uuid.uuid4().bytes
s, f = upload(A, "customer", ca, "scan.pdf", pdf); note("files", "upload a PDF to a customer", [s, f.get("contentType"), f.get("size")])
s, back = call(A, "GET", f"/files/{f['id']}"); note("files", "download returns the same bytes", [s, back == pdf])
note("files", "tenant B downloads / deletes it", [call(B, m, f"/files/{f['id']}")[0] for m in ("GET", "DELETE")])
note("files", "HTML renamed to .pdf", list(upload(A, "customer", ca, "x.pdf", b"<html>")))
note("files", "file just over 10 MB", list(upload(A, "customer", ca, "big.pdf", b"%PDF-" + b"0" * (10 * 1024 * 1024))))
s, sf = upload(A, "staff", sid, "passport.pdf", pdf); note("files", "staff login reads another person's HR file", call(staff, "GET", f"/files/{sf['id']}")[0])
note("files", "PRO login reads a customer's file", call(pro, "GET", f"/files/{f['id']}")[0])
exp = ok(A, "GET", "/data/export"); note("files", "backup export mentions the uploaded file", "scan.pdf" in json.dumps(exp))
note("files", "delete by uploader, then download", [call(A, m, f"/files/{f['id']}")[0] for m in ("DELETE", "GET")])

# --- numbering, retries and input checks
with ThreadPoolExecutor(12) as ex:
    inv = dict(kind="invoice", date=today, customerId=cb, vatApplicable=False, lines=[dict(description="N", qty=1, govFee=0, serviceFee=1, discount=0)])
    out = list(ex.map(lambda _: call(B, "POST", "/invoices", inv), range(40)))
nos = [r["no"] for s, r in out if s == 200]; note("numbering", "40 invoices posted by 12 parallel clients: saved, unique numbers", [len(nos), len(set(nos))])
q = ok(B, "POST", "/invoices", inv | dict(kind="quotation"))["id"]
with ThreadPoolExecutor(6) as ex: conv = list(ex.map(lambda _: call(B, "POST", f"/invoices/{q}/convert")[0], range(6)))
made = sum(1 for i in ok(B, "GET", "/invoices") if ok(B, "GET", f"/invoices/{i['id']}")["invoice"]["fromQuoteId"] == q)
note("retry", "same quotation converted by 6 parallel requests: answers, invoices made", [sorted(conv), made])
n0 = len(ok(B, "GET", "/records")); [ok(B, "POST", "/bulk-entry", [row(cb, applicationNo="SAME-1")]) for _ in range(2)]
note("retry", "identical bulk row sent twice: rows added", len(ok(B, "GET", "/records")) - n0)
note("input", "bulk entry with a negative government fee and service charge", list(call(B, "POST", "/bulk-entry", [row(cb, amount=-500, serviceCharge=-100)])))
ok(A, "PUT", f"/customers/{ca}", dict(name="A customer", creditLimit=1, creditMode="block"))
note("input", "customer over a BLOCK credit limit: invoice / bulk entry", [call(A, "POST", "/invoices", inv | dict(customerId=ca))[0], call(A, "POST", "/bulk-entry", [row(ca)])[0]])
note("input", "badly formed JSON body", call(B, "POST", "/bulk-entry", raw=b'{"x":', ctype="application/json")[0])

# --- restore of a backup into an empty business
C = register("Tenant C"); s, r = call(C, "POST", "/data/import", ok(B, "GET", "/data/export"))
note("backup", "export B, import into empty C", [s, r if s != 200 else r["imported"]])
tot = lambda t: [sum(c["balance"] for c in ok(t, "GET", "/reports/customers")), len(ok(t, "GET", "/records")), len(ok(t, "GET", "/invoices"))]
note("backup", "customer balance total / records / invoices, B then C", [tot(B), tot(C)])
OUT.mkdir(parents=True, exist_ok=True); (OUT / "component_probe_results.json").write_text(json.dumps(log, indent=1), encoding="utf-8")
