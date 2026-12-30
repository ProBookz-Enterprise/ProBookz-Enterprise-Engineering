"""P01 before-the-fix checks on the supplied source. Synthetic data only."""
import json,sys,urllib.request,urllib.error,uuid
BASE=sys.argv[1]+"/api/v1"; O=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def call(t,m,p,b=None):
    r=urllib.request.Request(BASE+p,method=m,headers={"Content-Type":"application/json"}|({"Authorization":"Bearer "+t} if t else {}),data=None if b is None else json.dumps(b).encode())
    try:
        with O.open(r,timeout=30) as x: s,d=x.status,x.read()
    except urllib.error.HTTPError as e: s,d=e.code,e.read()
    return s,(json.loads(d) if d else None)
def reg(n):
    e=uuid.uuid4().hex+"@example.test"; s,r=call(None,"POST","/auth/register",dict(businessName=n,name="Owner "+n,email=e,password="synthetic-pass-1")); return r["accessToken"],e
A,_=reg("Alpha"); B,_=reg("Beta")
def inv(o,role,**k):
    e=uuid.uuid4().hex+"@example.test"; s,r=call(o,"POST","/team/invitations",dict(email=e,role=role)|k); return call(None,"POST","/auth/accept-invite",dict(token=r["link"].rsplit("/",1)[1],name=role,password="synthetic-pass-1"))[1]["accessToken"],e
st,_=inv(A,"staff"); mem=[m for m in call(A,"GET","/team")[1]["members"] if m["role"]=="staff"][0]
call(A,"PUT",f"/team/members/{mem['id']}",dict(role="staff",staffId=None,active=False))
print("removed staff member still reads customers with old token:",call(st,"GET","/customers")[0], "writes:",call(st,"POST","/customers",dict(name="after removal"))[0])
sid=call(A,"POST","/staff",dict(name="Synthetic Staff",basic=4000,iban="SYNTHETIC"))[1]["id"]
st2,_=inv(A,"staff"); s,r=call(st2,"GET","/hr/staff-overview"); print("staff login sees gross pay:",s,r[0]["gross"] if r else "no pay data")
call(A,"POST","/reminders",dict(date="2026-12-29",title="owner private")); print("staff sees owner's 'My reminders':",[x["title"] for x in call(st2,"GET","/reminders")[1]])
n=len(call(A,"GET","/team/audit")[1]); print("audit rows for role/invite/reset actions:",sum(x["entityType"] in("Membership","Invitation","User") for x in call(A,"GET","/team/audit")[1]),"of",n)
for p,b in [("/payments",dict(fromType="customer",fromId=str(uuid.uuid4()),toType="cashBook",toId=str(uuid.uuid4()),amount=1,date="2026-12-29")),("/companies",dict(name="X",customerId=call(B,"POST","/customers",dict(name="B cust"))[1]["id"]))]:
    print("reference check",p,call(A,"POST",p,b)[0])
print("bad json:",call(A,"POST","/bulk-entry",{"x":1})[0])
