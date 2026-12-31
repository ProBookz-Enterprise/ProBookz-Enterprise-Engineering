// ST-03: the same jobs in the P03 app (before) and the P04 app (after), three trials each. Machine time with a scripted browser, one user, made-up data. It is NOT the time of a person and there is no approved target.
//   node timing_p04.cjs <web> <api> <out> <P03 web> <P03 api>     UI_DB, UI_DB_OLD
const { web, api, out, webOld, apiOld, business, open, go, toast, field, btn, answer, fs } = require("./lib.cjs"); const lib = require("./lib.cjs"); const { chromium } = require("playwright");
const N = ["Alpha Trading LLC", "Beta LLC", "Gamma LLC", "Delta LLC"]; const rows = []; const med = (x) => [...x].sort((a, b) => a - b)[1];
const count = async (b, status) => { const r = require("child_process").execFileSync("psql", ["-U", "pbadmin", b.db, "-Atc", `select count(*) from records where tenant_id='${b.id}'${status ? ` and status='${status}'` : ""}`], { encoding: "utf8" }); return Number(r); };
(async () => {
  let actions = 0; const did = (n = 1) => { actions += n; };
  const work = {
    "one job in Quick entry": { n: 1, f: async (p, b, k) => { await field(p, "Customer").selectOption({ label: N[0] }); await field(p, "Service").fill("Visa typing"); await field(p, "Application no").fill("Q" + k); await field(p, "Service charge").fill("100"); did(4); await p.locator("#main form button.btn").first().click(); did(); await toast(p); }, page: "/quick" },
    "20 jobs typed in Bulk entry": { n: 20, page: "/bulk", f: async (p, b, k, old) => type(p, b, k, 20, old) },
    "200 jobs in Bulk entry": { n: 200, page: "/bulk", f: async (p, b, k, old) => {
      if (old) return type(p, b, k, 200, old); // P03 has no import and no paste
      const text = ["date,customer,service,application_no,govt_fee,service_charge,vat", ...Array.from({ length: 200 }, (_, i) => `${b.today},${N[i % 4]},Visa typing,T${k}-${i},10,50,no`)].join("\n");
      await p.locator("#main input[type=file]").setInputFiles({ name: "jobs.csv", mimeType: "text/csv", buffer: Buffer.from(text) }); did(); await toast(p); await btn(p, "Save all").click(); did(); await toast(p); } },
    "first approval of 200 entries": { n: 200, page: "/data-pool?status=waiting", before: async (b, k) => { await b.post("/bulk-entry", Array.from({ length: 200 }, (_, i) => ({ date: b.today, customerId: b.c[i % 4], application: "Approve", applicationNo: `A${k}-${i}`, amount: 10, serviceCharge: 50, cusDiscount: 0, agentCommission: 0, agentFee: 0, vat: false }))); }, f: async (p, b, k, old) => {
      if (old) { p.once("dialog", () => {}); await p.locator("#main button", { hasText: /Approve all.*anager/i }).first().click(); did(2); await toast(p); } else { await btn(p, "Approve all found (manager)").click(); did(); await answer(p); did(); await toast(p); } } },
  };
  const type = async (p, b, k, n, old) => {
    while (await p.locator(old ? "table.lines tbody tr" : "tr[data-i]").count() < n) { await p.locator("#main button", { hasText: old ? /\+ 5 rows/ : n > 20 ? /\+ 50 rows/ : /\+ 5 rows/ }).first().click(); did(); }
    const trs = p.locator(old ? "table.lines tbody tr" : "tr[data-i]"); for (let i = 0; i < n; i++) { const r = trs.nth(i); await r.locator("select").nth(0).selectOption({ label: N[i % 4] }); const t = r.locator("input"); await t.nth(1).fill("Visa typing"); await t.nth(2).fill(`T${k}-${i}`); await t.nth(3).fill("10"); await t.nth(4).fill("50"); did(5); }
    await btn(p, "Save all").click(); did(); await toast(p);
  };
  const browser = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium", args: ["--no-proxy-server"] });
  for (const [which, w, a, db] of [["before (P03)", webOld, apiOld, process.env.UI_DB_OLD], ["after (P04)", web, api, process.env.UI_DB]]) {
    const old = which.startsWith("before"); const b = await business(a, "Timing Office", db); await b.set({ approvals: true }); b.c = []; b.db = db; for (const n of N) b.c.push((await b.post("/customers", { name: n, phone: "0500000001", vatApplicable: false })).id);
    for (const [name, x] of Object.entries(work)) { if (process.env.SKIP_OLD_200 && old && x.n === 200 && x.page === "/bulk") continue; if (process.env.ONLY_OLD_200 && !(old && x.n === 200 && x.page === "/bulk")) continue; const ms = []; let acts = 0;
      for (let k = 1; k <= 3; k++) { if (x.before) { await b.post("/records/approve-all", { step: "manager" }).catch(() => {}); await x.before(b, name.length + "" + k); } const p = await lib.openIn(browser, b.email, w); await go(p, x.page); const n0 = (await count(b, x.before ? "manager_approved" : "")); actions = 0; const t = performance.now(); await x.f(p, b, name.length + "" + k, old); ms.push(Math.round(performance.now() - t)); acts = actions; await p.waitForTimeout(200); const n1 = (await count(b, x.before ? "manager_approved" : "")); if (n1 - n0 < x.n) throw new Error(`${which} ${name}: ${n1 - n0} of ${x.n} ${lib.last} ${p.bad}`); await p.context().close(); }
      rows.push([name, which, ...ms, med(ms), acts]); console.log(rows.at(-1).join(",")); } }
  await browser.close(); fs.writeFileSync(`${out}/timing${process.env.ONLY_OLD_200 ? "_old_200" : ""}.csv`, ["workflow,version,trial 1 ms,trial 2 ms,trial 3 ms,median ms,actions per trial", ...rows.map((r) => r.join(","))].join("\n") + "\n");
})().catch((e) => { console.log(String(e.stack).slice(0, 900)); process.exit(1); });
