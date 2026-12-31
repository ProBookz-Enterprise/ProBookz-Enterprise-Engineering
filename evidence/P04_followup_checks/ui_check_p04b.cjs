// Browser checks for the answer to the P03 review. Synthetic data only.
//   UI_DB=<database> node ui_check_p04b.cjs <web url> <api url> <output folder>     (needs lib.cjs beside it and playwright)
const { api, check, business, open, shot, overflow, go, quiet, main } = require("./lib.cjs");
const run = async () => {
  const a = "old period"; const b = await business(api, "Review Office"); const c = (await b.post("/customers", { name: "Alpha Trading LLC", vatTrn: "TRN-OLD" })).id;
  const p = await open(b.email); const note = () => p.locator(".lookback").count(); const past = "?from=2026-01-01&to=2026-01-31";
  for (const [page, now, old] of [["profit-loss", "", past], ["partners", "", past], ["vat", "", "?date=2026-01-15"]]) {
    const path = page === "profit-loss" ? "/reports/pl" : "/" + page;
    await go(p, path + now); check(a, `${page}: no note for the present period`, (await note()) === 0);
    await go(p, path + old); await p.waitForTimeout(400); check(a, `${page}: an ended period says it is a provisional view`, (await note()) === 1 && /Provisional view/.test(await p.locator(".lookback").innerText()), path);
    await shot(p, `review-${page}`);
  }
  quiet(p, a); await p.context().close();
};
main({ run });
