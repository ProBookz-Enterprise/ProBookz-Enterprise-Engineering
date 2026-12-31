// P03 browser checks against the running app. Synthetic data only.
//   node ui_check_p03.cjs <web url> <api url> <output folder> [baseline web url] [baseline api url]
const { chromium } = require("playwright"); const { execFileSync } = require("child_process"); const fs = require("fs");
const [web, api, out, webOld, apiOld] = process.argv.slice(2); const DB = process.env.UI_DB || "pb_new";
const log = []; const check = (area, what, pass, seen = "") => { log.push({ area, check: what, result: pass ? "PASS" : "FAIL", observed: seen }); console.log(pass ? "PASS" : "FAIL", `[${area}]`, what, seen === "" ? "" : "-> " + JSON.stringify(seen)); };
const uid = () => Math.random().toString(36).slice(2) + Date.now().toString(36); const PW = "synthetic-password";
const call = async (base, tok, m, p, b) => { const r = await fetch(base + "/api/v1" + p, { method: m, headers: { "Content-Type": "application/json", ...(tok ? { Authorization: "Bearer " + tok } : {}) }, body: b ? JSON.stringify(b) : undefined }); const x = await r.text(); if (!r.ok) throw new Error(`${m} ${p} ${r.status} ${x}`); return x ? JSON.parse(x) : null; };
const sql = (q) => execFileSync("psql", ["-U", "pbadmin", DB, "-Atc", q], { encoding: "utf8" });
async function business(base, name, full = true) {
  const email = uid() + "@example.test"; const r = await call(base, null, "POST", "/auth/register", { businessName: name, name: name.split(" ")[0] + " Owner", email, password: PW });
  const id = r.session.current.tenantId; if (full && base === api) sql(`update tenants set plan='full' where id='${id}'`);
  return { email, id, tok: r.accessToken };
}
async function member(base, b, role, staffId) {
  const email = uid() + "@example.test"; const l = (await call(base, b.tok, "POST", "/team/invitations", { email, role, staffId: staffId ?? null })).link;
  await call(base, null, "POST", "/auth/accept-invite", { token: l.split("/").pop(), name: role[0].toUpperCase() + role.slice(1) + " Person", password: PW }); return { email };
}
async function seed(base, b, tag, fee) {
  const today = (await call(base, b.tok, "GET", "/dashboard")).today; const c = (await call(base, b.tok, "POST", "/customers", { name: `${tag} Trading LLC`, phone: "0500000001" })).id;
  await call(base, b.tok, "POST", "/invoices", { kind: "invoice", date: today, customerId: c, vatApplicable: false, lines: [{ description: "Visa typing", applicationNo: tag + "-APP-1", qty: 1, govFee: 0, serviceFee: fee, discount: 0, dueDate: "2026-12-01" }] });
  return { c, today };
}
async function open(browser, base, email, opt = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1366, height: 860 }, ...opt.ctx }); const p = await ctx.newPage(); p.bad = [];
  p.on("response", (r) => { if (r.url().includes("/api/") && r.status() >= 400 && !r.url().includes("/auth/refresh")) p.bad.push(`${r.status()} ${r.request().method()} ${r.url().split("/api/v1")[1]}`); });
  p.on("pageerror", (e) => p.bad.push("page error: " + e.message)); p.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource/.test(m.text())) p.bad.push("console: " + m.text().slice(0, 200)); });
  await p.goto(base + "/" + (opt.query ?? "")); await p.fill("input[type=email]", email); await p.fill("input[type=password]", PW); await p.click("button.btn"); await p.waitForSelector(".top"); await p.waitForLoadState("networkidle"); await p.waitForSelector(".stat, table"); return p;
}
const shot = (p, n, full = false) => p.screenshot({ path: `${out}/${n}.png`, fullPage: full });
const overflow = (p) => p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);


const go = async (p, h) => { await p.evaluate((x) => { location.hash = x; }, h); await p.waitForTimeout(150); await p.waitForLoadState("networkidle"); await p.waitForFunction(() => !/Loading…/.test(document.querySelector("#main").textContent), null, { timeout: 8000 }); };
const txt = (p) => p.textContent("#main");
const toast = async (p) => { await p.waitForSelector(".toast"); const s = (await p.textContent(".toasts")).replace(/✕/g, ""); await p.evaluate(() => document.querySelectorAll(".toast button").forEach((b) => b.click())); await p.waitForTimeout(80); return s; };
const field = (p, label) => p.locator("#main label", { hasText: label }).locator("input, select, textarea").first();
const pick = (p, label) => p.locator("#main label", { hasText: new RegExp("^" + label) }).locator("select").first();
const btn = (p, name) => p.locator("#main").getByRole("button", { name, exact: true });

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium", args: ["--no-proxy-server"] }).catch(() => chromium.launch({ args: ["--no-proxy-server"] }));
  const get = (b, p) => call(api, b.tok, "GET", p), post = (b, p, x) => call(api, b.tok, "POST", p, x);

  const put = (b, p, x) => call(api, b.tok, "PUT", p, x);
  const count = async (b, p) => (await get(b, p)).length;

  const saveOnce = async () => {
    const b = await business(api, "Save Office"); const { c, today } = await seed(api, b, "Saver", 100); const cash = (await get(b, "/cash-books"))[0].id; const p = await open(browser, web, b.email);
    const quote = (await post(b, "/invoices", { kind: "quotation", date: today, customerId: c, vatApplicable: false, lines: [{ description: "Quoted work", qty: 1, govFee: 0, serviceFee: 80, discount: 0 }] })).id;
    await go(p, "/invoices/" + quote); const n = await count(b, "/invoices");
    await btn(p, "Convert to invoice").evaluate((x) => { x.click(); x.click(); x.click(); }); await p.waitForFunction((q) => !location.hash.includes(q), quote); await p.waitForTimeout(300);
    check("save once", "three fast clicks on Convert make one invoice and show no error", (await count(b, "/invoices")) === n + 1 && !(await p.locator(".toast").count()), (await count(b, "/invoices")) - n);
    // the server saves, but the answer is lost
    await go(p, "/payments"); await p.getByRole("button", { name: /payment/i }).first().click().catch(() => {}); const f = p.locator("#main form").first(); const paid = await count(b, "/payments"); const form = await f.innerText();
    let keys = []; let lose = true;
    await p.route("**/api/v1/payments", async (r) => { if (r.request().method() !== "POST") return r.continue(); keys.push(r.request().headers()["idempotency-key"]); const res = await r.fetch(); if (lose) { lose = false; return r.abort(); } return r.fulfill({ response: res }); });
    const fill = async () => { const s = f.locator("select"); for (let i = 0; i < await s.count(); i++) { const o = await s.nth(i).locator("option").allTextContents(); const k = o.findIndex((x) => /Saver Trading|^Cash$/.test(x)); if (k > 0 || (k === 0 && o.length === 1)) await s.nth(i).selectOption({ index: k }); } await f.locator("input[type=number]").first().fill("25"); };
    await fill(); await f.locator("button.btn").first().click(); const first = await toast(p); const afterLost = await count(b, "/payments");
    await f.locator("button.btn").first().click(); const second = await toast(p); const afterRetry = await count(b, "/payments");
    check("save once", "answer lost, person presses Save again: one payment", afterLost === paid + 1 && afterRetry === paid + 1 && /saved/i.test(second) && keys[0] === keys[1], { first, second, payments: afterRetry - paid }); await shot(p, "payment-after-lost-answer");
    await fill(); await f.locator("button.btn").first().click(); await toast(p); check("save once", "the same payment again on purpose is a new one", (await count(b, "/payments")) === paid + 2 && keys[2] !== keys[1]);
    p.bad = p.bad.filter((x) => !/ERR_FAILED|convert/.test(x)); check("save once", "no other errors", !p.bad.length, p.bad); await p.context().close();
  };

  const twoPeople = async () => {
    const b = await business(api, "Two Office"); const { c, today } = await seed(api, b, "Shared", 100); await put(b, "/settings", { ...(await get(b, "/settings")), approvals: true });
    await post(b, "/bulk-entry", [{ date: today, customerId: c, application: "Shared work", amount: 0, serviceCharge: 100, cusDiscount: 0, agentCommission: 0, agentFee: 0, vat: false }]);
    const p = await open(browser, web, b.email); await go(p, "/data-pool"); const row = p.locator("tr", { hasText: "Shared work" });
    const rec = async () => (await get(b, "/records")).find((r) => r.application === "Shared work"); const change = async (serviceCharge) => { const r = await rec(); await put(b, "/records/" + r.id, { ...r, serviceCharge }); };
    await row.getByText("Edit", { exact: true }).click(); await change(130); await field(p, "Service charge").fill("90"); await btn(p, "Save").click(); const said = await toast(p);
    check("two people", "saving an old page is refused with a clear message", /Someone else changed this record/.test(said) && (await rec()).serviceCharge === 130, said); await shot(p, "someone-else-changed");
    await btn(p, "Cancel").click(); await go(p, "/"); await go(p, "/data-pool"); await change(140); await row.getByText("Approve", { exact: true }).click(); const s2 = await toast(p); await p.waitForTimeout(400);
    check("two people", "approving figures that changed is refused, then the page shows the new ones", /Someone else/.test(s2) && (await rec()).status === "pending" && /140\.00/.test(await row.textContent()), s2);
    await row.getByText("Approve", { exact: true }).click(); await toast(p); check("two people", "after that the approval works", (await rec()).status === "manager_approved" && !!(await rec()).managerApprovedAt);
    p.bad = p.bad.filter((x) => !x.startsWith("409")); check("two people", "no other errors", !p.bad.length, p.bad); await p.context().close();
  };

  const documents = async () => {
    const b = await business(api, "Paper Office"); const { c, today } = await seed(api, b, "Before", 1); const p = await open(browser, web, b.email);
    const inv = (await post(b, "/invoices", { kind: "invoice", date: today, customerId: c, vatApplicable: true, lines: [{ description: "Taxed work", qty: 1, govFee: 10, serviceFee: 100, discount: 0 }] })).id;
    sql(`update settings set vat_rate = 10 where tenant_id = '${b.id}'`); await put(b, "/customers/" + c, { ...(await get(b, "/customers"))[0], name: "Renamed LLC", vatTrn: "100200300" });
    await go(p, "/invoices/" + inv); check("documents", "the issued invoice keeps the customer's name", /Before Trading LLC/.test(await p.textContent(".doc")) && !/Renamed/.test(await p.textContent(".doc"))); await shot(p, "invoice-keeps-name");
    await go(p, `/invoices/${inv}/edit`); check("documents", "the edit form shows the invoice's own VAT rate", /VAT 5%/.test(await txt(p)) && !/VAT 10%|\(10%\)/.test(await txt(p)));
    await btn(p, "+ Add line").click(); const l = p.locator("table.lines tbody tr").nth(1); await l.locator("input").first().fill("Added line"); await l.locator("input[type=number]").nth(2).fill("50"); await btn(p, "Save changes").click(); await p.waitForFunction(() => !location.hash.endsWith("/edit")); await p.waitForLoadState("networkidle"); await p.waitForSelector(".doc");
    const x = (await get(b, "/invoices/" + inv)).invoice; check("documents", "a line can be added to a saved invoice (GAP-011), 5% stays", x.lines.length === 2 && x.total === 167.5 && x.vatRate === 5, [x.total, x.vatRate]);
    await go(p, "/invoices/new?kind=invoice"); check("documents", "a new invoice uses today's rate", /\(10%\)/.test(await txt(p))); check("documents", "no errors", !p.bad.length, p.bad); await p.context().close();
  };

  const money = async () => {
    const b = await business(api, "Money Office"); const { c, today } = await seed(api, b, "Payer", 100); await post(b, "/referral-groups", { name: "Fixed", to: "Referrer", type: "fixed", perEntry: 20, customerIds: [c] });
    const p = await open(browser, web, b.email); await go(p, "/reports/pl"); check("money", "P&L says how much commission is on unfinished work", /20\.00 of it on work not yet done/.test(await txt(p)), (await txt(p)).match(/Staff \/ PRO commission.{0,60}/)?.[0]); await shot(p, "profit-loss");
    await go(p, "/bulk"); p.on("dialog", (x) => x.accept()); /* "job loses money, save anyway?" */ const n = await count(b, "/records"); const r = p.locator("#main tbody tr").first(); const sel = r.locator("select"); for (let i = 0; i < await sel.count(); i++) { const o = await sel.nth(i).locator("option").allTextContents(); const k = o.findIndex((x) => /Payer Trading/.test(x)); if (k >= 0) await sel.nth(i).selectOption({ index: k }); }
    const heads = await p.locator("#main thead th").allTextContents(); const cell = (h) => r.locator("td").nth(heads.findIndex((x) => x.startsWith(h))); await cell("Service ch").locator("input").fill("50"); await cell("Discount").locator("input").fill("80"); const box = cell("VAT").locator("input[type=checkbox]"); if (await box.count()) await box.check();
    await p.getByRole("button", { name: "Save all", exact: true }).click(); const said = await toast(p); check("money", "a discount above the charge with VAT is refused and says why", /1 row needs a look. Nothing was saved/.test(said) && /VAT would be negative/.test(await p.locator("[data-why=\"0\"]").innerText()) && (await count(b, "/records")) === n, said); await shot(p, "negative-vat-refused");
    check("money", "the typed row is still there", (await cell("Discount").locator("input").inputValue()) === "80"); p.bad = p.bad.filter((x) => !/^400 POST \/bulk-entry/.test(x)); check("money", "no other errors", !p.bad.length, p.bad); await p.context().close();
  };

  // findings of the P02 review
  const review = async () => {
    const b = await business(api, "Review Office"); const { c } = await seed(api, b, "Rule", 100); const st = await member(api, b, "staff"), mg = await member(api, b, "manager");
    const svc = (await post(b, "/services", { name: "Typing" })).id; const rule = (await post(b, "/service-rules", { kind: "customer", serviceItemId: svc, customerId: c, serviceCharge: 100, discount: 10, effectiveFrom: "2026-01-01" })).id; await post(b, `/service-rules/${rule}/approve`);
    const o = await open(browser, web, b.email); await go(o, "/settings"); await btn(o, "Defaults & approvals").click(); check("review", "the settings page has no switch for the rules any more", !/approved service rules/.test(await txt(o)));
    await go(o, "/rules"); await btn(o, "Switch on").click(); check("review", "switching on asks who confirmed the rules", /Confirmed by/.test(await txt(o)) && /Where is it written/.test(await txt(o))); await shot(o, "rules-switch-on");
    await field(o, "Confirmed by").fill("Synthetic finance manager"); await field(o, "Where is it written").fill("Made-up letter 1"); await btn(o, "Switch on").last().click(); const on = await toast(o); await o.waitForTimeout(400); check("review", "the rules are on and the page says so", /are on/.test(on) && /rules are ON/.test(await txt(o)) && (await get(b, "/settings")).autoRules, on);
    const s = await open(browser, web, st.email); await go(s, "/invoices/new?kind=invoice"); await field(s, "Customer").selectOption({ label: "Rule Trading LLC" }); const l = s.locator("table.lines tbody tr").first(); await l.locator("input").first().fill("Typing"); await l.locator("input").nth(1).click(); await s.waitForTimeout(500);
    const num = (i) => l.locator("input[type=number]").nth(i); check("review", "invoice form: price 100 and discount 10 come from the rule", (await num(2).inputValue()) === "100" && (await num(3).inputValue()) === "10", [await num(2).inputValue(), await num(3).inputValue()]);
    await num(2).fill("130"); await btn(s, "Save invoice").click(); const no = await toast(s); check("review", "staff can't save another price, and the message says why", /service charge 100\.00, not 130\.00/.test(no) && /Ask the owner/.test(no), no); await shot(s, "price-differs-from-rule");
    await num(2).fill("100"); await btn(s, "Save invoice").click(); await s.waitForSelector(".doc"); await s.waitForFunction(() => /Total/.test(document.querySelector(".doc")?.textContent ?? "")); { const d = await s.textContent(".doc"); check("review", "with the price of the rule it is saved", /90\.00/.test(d) || /94\.50/.test(d), d.match(/Total.*/)?.[0].slice(0, 90)); };
    await go(s, "/quick"); await field(s, "Customer").selectOption({ label: "Rule Trading LLC" }); await field(s, "Service").fill("Typing"); await s.waitForTimeout(700); check("review", "quick entry: staff can't type over the price of the rule", (await field(s, "Service charge").inputValue()) === "100" && await field(s, "Service charge").isDisabled()); await s.context().close();
    const m = await open(browser, web, mg.email); await go(m, "/invoices/new?kind=invoice"); await field(m, "Customer").selectOption({ label: "Rule Trading LLC" }); const k = m.locator("table.lines tbody tr").first(); await k.locator("input").first().fill("Typing"); await k.locator("input").nth(1).click(); await m.waitForTimeout(500); await k.locator("input[type=number]").nth(2).fill("130"); await field(m, "Reason for other prices").fill("Urgent job, agreed today"); await btn(m, "Save invoice").click(); await m.waitForSelector(".doc"); await m.waitForFunction(() => /Total/.test(document.querySelector(".doc")?.textContent ?? "")); { const d = await m.textContent(".doc"); check("review", "a manager saves another price with a reason", /120\.00/.test(d) || /126\.00/.test(d), d.match(/Total.*/)?.[0].slice(0, 90)); }; check("review", "manager: no failed request", !m.bad.length, m.bad); await m.context().close();
    // a planned change that meets another value
    const v = (await get(b, "/settings")).version; const plan = await post(b, "/settings/revisions", { changes: { vatRate: 6 }, effectiveFrom: new Date(Date.now() + 5 * 864e5).toISOString().slice(0, 10), reason: "Announced", version: v }); await put(b, "/settings", { ...(await get(b, "/settings")), vatRate: 8 });
    await go(o, "/"); await go(o, "/settings"); await btn(o, "History").click(); check("review", "the history warns before the day comes", /The value now is 8/.test(await txt(o))); sql(`update settings_revisions set effective_from = current_date - 1 where id = '${plan.id}'; update tenants set next_settings_on = current_date - 1 where id = '${b.id}'`);
    await go(o, "/"); await go(o, "/settings"); await btn(o, "History").click(); check("review", "the change did not start, and the page says why", /Not started/.test(await txt(o)) && /did not start/.test(await txt(o)) && (await get(b, "/settings")).vatRate === 8); await shot(o, "planned-change-conflict", true);
    o.on("dialog", (d) => d.accept()); await btn(o, "Approve anyway").click(); await toast(o); await o.waitForTimeout(500); check("review", "the owner approves it over the present value", (await get(b, "/settings")).vatRate === 6 && /asked when it was 5/.test(await txt(o)), (await get(b, "/settings")).vatRate);
    check("review", "owner: no failed request", !o.bad.length, o.bad); await o.context().close();
  };

  for (const [n, f] of Object.entries({ saveOnce, twoPeople, documents, money, review })) await f().catch((e) => check(n, "ran to the end", false, String(e).slice(0, 300)));
  await browser.close(); fs.writeFileSync(`${out}/ui_results.json`, JSON.stringify(log, null, 1)); const bad = log.filter((x) => x.result !== "PASS").length; console.log(`${log.length - bad} of ${log.length} passed`); process.exit(bad ? 1 : 0);
})();
