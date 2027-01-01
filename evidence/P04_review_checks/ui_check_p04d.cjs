// Browser check for the independent P04 review: decisions with a version, and half finished bulk rows. Synthetic data only.
//   UI_DB=<database> node ui_check_p04d.cjs <web url> <api url> <output folder>     (needs lib.cjs beside it and playwright)
const { api, check, business, open, shot, go, txt, toast, btn, answer, quiet, main } = require("./lib.cjs");
const entry = (b, c, p = {}) => ({ date: b.today, customerId: c, application: "Typing", applicationNo: "", amount: 0, serviceCharge: 100, vat: false, ...p });
const why = (p, i) => p.locator(`[data-why="${i}"]`).innerText(); const cell = (p, i, f) => p.locator(`tr[data-i="${i}"] [data-f="${f}"]`).locator("input, select").first();
const upload = (p, name, text) => p.locator("#main input[type=file]").setInputFiles({ name, mimeType: "text/csv", buffer: Buffer.from(text) });

const decide = async () => {
  const a = "decisions"; const b = await business(api, "Decide Office"); await b.set({ approvals: true }); const c = (await b.post("/customers", { name: "Alpha Trading LLC" })).id;
  await b.post("/bulk-entry", ["One", "Two", "Three"].map((x) => entry(b, c, { application: x }))); const rec = async (n) => (await b.get("/records")).find((r) => r.application === n); const sent = [];
  const p = await open(b.email), q = await open(b.email); for (const x of [p, q]) { x.on("request", (r) => { if (r.method() !== "GET" && /approve|reject|restore|void|review|DELETE/.test(r.method() + r.url()) && /api\/v1/.test(r.url())) sent.push([r.url().split("/").pop(), r.postData()]); }); await go(x, "/data-pool"); }
  const row = (x, n) => x.locator("#main tr", { hasText: n }); const press = (x, n, name) => row(x, n).getByText(name, { exact: true }).click();
  await press(p, "One", "Approve"); await toast(p); await press(q, "One", "Approve"); const late = await toast(q); check(a, "a second person with an old page does not give the final approval by mistake", /Someone else changed/.test(late) && (await rec("One")).status === "manager_approved", late); await shot(q, "decide-1-old-page");
  await p.waitForTimeout(300); await press(p, "Two", "Reject"); await answer(p, "Typed twice"); await toast(p); await p.waitForTimeout(300); await press(p, "Two", "Restore"); await toast(p); check(a, "reject and restore work from the screen", (await rec("Two")).status === "pending");
  await p.waitForTimeout(300); await press(p, "Three", "Delete"); await answer(p, "Typed twice"); await toast(p); check(a, "delete works from the screen", !(await rec("Three")));
  const inv = (await b.post("/invoices", { kind: "invoice", date: b.today, customerId: c, vatApplicable: false, lines: [{ description: "Visa typing", qty: 1, govFee: 0, serviceFee: 100, discount: 0 }] })).id;
  await go(p, "/invoices/" + inv); await btn(p, "Cancel").click(); await answer(p, "Wrong customer"); await toast(p); check(a, "cancelling an invoice works from the screen", (await b.get("/invoices/" + inv)).invoice.status === "Void" || /cancel/i.test(await txt(p)), (await b.get("/invoices/" + inv)).invoice.status);
  const till = (await b.post("/cash-books", { name: "Till", type: "debit" })).id; for (const r of ["Counted more", "Counted less"]) await b.post("/adjustments", { date: b.today, accountType: "cashBook", accountId: till, amount: 5, category: "Other", reason: r });
  await go(p, "/adjustments"); await press(p, "Counted more", "Approve"); await toast(p); await p.waitForTimeout(300); await press(p, "Counted less", "Reject"); await toast(p); const adj = await b.get("/adjustments"); check(a, "an adjustment is approved and rejected from the screen", adj.map((x) => x.status).sort().join() === "approved,rejected", adj.map((x) => x.status));
  check(a, "every decision was sent with a version", sent.length === 8 && sent.every(([, d]) => /"version":\d+/.test(d ?? "")), sent.map(([u, d]) => u.slice(0, 8) + " " + /"version":\d+/.test(d ?? "")));
  quiet(p, a, /browser prompt/); quiet(q, a, /^409 POST \/records\/.*approve/); await p.context().close(); await q.context().close();
};

const partial = async () => {
  const a = "half finished rows"; const b = await business(api, "Rows Office"); await b.post("/customers", { name: "Alpha Trading LLC" }); await b.post("/customers", { name: "Beta LLC" }); const p = await open(b.email); await go(p, "/bulk"); const n = async () => (await b.get("/records")).length;
  await btn(p, "Save all").click(); check(a, "eight untouched rows with today's date are blank", /Fill at least one row/.test(await toast(p)));
  const good = async (i, no) => { await cell(p, i, "customerId").selectOption({ label: "Alpha Trading LLC" }); await cell(p, i, "application").fill("Typing"); await cell(p, i, "applicationNo").fill(no); await cell(p, i, "serviceCharge").fill("100"); };
  await good(0, "A-1"); await cell(p, 2, "customerId").selectOption({ label: "Beta LLC" }); await cell(p, 3, "date").fill("2026-12-15"); await cell(p, 4, "vat").uncheck();
  await btn(p, "Save all").click(); const no = await toast(p); check(a, "a row with only a customer, a date or an unticked VAT box stops the save", /3 rows need a look. Nothing was saved/.test(no) && (await n()) === 0, no);
  check(a, "each of them says what is missing", /Enter the service or an amount/.test(await why(p, 2)) && /Choose the customer/.test(await why(p, 3)) && /Choose the customer/.test(await why(p, 4)), [await why(p, 2), await why(p, 3), await why(p, 4)]); await shot(p, "rows-1-partial");
  await p.getByRole("button", { name: /Save the 1 good row/ }).click(); const some = await toast(p); check(a, "saving the good one keeps the three here", /3 still here/.test(some) && (await n()) === 1 && (await p.locator("#main").innerText()).includes("Choose the customer"), some);
  await btn(p, "Clear all").click(); await answer(p);
  // a file: a full row, a blank line of commas, a row without a date, a row with only a date, a row with only "yes" for VAT
  const d = b.today; await upload(p, "jobs.csv", ["date,customer,service,application_no,govt_fee,paid_from,agent,service_charge,discount,commission,agent_fee,staff,vat,employee", `${d},Alpha Trading LLC,Typing,F-1,0,,,100,0,0,0,,no,`, ",,,,,,,,,,,,,", ",Beta LLC,Typing,F-2,0,,,100,0,0,0,,no,", `${d},,,,,,,,,,,,,`, ",,,,,,,,,,,,yes,"].join("\r\n")); await toast(p);
  const rows = await p.locator("tr[data-i]").count(); await btn(p, "Save all").click(); const f = await toast(p); const says = await p.locator("[data-why]").allInnerTexts();
  check(a, "from a file: no date, only a date and only VAT are problems, and nothing is saved", /3 rows need a look/.test(f) && (await n()) === 1 && says.filter((x) => /Enter the date/.test(x)).length === 2 && says.length === 3, { rows, f, says }); await shot(p, "rows-2-file");
  await p.getByRole("button", { name: /Save the 1 good row/ }).click(); await toast(p); const batch = (await b.get("/bulk-entry/batches")).find((x) => x.name === "jobs.csv"); check(a, "the saved batch counts 4 rows sent and 1 saved", batch.received === 4 && batch.saved === 1, [batch.received, batch.saved]);
  quiet(p, a); await p.context().close();
};
main({ decide, partial });
