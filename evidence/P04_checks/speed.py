# Loads made-up entries for one business and measures the slowest answers. Usage: perf.py <api url> <database>
import json,sys,time,uuid,urllib.request,subprocess,statistics as st
B=sys.argv[1]+"/api/v1"; O=urllib.request.build_opener(urllib.request.ProxyHandler({})); tok=None
def call(m,p,b=None):
    r=urllib.request.Request(B+p,method=m,data=None if b is None else json.dumps(b).encode(),headers={"Content-Type":"application/json",**({"Authorization":"Bearer "+tok} if tok else {})})
    with O.open(r) as x: d=x.read(); return json.loads(d) if d[:1] in b'{[' else d
sql=lambda q:subprocess.run(["psql","-U","pbadmin",sys.argv[2],"-Atq","-v","ON_ERROR_STOP=1","-c",q],check=True,capture_output=True,text=True).stdout.strip()
s=call("POST","/auth/register",{"businessName":"Speed","name":"Owner","email":uuid.uuid4().hex+"@example.test","password":uuid.uuid4().hex}); tok=s["accessToken"]; T=s["session"]["current"]["tenantId"]
sql(f"update tenants set plan='full' where id='{T}'"); day=call("GET","/dashboard")["today"]
C=[call("POST","/customers",{"name":f"Customer {i}"})["id"] for i in range(200)]
call("POST","/bulk-entry",[{"date":day,"customerId":c,"application":"Visa typing","amount":100,"serviceCharge":50,"cusDiscount":0,"agentCommission":0,"agentFee":0,"vat":True} for c in C])
cols=sql("select string_agg(quote_ident(column_name),',' order by ordinal_position) from information_schema.columns where table_name='records' and column_name not in ('id','date','txn_no')")
print("entries,page,median ms,slowest ms"); total=200
for want in (5000,60000):
    k=want//total+1
    sql(f"insert into records(id,date,txn_no,{cols}) select gen_random_uuid(), date - (g%365)::int, txn_no||'-'||g, {cols} from (select * from records where tenant_id='{T}' and txn_no !~ '-.*-' order by id limit 200) r, generate_series(1,{(want-total)//200}) g; analyze records"); total=int(sql(f"select count(*) from records where tenant_id='{T}'"))
    for p in ("/dashboard","/records","/reports/receivables","/reports/profit-loss","/reports/finance-check","/records/page","/records/page?page=100","/search?q=Customer%201"):
        t=[]
        for _ in range(7): a=time.time(); call("GET",p); t.append((time.time()-a)*1000)
        print(f"{total},{p},{st.median(t[1:]):.0f},{max(t[1:]):.0f}",flush=True)
