// Browser check for the review of the follow-up: an old stored answer, and Save pressed again. Synthetic data only.
//   UI_DB=<database> node ui_check_p04c.cjs <web url> <api url> <output folder>     (needs lib.cjs beside it and playwright)
const { api, sql, check, business, open, shot, go, toast, quiet, main } = require("./lib.cjs");
const run = async () => {
  const a = "old stored answer"; const b = await business(api, "Replay Office"); await b.post("/customers", { name: "Saver Trading" }); await b.post("/cash-books", { name: "Main Cash", type: "debit" });
  const p = await open(b.email); const count = async () => (await b.get("/payments")).length;
  await go(p, "/payments"); await p.getByRole("button", { name: /payment/i }).first().click().catch(() => {}); const f = p.locator("#main form").first(); const keys = []; let lose = true;
  await p.route("**/api/v1/payments", async (r) => { if (r.request().method() !== "POST") return r.continue(); keys.push(r.request().headers()["idempotency-key"]); const res = await r.fetch(); if (lose) { lose = false; return r.abort(); } return r.fulfill({ response: res }); });
  const s = f.locator("select"); for (let i = 0; i < await s.count(); i++) { const o = await s.nth(i).locator("option").allTextContents(); const k = o.findIndex((x) => /Saver Trading|^Main Cash$/.test(x)); if (k >= 0) await s.nth(i).selectOption({ index: k }); }
  await f.locator("input[type=number]").first().fill("25"); const save = () => f.locator("button.btn").first().click();
  await save(); await toast(p); check(a, "the payment is saved, its answer is lost", (await count()) === 1);
  // as the version before the follow-up wrote it: path and hash only
  sql(`update saved_requests set request = split_part(request,' ',1) || ' ' || split_part(request,' ',2) where tenant_id='${b.id}'`);
  await save(); const said = await toast(p); check(a, "Save again: the app says that it was saved already", /saved already.*Nothing was saved again/.test(said), said); await shot(p, "replay-old-answer");
  await save(); const third = await toast(p); check(a, "Save a third time: still one payment", (await count()) === 1 && new Set(keys).size === 1, { third, payments: await count(), keys: new Set(keys).size });
  quiet(p, a, /409 POST \/payments|ERR_FAILED/); await p.context().close();
};
main({ run });
