# Preview, save and read the largest opening list (2,000 made-up customers), and what another person waits meanwhile.
# Usage: speed_openings.py <api url> <database>
import json,sys,threading,time,uuid,urllib.request,subprocess
B=sys.argv[1]+"/api/v1"; O=urllib.request.build_opener(urllib.request.ProxyHandler({})); tok=None
def call(m,p,b=None):
    r=urllib.request.Request(B+p,method=m,data=None if b is None else json.dumps(b).encode(),headers={"Content-Type":"application/json","Idempotency-Key":str(uuid.uuid4()),**({"Authorization":"Bearer "+tok} if tok else {})})
    with O.open(r) as x: return json.loads(x.read() or b"null")
def timed(name,f): a=time.time(); r=f(); print(f"{name},{(time.time()-a)*1000:.0f}",flush=True); return r
s=call("POST","/auth/register",{"businessName":"Openings","name":"Owner","email":uuid.uuid4().hex+"@example.test","password":uuid.uuid4().hex}); tok=s["accessToken"]; T=s["session"]["current"]["tenantId"]
subprocess.run(["psql","-U","pbadmin",sys.argv[2],"-qc",f"update tenants set plan='full' where id='{T}'"],check=True)
day=call("GET","/dashboard")["today"]; print("step,ms")
for part in (1,2,3):
    rows=[{"type":"customer","name":f"Customer {part}-{i}","owesUs":10+i%7} for i in range(2000)]
    v=timed(f"list {part}: preview of 2000 rows",lambda:call("POST","/opening/preview",{"date":day,"rows":rows}))
    w=threading.Thread(target=lambda:(time.sleep(.05),timed(f"list {part}: another person adds a customer while it is saved",lambda:call("POST","/customers",{"name":f"Someone {part}"})))); w.start()
    timed(f"list {part}: save of 2000 rows",lambda:call("POST","/opening/save",{"date":day,"rows":rows,"hash":v["hash"]})); w.join()
    timed(f"opening page with {part*2000} customers",lambda:call("GET","/opening"))
