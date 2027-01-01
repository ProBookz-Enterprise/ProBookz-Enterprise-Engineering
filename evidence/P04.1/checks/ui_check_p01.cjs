// P01 browser checks against the running app. Synthetic data only.
//   node ui_check.cjs <web url> <api url> <output folder> [baseline web url] [baseline api url]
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

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium", args: ["--no-proxy-server"] }).catch(() => chromium.launch({ args: ["--no-proxy-server"] }));
  const a = await business(api, "Alpha Typing Centre"), b = await business(api, "Beta Services");
  const { c } = await seed(api, a, "Alpha", 111); await seed(api, b, "Beta", 777);
  await call(api, a.tok, "POST", "/companies", { name: "Alpha Client Company", customerId: c });
  const sid = (await call(api, a.tok, "POST", "/staff", { name: "Synthetic Staff", basic: 4000 })).id;
  await call(api, a.tok, "POST", "/enquiries", { name: "Walk-in enquiry", phone: "0500000002", service: "Visa", date: "2026-12-01", followUp: "2026-12-02", status: "new" });
  await call(api, a.tok, "POST", "/reminders", { title: "Call the bank", date: "2026-12-02", type: "Call" });

  const roleWalk = async (role) => {
    const who = role === "owner" ? a : await member(api, a, role, role === "staff" ? sid : null); const p = await open(browser, web, who.email);
    await shot(p, `role-${role}-dashboard`);
    const links = await p.$$eval(".side a", (xs) => xs.map((x) => x.getAttribute("href"))); const stuck = [];
    for (const l of links) { await p.evaluate((h) => { location.hash = h.slice(1); }, l); await p.waitForTimeout(80); await p.waitForFunction(() => !/Loading…/.test(document.querySelector("#main").textContent), null, { timeout: 8000 }).catch(() => {}); const t = await p.textContent("#main"); if (/Page not found|You can't open|Loading…/.test(t)) stuck.push(l); }
    check("roles", `${role}: every one of ${links.length} menu pages opens, no refused or failed request`, p.bad.length === 0 && !stuck.length, [...p.bad, ...stuck]);
    if (role !== "owner") {
      const deny = { manager: "/audit", cfo: "/lists/owners", accountant: "/team", staff: "/vat", pro: "/customers" }[role]; p.bad.length = 0;
      await p.evaluate((h) => { location.hash = h; }, deny); await p.waitForTimeout(300); check("roles", `${role}: typing ${deny} shows a clear message and asks the server nothing`, /You can't open this page/.test(await p.textContent("#main")) && !p.bad.length, p.bad);
      if (role === "staff") await shot(p, "no-access-staff-vat");
    }
    await p.evaluate(() => { location.hash = "/"; }); await p.waitForTimeout(200); const news = await p.$("header .btn"); if (news) { await news.click(); await p.waitForSelector("dialog.palette"); const items = await p.$$eval("dialog li b", (x) => x.map((y) => y.textContent)); log.push({ area: "new", check: `${role}: New list`, result: "INFO", observed: items }); if (role === "owner" || role === "pro") await shot(p, `new-${role}`); 
      const bad = []; for (let i = 0; i < items.length; i++) { if (!(await p.$("dialog.palette"))) await (await p.$("header .btn")).click(); await p.waitForSelector("dialog li"); await p.click(`#opt-${i}`); await p.waitForLoadState("networkidle"); if (/Page not found|You can't open/.test(await p.textContent("#main"))) bad.push(items[i]); } check("new", `${role}: every New item opens (${items.length})`, !bad.length && !p.bad.length, [...bad, ...p.bad]); }
    await p.context().close();
  };
  const switching = async (base, w, tag) => { // the same person in two businesses
    const x = await business(base, "First Business"), y = await business(base, "Second Business"); await seed(base, x, "First", 111); await seed(base, y, "Second", 777);
    const l = (await call(base, y.tok, "POST", "/team/invitations", { email: x.email, role: "manager" })).link; await call(base, null, "POST", "/auth/accept-invite", { token: l.split("/").pop(), name: "", password: PW });
    const p = await open(browser, w, x.email); const sel = p.locator(".top select"); await sel.selectOption({ label: "First Business" }); await p.waitForTimeout(900); const before = await p.textContent(".grid"); await sel.selectOption({ label: "Second Business" }); await p.waitForTimeout(1200); const after = await p.textContent(".grid"); await shot(p, `${tag}-after-switch`);
    return { p, x, y, before: /111\.00/.test(before), stale: /111\.00/.test(after), fresh: /777\.00/.test(after) };
  };
  const tabs = async () => {
    const r = await switching(api, web, "p01"); check("switch", "after switching business the dashboard shows the new business only", r.before && r.fresh && !r.stale, { oldFigureStillShown: r.stale, newFigureShown: r.fresh });
    const one = r.p, two = await one.context().newPage(); await two.goto(web); await two.waitForSelector(".side"); await two.waitForLoadState("networkidle"); await two.locator(".top select").selectOption({ label: "First Business" }); await two.waitForTimeout(900);
    // tab one still shows Second Business; end its access token and save something there
    await one.evaluate(() => { location.hash = "/lists/reminders?new=1"; }); await one.waitForSelector("form"); let first = true; await one.route("**/api/v1/reminders", (rt) => { if (rt.request().method() === "POST" && first) { first = false; return rt.fulfill({ status: 401, body: "" }); } return rt.continue(); });
    await one.locator("form input:not([type=date]):not([type=number]):not([type=checkbox])").first().fill("Saved from tab one"); await one.click("form .btn"); await one.waitForTimeout(900);
    const inFirst = sql(`select count(*) from reminders where title='Saved from tab one' and tenant_id='${r.x.id}'`).trim(), inSecond = sql(`select count(*) from reminders where title='Saved from tab one' and tenant_id='${r.y.id}'`).trim();
    check("switch", "two tabs in two businesses: a save after a token refresh goes to the business shown in that tab", inSecond === "1" && inFirst === "0", { shownBusiness: inSecond, otherBusiness: inFirst });
    // access removed while the page is open
    sql(`update memberships set active=false where tenant_id='${r.y.id}' and user_id=(select id from users where email='${r.x.email}')`); await one.evaluate(() => { location.hash = "/"; }); await one.waitForSelector("text=Choose a business"); await shot(one, "access-removed"); check("access", "removed while working: the app asks for another business", true); await one.context().close();
  };
  const search = async () => {
    const p = await open(browser, web, a.email); await p.keyboard.press("Control+k"); await p.waitForSelector("dialog.palette input"); await p.keyboard.type("alpha"); await p.waitForSelector("dialog li"); await p.waitForTimeout(500); await shot(p, "search-owner"); const hits = await p.$$eval("dialog li", (x) => x.map((y) => y.textContent));
    check("search", "finds customer, invoice, work item and company of this business only", hits.length >= 4 && !hits.some((h) => /Beta/.test(h)), hits); await p.keyboard.press("ArrowDown"); await p.keyboard.press("Enter"); await p.waitForTimeout(400); check("keyboard", "arrow keys and Enter open a result", (await p.evaluate(() => location.hash)) !== "#/", await p.evaluate(() => location.hash));
    await p.keyboard.press("Control+k"); await p.keyboard.type("beta"); await p.waitForTimeout(700); check("search", "text of another business gives a truthful empty answer", /Nothing found/.test(await p.textContent("dialog")), (await p.textContent("dialog")).slice(-40)); await p.keyboard.press("Escape"); check("keyboard", "Escape closes search", !(await p.$("dialog.palette")));
    await p.evaluate(() => { location.hash = "/"; }); await p.reload(); await p.waitForSelector(".stat"); await p.keyboard.press("Tab"); check("keyboard", "first Tab stop is the skip link", (await p.evaluate(() => document.activeElement.className)) === "skip"); await p.keyboard.press("Enter"); check("keyboard", "skip link moves to the content", (await p.evaluate(() => document.activeElement.id)) === "main");
    const names = await p.$$eval("button, a, select, input", (xs) => xs.filter((x) => x.offsetParent && !(x.textContent.trim() || x.getAttribute("aria-label") || x.closest("label") || x.title || x.placeholder)).map((x) => x.outerHTML.slice(0, 90))); check("keyboard", "every shell and dashboard control has a name", !names.length, names);
    // truthful error states
    await p.route("**/api/v1/dashboard", (r) => r.fulfill({ status: 500, contentType: "application/json", body: '{"error":"Something went wrong. Please try again."}' })); await p.reload(); await p.waitForSelector(".err-box"); await shot(p, "dashboard-error"); check("states", "dashboard failure shows an error and no figures", !(await p.$(".stat"))); await p.unroute("**/api/v1/dashboard");
    await p.route("**/api/v1/**", (r) => r.abort()); await p.reload(); await p.waitForSelector("text=Can't reach the ProBookz server"); await shot(p, "offline"); check("states", "server not reachable: says so instead of showing the sign-in page", true); await p.unroute("**/api/v1/**"); await p.click("text=Try again"); await p.waitForSelector(".side"); check("states", "Try again continues without a new sign-in", true); await p.context().close();
  };
  const layout = async () => {
    const wide = [], cut = [];
    for (const [q, name] of [["", "en"], ["?lang=x-long", "long"], ["?lang=x-rtl", "rtl"]]) for (const w of [390, 768, 1366]) {
      const p = await open(browser, web, a.email, { query: q, ctx: { viewport: { width: w, height: 820 } } }); const o = await overflow(p); if (o > 0) wide.push(`${name} ${w}px: ${o}px`);
      const c2 = await p.$$eval(".side a, .btn, .btn2, .stat-label, .grp, .badge", (xs) => xs.filter((x) => x.offsetParent && x.scrollWidth > x.clientWidth + 1 && getComputedStyle(x).display !== "inline").map((x) => x.textContent)); if (c2.length) cut.push(`${name} ${w}: ${c2.slice(0, 4)}`);
      if (w !== 768) await shot(p, `layout-${name}-${w}`); if (w === 390 && name !== "long") { await p.click(".menu-btn"); await p.waitForTimeout(300); await shot(p, `layout-${name}-390-menu`); await p.keyboard.press("Escape"); await p.waitForTimeout(300); check("layout", `${name}: phone menu opens and closes with Escape`, !(await p.isVisible(".side"))); }
      if (w === 1366) { const m = await p.$$eval(".stat-value", (x) => x.map((y) => y.textContent)); log.push({ area: "locale", check: `${name}: figures on screen`, result: "INFO", observed: m }); if (name === "en") layout.ref = m; else check("locale", `${name}: amounts are identical to English`, JSON.stringify(m) === JSON.stringify(layout.ref)); if (name === "rtl") check("locale", "rtl: menu is on the right", await p.evaluate(() => document.querySelector(".side").getBoundingClientRect().left > 600)); }
      await p.context().close();
    }
    check("layout", "shell and dashboard fit 390, 768 and 1366 px in all three test languages", !wide.length, wide); check("layout", "no cut-off menu, button or label text", !cut.length, cut);
  };
  const states = async () => {
    const t = await business(api, "Ended Trial"); sql(`update tenants set trial_ends_on='2026-01-01' where id='${t.id}'`); const p = await open(browser, web, t.email); await shot(p, "trial-ended"); check("states", "trial ended: banner shown, New is not offered", /trial has ended/.test(await p.textContent(".banner")) && !(await p.$("header .btn")));
    const s = await business(api, "Platform Office"); sql(`update users set is_super_admin=true where email='${s.email}'; delete from memberships where tenant_id='${s.id}'`); const q = await open(browser, web, s.email); await q.waitForSelector("table"); await shot(q, "platform-admin"); check("roles", "platform admin without a business sees only the platform page", (await q.$$(".side a")).length === 1 && !q.bad.length, q.bad); await p.context().close(); await q.context().close();
  };
  // GAP-012 and GAP-042: approved entries and profit in the data pool, per role
  const approved = async () => {
    const b = await business(api, "Approval Office"); const { c, today } = await seed(api, b, "Approved", 100); const m = await member(api, b, "manager"), s = await member(api, b, "staff");
    await call(api, b.tok, "PUT", "/settings", { ...(await call(api, b.tok, "GET", "/settings")), approvals: true });
    const row = (n) => ({ date: today, customerId: c, application: n, amount: 0, cusDiscount: 0, serviceCharge: 50, agentCommission: 0, agentFee: 0, vat: false });
    await call(api, b.tok, "POST", "/bulk-entry", [row("Final row")]); const id = (await call(api, b.tok, "GET", "/records?status=pending"))[0].id;
    const ok = async () => call(api, b.tok, "POST", `/records/${id}/approve`, { version: (await call(api, b.tok, "GET", "/records")).find((r) => r.id === id).rowVersion }); await ok(); await ok(); await call(api, b.tok, "POST", "/bulk-entry", [row("Waiting row")]);
    for (const [name, who, edits, profit] of [["owner", b, true, true], ["manager", m, false, true], ["staff", s, false, false]]) {
      const p = await open(browser, web, who.email); await p.goto(web + "/#/data-pool"); const fin = p.locator("tr", { hasText: "Final row" }), wait = p.locator("tr", { hasText: "Waiting row" }); await fin.waitFor();
      const seen = { finalEdit: await fin.getByText("Edit", { exact: true }).count(), waitingEdit: await wait.getByText("Edit", { exact: true }).count(), profit: await p.locator("th", { hasText: "Profit" }).count() };
      check("approved", `${name}: cannot edit an entry with final approval (P04: locked for everybody), ${profit ? "sees" : "does not see"} the profit`, !seen.finalEdit && !!seen.waitingEdit && !!seen.profit === profit && !p.bad.length, { ...seen, bad: p.bad });
      await shot(p, `approved-${name}`);
      if (name === "staff") { await p.goto(web + "/#/quick"); await p.waitForSelector("text=Customer total"); check("approved", "staff: Quick entry shows no profit", !(await p.locator("text=Our profit").count())); }
      await p.context().close();
    }
  };
  const run = (n, f) => f().catch((e) => check(n, "script finished", false, String(e).slice(0, 300)));
  await Promise.all([run("switch", tabs), run("search", search), run("approved", approved), run("layout", layout), run("states", states), run("roles", async () => { for (const r of ["owner", "manager", "cfo"]) await roleWalk(r); }), run("roles", async () => { for (const r of ["accountant", "staff", "pro"]) await roleWalk(r); }),
    webOld ? run("baseline", async () => { const r = await switching(apiOld, webOld, "baseline"); log.push({ area: "baseline", check: "BEFORE P01: after switching business the old business's figures stay on the dashboard", result: "INFO", observed: { oldFigureStillShown: r.stale, newFigureShown: r.fresh } }); console.log("BASELINE", r.stale, r.fresh); }) : null]);
  await browser.close(); fs.writeFileSync(`${out}/ui_results.json`, JSON.stringify(log, null, 1)); const f = log.filter((x) => x.result === "FAIL").length; console.log(`${log.filter((x) => x.result === "PASS").length} passed, ${f} failed`);
})();
