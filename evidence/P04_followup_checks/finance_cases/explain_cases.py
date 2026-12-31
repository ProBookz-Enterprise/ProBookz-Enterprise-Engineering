"""Writes P03_FINANCE_CASES_EXPLAINED.md: explain_cases.py <finance_cases_results.json> <git tree> <output file>"""
import json,sys
from decimal import Decimal as D
d=json.load(open(sys.argv[1])); T=sys.argv[2]
m=lambda x:f"{D(str(x)):,.2f}"
N=[('customer','Customer owes us'),('bank','Our bank'),('agent_payable','We owe the agent'),('agent_receivable','The agent owes us'),('vat','VAT'),('profit','Profit')]
PAY={'own':'our bank pays the government fee','customer':"the customer's own card pays the government fee",'agent':"the agent's card pays the government fee"}
FORM={'bulk':'Bulk entry','quick':'Quick entry','invoice':'Invoice'}
def sale(p):
    z=[f"{FORM[p['route']]}: government fee {m(p['fee'])}, service charge {m(p['service'])}"]
    if D(p['discount']): z.append(f"discount {m(p['discount'])}")
    z.append('VAT 5%'+(' already inside the typed charge and discount' if p['inclusive'] else ' on top') if p['vat'] else 'no VAT')
    if D(p['fee']): z.append(PAY[p['paid_by']]+(', no agent chosen' if p.get('no_agent') else ''))
    if D(p['commission']): z.append(f"commission {m(p['commission'])}"+(' (the agent returns it later)' if p['paid_by']=='agent' and p['settlement']=='deferred' else ' (taken off what we owe the agent)' if p['paid_by']=='agent' else ' (the agent owes it to us)'))
    if D(p['agent_fee']): z.append(f"agent fee {m(p['agent_fee'])}")
    if not p['done']: z.append('work not finished')
    return ', '.join(z)
LAB={'fee':'government fee','service':'service charge','commission':'commission','agent_fee':'agent fee'}
def step(s,ids):
    k,x=s[0],s[1]; which=lambda i:'' if len(ids)<2 else ' number '+str(ids.index(i)+1)
    if k in('sale','refused'): return sale(x)
    if k=='edit': return 'The entry is corrected: '+', '.join(f"{LAB[a]} {m(b)}" for a,b in x.items() if a!='id')
    if k in('customer pays','we pay agent','agent pays us'): return {'customer pays':'The customer pays us','we pay agent':'We pay the agent','agent pays us':'The agent pays us'}[k]+' '+m(x)
    return {'reject':'Entry{} is rejected','restore':'Entry{} is restored','delete':'Entry{} is deleted','void':'Invoice{} is cancelled','finish':'The work of entry{} is finished'}[k].format(which(x))
OPEN={}
def o(ids,rule,owner,ref):
    for i in ids.split(): OPEN[i]=(rule,owner,ref)
base='Workbook of the customer, sheet Cases'
o('F06 F07 F08 F09 F10 F11 F13 F19 F21 F31','The agent fee is added to what we owe the agent, or taken off what the agent owes us. The commission is our income. The two agent balances are not set off against each other automatically','Customer owner and finance','PB-D04, PB-Q06')
o('F15 F16 F17 F18 F35','Every amount is rounded to two decimals, half a fils up. With VAT inside, charge and discount are rounded one by one','Finance','PB-Q08')
o('F20 F24 F25','A correction replaces the old amounts. A deleted entry or a cancelled invoice counts for nothing, and the log keeps it. No reversal document is made','Customer owner and finance','PB-Q20, GAP-081')
o('F22 F23 F26','A rejected entry counts for nothing, for every date. Money already received stays as an advance of the customer','Finance','PB-Q13, PB-Q20, GAP-082')
o('F27 F28','The invoice counts for customer, bank, agent and VAT from its date. The profit counts only when the work is finished','Customer owner and finance','PB-Q13')
o('F30','Without VAT, a discount above the charge is saved as a loss','Finance','PB-D05, PB-D08')
o('F32','Refused. This is a technical safety measure, not an approved tax rule','Finance','PB-D05, PB-D08, GAP-002')
o('F33','Refused, because nobody would owe the money','Finance','GAP-075')
o('F34','Refused. An entry is taken back by rejecting or deleting it','Finance','PB-Q20')
VAT='VAT 5% on service charge less discount, not on the government fee. ' 
out=[f'''# P03 finance cases, explained

**Not signed. Every case below has the approval status PENDING.** Nobody from finance has checked them (ST-04, GAP-085). "Match" means only that the app gives the result that we expected from the rule. It does not mean that the rule is right.

This page can be read without the source code. All data is made up. The same cases with formulas and columns for Yes or No are in `evidence/P03_checks/finance_cases/P03_FINANCE_CASES.xlsx`.

- **Expected** was calculated by a separate script, not by the app. **Actual** is what the reports of the app show. The cases were run again on the source of the P04 follow-up (Git tree `{T}`).
- "Our bank" starts at 0.00. A minus means that money went out. Customer minus means that we hold an advance.
- Profit = service charge - discount + commission - agent fee. VAT is not profit.
''']
for c in d['cases']:
    ids=[s[1]['id'] for s in c['steps'] if s[0]=='sale']; i=c['id']; rule,owner,ref=OPEN.get(i,('Who pays the government fee decides who owes it: with our bank the customer owes us the fee, with the customer\'s own card not','Finance','PB-Q06'))
    vat=any(isinstance(s[1],dict) and s[1].get('vat') for s in c['steps']) and i!='F32'
    out.append(f"## {i}: {c['title']}\n\n**What happens**\n\n"+'\n'.join(f'{n}. {step(s,ids)}.' for n,s in enumerate(c['steps'],1)))
    out.append(f"\n**Rule used:** {VAT if vat else ''}{rule}.\n")
    out.append('| | '+' | '.join(b for a,b in N)+' |\n|'+' --- |'*7)
    e,a=c['expected'],c['app']
    out.append('| Expected | '+' | '.join(m(e[k]) for k,_ in N)+' |\n| Actual | '+' | '.join(m(a[k]) for k,_ in N)+' |\n| Difference | '+' | '.join(m(D(str(a[k]))-D(str(e[k]))) for k,_ in N)+' |\n')
    if c['said']: out.append(f'The app refuses it and says: "{c["said"]}"\n')
    out.append(f"**Who decides:** {owner} ({ref}). **Approval:** PENDING\n")
out.append('''## One invoice on different report days

One invoice with VAT 5% and four lines: line 1 fee 200.00 and charge 100.00, finished on day 2; line 2 fee 300.00 and charge 50.00, finished on day 30; line 3 charge 80.00, not finished; line 4 fee 400.00 and charge 70.00, finished on day 1 and rejected later. The customer pays 400.00 on day 10.

| Report day | | Customer owes us | Our bank | Profit of finished work | Profit of open work | Billed, not finished | Of it already paid |
| --- | --- | --- | --- | --- | --- | --- | --- |''')
Q=['customer','bank','income_finished','income_open','billed_not_finished','of_it_paid']
for c in d['cutoffs']:
    out.append(f"| {c['cutoff']} | Expected | "+' | '.join(m(c['expected'][k]) for k in Q)+' |\n| | Actual | '+' | '.join(m(c['app'][k]) for k in Q)+' |\n| | Difference | '+' | '.join(m(D(str(c['app'][k]))-D(str(c['expected'][k]))) for k in Q)+' |')
out.append('''
The rejected line counts on no day, also not on the days before it was rejected. **These are provisional analytical views**, worked out from the entries as they are today. They are not certified historical accounts.

**Who decides:** Customer owner and finance (PB-Q13, PB-Q20, GAP-082). **Approval:** PENDING
''')
s='\n'.join(out); open(sys.argv[3],'w').write(s); print(len(d['cases']),s.count('PENDING'),len(s))
