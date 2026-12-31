# Bulk entry with the service rules ON, answer time of the check and the save. Made-up data. Usage: speed_bulk_rules.py <api url> <database>
import json,sys,time,uuid,urllib.request,subprocess,statistics as st
B=sys.argv[1]+"/api/v1"; O=urllib.request.build_opener(urllib.request.ProxyHandler({})); tok=None
def call(m,p,b=None):
    r=urllib.request.Request(B+p,method=m,data=None if b is None else json.dumps(b).encode(),headers={"Content-Type":"application/json",**({"Authorization":"Bearer "+tok} if tok else {})})
    with O.open(r) as x: d=x.read(); return json.loads(d) if d[:1] in b'{[' else d
s=call("POST","/auth/register",{"businessName":"Bulk rules","name":"Owner","email":uuid.uuid4().hex+"@example.test","password":uuid.uuid4().hex}); tok=s["accessToken"]
subprocess.run(["psql","-U","pbadmin",sys.argv[2],"-qc",f"update tenants set plan='full' where id='{s['session']['current']['tenantId']}'"],check=True)
day=call("GET","/dashboard")["today"]; C=[call("POST","/customers",{"name":f"Customer {i}"})["id"] for i in range(20)]; S=[call("POST","/services",{"name":f"Service {i}"})["id"] for i in range(20)]
for c in C:
    for v in S[:5]: call("POST","/service-rules/"+call("POST","/service-rules",{"kind":"customer","serviceItemId":v,"customerId":c,"serviceCharge":50,"effectiveFrom":day})["id"]+"/approve")
call("POST","/service-rules/switch",{"on":True,"confirmedBy":"Synthetic manager","confirmedOn":day,"reference":"Made-up letter"})
print("rows,rules,check median ms,save ms")
for n in (200,1000):
    rows=[{"date":day,"customerId":C[i%20],"application":f"Service {i%5}","applicationNo":f"{n}-{i}","amount":10,"serviceCharge":50,"vat":False} for i in range(n)]; t=[]
    for _ in range(3): a=time.perf_counter(); p=call("POST","/bulk-entry/preview",{"rows":rows}); t.append((time.perf_counter()-a)*1000); assert p["totals"]["good"]==n,p["totals"]
    a=time.perf_counter(); r=call("POST","/bulk-entry/save",{"rows":rows}); print(f"{n},100,{st.median(t):.0f},{(time.perf_counter()-a)*1000:.0f}"); assert r["saved"]==n
