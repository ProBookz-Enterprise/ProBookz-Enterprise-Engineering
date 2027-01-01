// Shared by the P04 browser checks. Synthetic data only.
const { chromium } = require("playwright"); const { execFileSync } = require("child_process"); const fs = require("fs");
const [web, api, out, webOld, apiOld] = process.argv.slice(2); const DB = process.env.UI_DB || "pb_new"; fs.mkdirSync(out, { recursive: true });
const log = []; const check = (area, what, pass, seen = "") => { log.push({ area, check: what, result: pass ? "PASS" : "FAIL", observed: seen }); console.log(pass ? "PASS" : "FAIL", `[${area}]`, what, seen === "" ? "" : "-> " + JSON.stringify(seen)); };
const uid = () => Math.random().toString(36).slice(2) + Date.now().toString(36); const PW = "synthetic-password";
const call = async (base, tok, m, p, b) => { const r = await fetch(base + "/api/v1" + p, { method: m, headers: { "Content-Type": "application/json", ...(tok ? { Authorization: "Bearer " + tok } : {}) }, body: b ? JSON.stringify(b) : undefined }); const x = await r.text(); if (!r.ok) throw new Error(`${m} ${p} ${r.status} ${x}`); return x ? JSON.parse(x) : null; };
const sql = (q, db = DB) => execFileSync("psql", ["-U", "pbadmin", db, "-Atc", q], { encoding: "utf8" }).trim();
async function business(base, name, db = DB) {
  const email = uid() + "@example.test"; const r = await call(base, null, "POST", "/auth/register", { businessName: name, name: name.split(" ")[0] + " Owner", email, password: PW });
  const id = r.session.current.tenantId; sql(`update tenants set plan='full' where id='${id}'`, db); const b = { email, id, tok: r.accessToken };
  b.get = (p) => call(base, b.tok, "GET", p); b.post = (p, x) => call(base, b.tok, "POST", p, x); b.put = (p, x) => call(base, b.tok, "PUT", p, x);
  b.set = async (x) => b.put("/settings", { ...(await b.get("/settings")), ...x }); b.member = async (role) => { const email = uid() + "@example.test"; const l = (await b.post("/team/invitations", { email, role, staffId: null })).link; const a = await call(base, null, "POST", "/auth/accept-invite", { token: l.split("/").pop(), name: role[0].toUpperCase() + role.slice(1) + " Person", password: PW }); return { email, tok: a.accessToken }; };
  b.today = (await b.get("/dashboard")).today; return b;
}
let browser; const launch = async () => (browser = await chromium.launch({ executablePath: "/opt/pw-browsers/chromium", args: ["--no-proxy-server"] }));
async function open(email, opt = {}) {
  const ctx = await (opt.browser ?? browser).newContext({ viewport: { width: 1366, height: 860 }, ...opt.ctx }); const p = await ctx.newPage(); p.setDefaultTimeout(9000); p.bad = [];
  p.on("response", (r) => { if (r.url().includes("/api/") && r.status() >= 400 && !r.url().includes("/auth/refresh")) p.bad.push(`${r.status()} ${r.request().method()} ${r.url().split("/api/v1")[1]}`); });
  p.on("pageerror", (e) => p.bad.push("page error: " + e.message)); p.on("console", (m) => { if (m.type() === "error" && !/Failed to load resource/.test(m.text())) p.bad.push("console: " + m.text().slice(0, 200)); });
  p.on("dialog", (d) => { p.bad.push("browser prompt: " + d.message()); d.accept(); });
  await p.goto((opt.web ?? web) + "/"); await p.fill("input[type=email]", email); await p.fill("input[type=password]", PW); await p.click("button.btn"); await p.waitForSelector(".top"); await p.waitForLoadState("networkidle"); await p.waitForSelector(".stat, table"); return p;
}
const openIn = (browser, email, web) => open(email, { browser, web });
const shot = (p, n, full = false) => p.screenshot({ path: `${out}/${n}.png`, fullPage: full });
const overflow = (p) => p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
const go = async (p, h) => { await p.evaluate((x) => { location.hash = x; }, h); await p.waitForTimeout(150); await p.waitForLoadState("networkidle"); await p.waitForFunction(() => !/Loading…/.test(document.querySelector("#main").textContent), null, { timeout: 8000 }); };
const txt = (p) => p.textContent("#main");
const toast = async (p) => { await p.waitForSelector(".toast"); const s = (await p.textContent(".toasts")).replace(/✕/g, ""); module.exports.last = s; await p.evaluate(() => document.querySelectorAll(".toast button").forEach((b) => b.click())); await p.waitForTimeout(80); return s; };
const field = (p, label) => p.locator("#main label", { hasText: label }).locator("input, select, textarea").first();
const btn = (p, name) => p.locator("#main").getByRole("button", { name, exact: true });
/** Answers the reason dialog and returns its text. */
const answer = async (p, reason, ok = true) => { const d = p.locator("dialog[open]"); await d.waitFor(); const s = await d.innerText(); if (reason) await d.locator("input").fill(reason); if (ok) await d.locator("button.btn").click(); else await d.locator("button.btn2").click(); return s; };
const quiet = (p, area, allow = /$^/) => { const x = p.bad.filter((y) => !allow.test(y)); check(area, "no unexpected errors in the browser", !x.length, x.length ? x : ""); };
const main = async (areas) => {
  await launch(); await Promise.all(Object.entries(areas).map(([n, f]) => f().catch((e) => check(n, "ran to the end", false, String(e.stack ?? e).slice(0, 600)))));
  await browser.close(); fs.writeFileSync(`${out}/ui_results.json`, JSON.stringify(log, null, 1)); const bad = log.filter((x) => x.result !== "PASS").length; console.log(`${log.length - bad} of ${log.length} passed`); process.exit(bad ? 1 : 0);
};
module.exports = { launch, web, api, out, webOld, apiOld, log, check, call, sql, business, open, openIn, shot, overflow, go, txt, toast, field, btn, answer, quiet, main, fs };
