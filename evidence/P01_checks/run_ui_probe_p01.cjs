// Needs the API on http://127.0.0.1:5080 and the web app on http://localhost:5173 (PROBOOKZ_API=http://127.0.0.1:5080 npm run dev).
// Creates one throwaway business with synthetic data only.
const { chromium } = require(process.env.PLAYWRIGHT_PATH||'playwright');
(async()=>{
 const b=await chromium.launch({args:["--no-proxy-server"]}); const p=await b.newPage({viewport:{width:1280,height:900}});
 await p.goto('http://localhost:5173/#/register').catch(()=>{});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));
 const r=await p.evaluate(async()=>{const f=async(m,u,b,t)=>{const x=await fetch('/api/v1'+u,{method:m,headers:{'Content-Type':'application/json',...(t?{Authorization:'Bearer '+t}:{})},body:b&&JSON.stringify(b)});return x.json().catch(()=>null)};
  const email=crypto.randomUUID()+'@example.test',pw=crypto.randomUUID();
  const s=await f('POST','/auth/register',{businessName:'UI probe',name:'Owner',email,password:pw});const t=s.accessToken;
  const d=(await f('GET','/dashboard',null,t)).today;
  const c=await f('POST','/customers',{name:'Synthetic',openingBalance:123456789.12},t);
  const card=await f('POST','/cash-books',{name:'Card',type:'credit',creditLimit:100,openingBalance:100},t);
  const co=await f('POST','/companies',{name:'Synthetic Co',customerId:c.id},t);
  await f('POST','/entity-documents',{ownerType:'company',ownerId:co.id,type:'Trade License',expiryDate:d},t);
  await f('POST','/reminders',{date:d,title:'x',type:'Call'},t);await f('POST','/enquiries',{date:d,name:'Lead',status:'new',followUp:d},t);
  await f('POST','/bulk-entry',[{date:d,customerId:c.id,application:'S',amount:500,cashBookId:card.id,cusDiscount:0,serviceCharge:0,agentCommission:0,agentFee:0,vat:false}],t);
  await f('POST','/cheques-in',{customerId:c.id,chequeNo:'1',amount:5,chequeDate:d,receivedOn:d,status:'in_hand'},t);
  return {email,pw}});
 await p.goto('http://localhost:5173/#/');await p.reload();
 if(await p.locator('input[type=password]').count()){await p.fill('input[type=email]',r.email);await p.fill('input[type=password]',r.pw);await p.click('button.btn');}
 await p.waitForSelector('.stat-value',{timeout:15000});
 const links=await p.$$eval('ul.alerts a',a=>a.map(x=>[x.textContent.slice(0,60),x.getAttribute('href')]));
 for(const [t,h] of links){await p.goto('http://localhost:5173/'+h);await p.waitForTimeout(500);console.log(h,'|',t,'|',await p.locator('h1').first().textContent());}
 await p.goto('http://localhost:5173/#/expiry');await p.waitForSelector('td a');const h=await p.locator('td a').first().getAttribute('href');await p.goto('http://localhost:5173/'+h);await p.waitForTimeout(700);console.log('expiry owner link',h.replace(/[0-9a-f-]{36}/,'{id}'),'|',await p.locator('h1').first().textContent());
 for(const w of [1280,768,360]){await p.setViewportSize({width:w,height:800});await p.goto('http://localhost:5173/#/');await p.waitForSelector('.stat-value');await p.waitForTimeout(400);
  console.log(w,await p.$$eval('.stat-value',e=>e.map(x=>{const g=document.createRange();g.selectNodeContents(x);return x.textContent+' lines='+new Set([...g.getClientRects()].map(q=>Math.round(q.top))).size})));}
 console.log('errors',errs);await b.close();
})().catch(e=>{console.error(e);process.exit(1)});
