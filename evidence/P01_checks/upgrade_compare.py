"""Upgrade replay: the same businesses, before (baseline API on the old database) and after (P01 API on an upgraded copy). Synthetic data."""
import base64,hashlib,hmac,json,subprocess,sys,time,urllib.request,urllib.error
KEY=("synthetic-test-key-"*5).encode(); b=lambda x:base64.urlsafe_b64encode(x).rstrip(b"=").decode()
OLD,NEW,DB=sys.argv[1:4]
def tok(u,t,plan):
    h=b(b'{"alg":"HS256","typ":"JWT"}'); n=int(time.time())
    p=b(json.dumps(dict(sub=u,tid=t,sv="0",role="owner",plan=plan,sa="0",staff="",iss=ISS,aud=AUD,nbf=n-5,exp=n+800)).encode())
    return f"{h}.{p}."+b(hmac.new(KEY,f"{h}.{p}".encode(),hashlib.sha256).digest())
ISS=AUD=None
import re
s=open('appsettings.json').read(); ISS=re.search(r'"Issuer": "(.*?)"',s)[1]; AUD=re.search(r'"Audience": "(.*?)"',s)[1]
op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def get(base,path,t):
    try:
        with op.open(urllib.request.Request(base+"/api/v1"+path,headers={"Authorization":"Bearer "+t}),timeout=60) as r: return r.status,json.loads(r.read())
    except urllib.error.HTTPError as e: return e.code,None
P=["/reports/customers","/reports/agents","/reports/profit-loss","/reports/receivables","/cash-books/summary","/vat","/records","/invoices","/payments","/expenses","/customers","/work-items","/reports/staff","/reports/partners","/settings","/dashboard"]
rows=subprocess.check_output(["psql","-U","pbadmin",DB,"-Atc","select user_id,tenant_id,plan from memberships m join tenants t on t.id=m.tenant_id where role='owner' and m.active"],text=True).split()
same=diff=0; codes={}
for r in rows:
    u,t,pl=r.split("|"); k=tok(u,t,pl)
    for p in P:
        a,c=get(OLD,p,k),get(NEW,p,k); codes[a[0]]=codes.get(a[0],0)+1
        if a==c: same+=1
        else:
            diff+=1
            keys=[x for x in a[1] if a[1][x]!=c[1].get(x)] if isinstance(a[1],dict) else "rows"; print("DIFF",p,"differs only in",keys,[(m.get("link"),n.get("link")) for m,n in zip(a[1]["alerts"],c[1]["alerts"]) if m!=n] if "alerts" in keys else "")
print(f"{len(rows)} businesses x {len(P)} answers: {same} identical, {diff} different; old status codes {codes}")
