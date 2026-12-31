#!/usr/bin/env python3
"""Makes P03_FINANCE_CASES.xlsx for the finance reviewer from finance_cases_results.json. The expected amounts are live formulas in the workbook, so they are
a second calculation next to finance_cases.py.  python make_workbook.py <results.json> <output.xlsx>"""
import json, sys
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
R = json.load(open(sys.argv[1])); wb = Workbook()
HEAD, INPUT, CALC = (PatternFill("solid", fgColor=c) for c in ("1F4E79", "FFF8E1", "EAF2FB")); BLUE = Font(name="Arial", size=10, color="0000FF"); BASE = Font(name="Arial", size=10); thin = Side(style="thin", color="D9D9D9")
NUM = '#,##0.00;-#,##0.00;0.00'
def head(ws, row, names, widths):
    for i, (n, w) in enumerate(zip(names, widths), 1):
        c = ws.cell(row, i, n); c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical="center"); ws.column_dimensions[L(i)].width = w
    ws.row_dimensions[row].height = 45
def put(ws, r, c, v, font=BASE, fill=None, fmt=None, wrap=False):
    x = ws.cell(r, c, v); x.font = font; x.border = Border(bottom=thin); x.alignment = Alignment(wrap_text=wrap, vertical="top")
    if fill: x.fill = fill
    if fmt: x.number_format = fmt
def title(ws, text, sub): ws["A1"] = text; ws["A1"].font = Font(name="Arial", size=14, bold=True); ws["A2"] = sub; ws["A2"].font = Font(name="Arial", size=10, italic=True)

# ---- read me
ws = wb.active; ws.title = "Read me"; ws.column_dimensions["A"].width = 118; title(ws, "ProBookz P03: finance cases for review", "Made-up data. NOT signed by finance.")
for i, t in enumerate(["What to do: open the sheet Cases. For each case look at the steps and the six results. Write Yes or No and your name in the two yellow columns.",
    "The sheet Steps shows how every number is made. Blue cells are inputs; the other cells are formulas. Change an input and the results change.",
    "The sheet Cutoff shows an invoice with four lines on four report days. The sheet Decisions has the rules that are still missing.", "",
    "Signs: Customer + owes us. Our bank + money comes in. We owe agent + our debt goes up. Agent owes us + the agent's debt goes up. VAT + we owe the tax office. Profit + we earn.",
    "Check on every step: customer + our bank + agent owes us - we owe agent = VAT + profit + profit of work that is not finished. The column Check must be 0.",
    "Rules used: VAT is on service charge minus discount, not on the government fee. A half fils is rounded up, amount by amount. When the customer's own card pays the fee, the fee is not in our books.",
    "Agent's card, commission deducted: we owe fee - commission + agent fee. Commission returned later: we owe fee + agent fee, and the agent owes us the commission. (Owner decision of 19 Dec 2026, README section 12.)",
    "Profit of an invoice line counts only when the work is finished. The app values come from the normal reports of the running app after the same steps."], 4): ws.cell(i, 1, t).font = BASE; ws.cell(i, 1).alignment = Alignment(wrap_text=True)

# ---- steps
st = wb.create_sheet("Steps"); title(st, "Steps: inputs and formulas", "VAT rate"); st["B2"] = 5; st["B2"].font = BLUE; st["B2"].fill = INPUT; st["C2"] = "%"
names = ["Case", "Step", "What happens", "Post (1) or take back (-1)", "Fee paid by", "Commission is", "Government fee", "Service charge typed", "Discount typed", "VAT charged (1/0)", "VAT inside the typed amounts (1/0)", "Commission", "Agent fee", "Work finished (1/0)",
         "Customer pays us", "We pay agent", "Agent pays us", "Service charge without VAT", "Discount without VAT", "Customer", "Our bank", "We owe agent", "Agent owes us", "VAT", "Profit", "Profit, work not finished", "Check"]
head(st, 4, names, [7, 6, 34, 11, 11, 12, 13, 13, 11, 10, 12, 12, 10, 10, 12, 12, 12, 13, 12, 13, 13, 13, 13, 11, 12, 12, 9]); r = 5
def line(case, n, what, sign=0, s=None, pay=(0, 0, 0)):
    global r
    vals = [case, n, what, sign] + ([s["paid_by"], s["settlement"], float(s["fee"]), float(s["service"]), float(s["discount"]), int(s["vat"]), int(s["inclusive"]), float(s["commission"]), float(s["agent_fee"]), int(s["done"])] if s else ["", "", 0, 0, 0, 0, 0, 0, 0, 0]) + [float(x) for x in pay]
    for i, v in enumerate(vals, 1): put(st, r, i, v, BLUE if i > 3 else BASE, INPUT if i > 3 else None, NUM if i in (7, 8, 9, 12, 13, 15, 16, 17) else None)
    k = r; f = [f"=IF(K{k}=1,ROUND(H{k}*100/(100+$B$2),2),ROUND(H{k},2))", f"=IF(K{k}=1,ROUND(I{k}*100/(100+$B$2),2),ROUND(I{k},2))",
        f'=D{k}*(IF(E{k}="customer",0,G{k})+R{k}-S{k}+J{k}*ROUND((R{k}-S{k})*$B$2/100,2))-O{k}', f'=D{k}*IF(E{k}="own",-G{k},0)+O{k}-P{k}+Q{k}',
        f'=D{k}*IF(E{k}="agent",G{k}+M{k}-IF(F{k}="deducted",L{k},0),0)-P{k}', f'=D{k}*IF(E{k}="agent",IF(F{k}="deferred",L{k},0),L{k}-M{k})-Q{k}', f"=D{k}*J{k}*ROUND((R{k}-S{k})*$B$2/100,2)",
        f"=D{k}*N{k}*(R{k}-S{k}+L{k}-M{k})", f"=D{k}*(1-N{k})*(R{k}-S{k}+L{k}-M{k})", f"=ROUND(T{k}+U{k}+W{k}-V{k}-X{k}-Y{k}-Z{k},2)"]
    for i, v in enumerate(f, 18): put(st, r, i, v, BASE, CALC, NUM)
    r += 1
for c in R["cases"]:
    sales, n = {}, 0
    for kind, a in c["steps"]:
        n += 1
        if kind == "sale": sales[a["id"]] = a; line(c["id"], n, "Sale" + (f" {a['id']}" if len([1 for k, _ in c['steps'] if k == 'sale']) > 1 else ""), 1, a)
        elif kind == "refused": line(c["id"], n, "Refused by the app, nothing saved", 0, a)
        elif kind == "edit": line(c["id"], n, "Correction: old values out", -1, sales[a["id"]]); sales[a["id"]] = sales[a["id"]] | a; line(c["id"], n, "Correction: new values in", 1, sales[a["id"]])
        elif kind == "finish": line(c["id"], n, "Work finished: open work out", -1, sales[a]); sales[a] = sales[a] | {"done": True}; line(c["id"], n, "Work finished: finished work in", 1, sales[a])
        elif kind in ("reject", "delete", "void"): line(c["id"], n, {"reject": "Rejected", "delete": "Deleted", "void": "Invoice cancelled"}[kind], -1, sales[a])
        elif kind == "restore": line(c["id"], n, "Restored", 1, sales[a])
        else: line(c["id"], n, kind[0].upper() + kind[1:], pay=tuple(a if kind == k else 0 for k in ("customer pays", "we pay agent", "agent pays us")))
last = r - 1; st.freeze_panes = "D5"; st.auto_filter.ref = f"A4:{L(len(names))}{last}"

# ---- cases
cs = wb.create_sheet("Cases", 1); title(cs, "Cases: expected (from Steps) and what the app reports", "Difference must be 0.00 everywhere")
acc = [("customer", "Customer", "T"), ("bank", "Our bank", "U"), ("agent_payable", "We owe agent", "V"), ("agent_receivable", "Agent owes us", "W"), ("vat", "VAT", "X"), ("profit", "Profit", "Y")]
head(cs, 4, ["Case", "What", "Open rule or note"] + [f"{n}: {p}" for _, n, _ in acc for p in ("expected", "app")] + ["Largest difference", "App result", "Finance agrees? (Yes / No)", "Name, date, remark"], [7, 46, 34] + [12] * 12 + [12, 40, 14, 30])
for r, c in enumerate(R["cases"], 5):
    put(cs, r, 1, c["id"]); put(cs, r, 2, c["title"], wrap=True); put(cs, r, 3, c["status"], wrap=True)
    for i, (k, _, col) in enumerate(acc):
        put(cs, r, 4 + 2 * i, f"=SUMIFS(Steps!${col}$5:${col}${last},Steps!$A$5:$A${last},$A{r})", BASE, CALC, NUM); put(cs, r, 5 + 2 * i, float(c["app"][k]), BLUE, None, NUM)
    put(cs, r, 16, "=ROUND(MAX(" + ",".join(f"ABS({L(4 + 2 * i)}{r}-{L(5 + 2 * i)}{r})" for i in range(6)) + "),2)", BASE, CALC, NUM); put(cs, r, 17, c["said"] or "Saved", wrap=True); put(cs, r, 18, None, BASE, INPUT); put(cs, r, 19, None, BASE, INPUT)
end = 4 + len(R["cases"]); cs.freeze_panes = "D5"
cs.conditional_formatting.add(f"P5:P{end}", FormulaRule(formula=["P5<>0"], fill=PatternFill("solid", bgColor="F8CBAD")))
put(cs, end + 2, 2, "Cases with a difference", Font(name="Arial", size=10, bold=True)); put(cs, end + 2, 4, f'=COUNTIF(P5:P{end},"<>0")', Font(name="Arial", size=10, bold=True)); cs.page_setup.orientation = "landscape"; cs.page_setup.fitToWidth = 1; cs.page_setup.fitToHeight = 0; cs.sheet_properties.pageSetUpPr.fitToPage = True

# ---- cutoff
cu = wb.create_sheet("Cutoff"); title(cu, "One invoice, four lines, four report days", "The customer paid 400.00 on day 10. Day 0 is the invoice day. VAT 5%.")
head(cu, 4, ["Line", "Government fee (our bank)", "Service charge", "Finished on day (empty = not finished)", "Rejected (1/0)", "Total with VAT"], [30, 16, 16, 18, 14, 16, 14, 14, 14, 14])
for i, (f, s, d, x) in enumerate([(200, 100, 2, 0), (300, 50, 30, 0), (0, 80, None, 0), (400, 70, 1, 1)], 5):
    put(cu, i, 1, f"Line {i - 4}")
    for k, v in enumerate((f, s, d, x), 2): put(cu, i, k, v, BLUE, INPUT, NUM if k < 4 else None)
    put(cu, i, 6, f"=(1-E{i})*(B{i}+C{i}+ROUND(C{i}*0.05,2))", BASE, CALC, NUM)
put(cu, 10, 1, "Payment: day, amount"); put(cu, 10, 2, 10, BLUE, INPUT); put(cu, 10, 3, 400, BLUE, INPUT, NUM)
for i, n in enumerate(["Report day"] + [x for d in (1, 5, 20, 40) for x in (f"Day {d}: expected", f"Day {d}: app")], 1):
    c = cu.cell(12, i, n); c.font = Font(name="Arial", size=10, bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(wrap_text=True)
fin = lambda d: f'(D5:D8<>"")*(D5:D8<={d})*(1-E5:E8)'
rows = [("customer", "Customer owes us", lambda d: f"=SUM(F5:F8)-IF({d}>=B10,C10,0)"), ("bank", "Our bank", lambda d: f"=IF({d}>=B10,C10,0)-SUMPRODUCT(B5:B8*(1-E5:E8))"),
        ("income_finished", "Income of finished work", lambda d: f"=SUMPRODUCT({fin(d)}*C5:C8)"), ("income_open", "Income not earned yet", lambda d: f"=SUMPRODUCT((1-E5:E8)*C5:C8)-SUMPRODUCT({fin(d)}*C5:C8)"),
        ("billed_not_finished", "Billed, work not finished", lambda d: f"=SUM(F5:F8)-SUMPRODUCT({fin(d)}*F5:F8)"), ("of_it_paid", "of it already paid (held in advance)", lambda d: f"=MIN(MAX(IF({d}>=B10,C10,0)-SUMPRODUCT({fin(d)}*F5:F8),0),SUM(F5:F8)-SUMPRODUCT({fin(d)}*F5:F8))")]
for i, (k, n, f) in enumerate(rows, 13):
    put(cu, i, 1, n)
    for j, (d, c) in enumerate(zip((1, 5, 20, 40), R["cutoffs"])): put(cu, i, 2 + 2 * j, f(d), BASE, CALC, NUM); put(cu, i, 3 + 2 * j, float(c["app"][k]), BLUE, None, NUM)
put(cu, 20, 1, "Largest difference", Font(name="Arial", size=10, bold=True)); put(cu, 20, 2, "=ROUND(MAX(" + ",".join(f"ABS({L(2 + 2 * j)}{i}-{L(3 + 2 * j)}{i})" for j in range(4) for i in range(13, 19)) + "),2)", BASE, CALC, NUM)
put(cu, 22, 1, "Income by finished work, first 20 days"); put(cu, 22, 2, float(R["periods"]["first_period"]), BLUE, None, NUM); put(cu, 23, 1, "Income by finished work, next 20 days"); put(cu, 23, 2, float(R["periods"]["next_period"]), BLUE, None, NUM); put(cu, 24, 1, "Both together in one report"); put(cu, 24, 2, float(R["periods"]["together"]), BLUE, None, NUM); put(cu, 25, 1, "Counted twice or lost"); put(cu, 25, 2, "=B22+B23-B24", BASE, CALC, NUM)

# ---- decisions
de = wb.create_sheet("Decisions"); title(de, "Decisions that finance or the owner must make", "Until then the app does what is in the column Now"); head(de, 4, ["Question", "Rule that is missing", "Now", "Example", "Your decision", "Name, date"], [16, 52, 52, 52, 36, 22])
for i, x in enumerate([("PB-D05 (P7)", "Fixed commission for a referrer: from the day of the entry, or only when the work is finished?", "From the day of the entry, as in the supplied app. The P&L shows how much of it is on unfinished work.", "Charge 100, commission 20, work not finished: gross profit 0, commission 20, net -20."),
    ("PB-D05, PB-D08", "Discount above the service charge with VAT: is VAT negative, zero, or must there be a credit note?", "Refused. Without VAT it can be saved.", "Charge 50, discount 100: VAT would be -2.50."),
    ("PB-Q13", "Income in the month of the entry, or in the month in which the work was finished?", "Reports use the month of the entry when the work is finished. So an old month changes when old work is finished. The finance check shows both.", "Invoice in October, finished in November: the income appears in October."),
    ("PB-Q08", "Amounts typed with VAT inside: round each amount or the total?", "Each amount. The total can differ by one fils.", "100.00 - 10.00 with VAT inside gives 90.01 (case F35). 3 x 10.00 gives 29.99."),
    ("PB-Q09", "Which VAT rate: the rate on the invoice day or on the day of saving? How is an issued invoice corrected?", "The rate of the day of saving. An issued invoice keeps its rate when it is edited. There is no credit note yet.", "Rate changes from 5% to 10%: old invoices stay at 5%."),
    ("PB-Q07", "Commission or agent fee on an entry without an agent: allowed?", "Allowed. It counts in the profit, but no agent owes it. The finance check lists these entries.", "Commission 30 without an agent: profit 30, and nobody owes 30."),
    ("New", "Rejected line of an invoice: must the printed invoice change?", "The balance leaves the line out, but the printed total still has it.", "Invoice 200 with a rejected line of 100: printed 200, customer owes 100.")], 5):
    for j, v in enumerate(x, 1): put(de, i, j, v, wrap=True)
    put(de, i, 5, None, BASE, INPUT); put(de, i, 6, None, BASE, INPUT)
wb.save(sys.argv[2])
