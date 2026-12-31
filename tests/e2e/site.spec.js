import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

const PAGES = ["", "mill/", "checks/", "papers/", "plain/", "office/"].flatMap((p) => [p, `hi/${p}`]);
/** @param {import("@playwright/test").Page} page */
const watch = (page) => {
  /** @type {string[]} */
  const bad = [];
  page.on("pageerror", (e) => bad.push(String(e)));
  page.on("console", (m) => m.type() === "error" && bad.push(m.text()));
  page.on("response", (r) => r.status() >= 400 && bad.push(`${r.status()} ${r.url()}`));
  return bad;
};
/** Brings a step to the top of the screen. @param {import("@playwright/test").Page} page @param {string} id */
const go = (page, id) => page.evaluate((s) => scrollTo(0, /** @type {Element} */ (document.querySelector(s)).getBoundingClientRect().top + scrollY), id);
for (const p of PAGES)
  test(`/${p} loads clean, fits and is accessible`, async ({ page }) => {
    const bad = watch(page);
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(`./${p}`);
    await page.waitForLoadState("networkidle");
    expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
    await expect(page.locator("h1")).toHaveCount(1);
    await expect(page.locator("body")).toContainText(p.startsWith("hi/") ? "नमूना साइट" : "This is a concept");
    const r = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze();
    expect(r.violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(" ")}`)).toEqual([]);
    expect(bad).toEqual([]);
  });
test("the broken grains are counted out, and the answer matches the choice", async ({ page }) => {
  await page.goto("./?probe");
  await go(page, "#tray");
  if (await page.locator("html.flat").count()) return; // no graphics chip: the tray is only described
  await page.locator('[data-broken="25"]').click();
  await page.waitForTimeout(600);
  await page.locator("#count").click();
  await expect(page.locator("#out")).toContainText("That is 25%", { timeout: 15000 });
  await page.locator("#count").click();
  await expect(page.locator("#out")).toContainText("three quarters");
});
test("the ruler follows the picture from millimetres to metres", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("./?probe");
  await expect(page.locator("#ruler")).toHaveAttribute("aria-label", /1\.\d+ cm/);
  await go(page, "#ship");
  await expect(page.locator("#ruler")).toHaveAttribute("aria-label", /(88|186) m/);
  await go(page, "#grain");
  await expect(page.locator("#ruler")).toHaveAttribute("aria-label", /1\.\d+ cm/);
});
test("a whole order arrives on the board", async ({ page }) => {
  await page.goto("./?probe");
  await go(page, "#sack");
  await page.locator("#brand").fill("Test Brand");
  await page.locator('[data-bag="25"]').click();
  await go(page, "#load");
  await expect(page.locator("#h2c")).toHaveText("One container holds 1,040 of them");
  for (let i = 0; i < 2; i++) await page.locator("#more").click();
  await expect(page.locator("#all")).toHaveText("3 containers, 78 tonnes, 3,120 sacks");
  await go(page, "#ship");
  await page.locator("#port").selectOption("jeddah");
  await page.locator('[data-basis="cif"]').click();
  await expect(page.locator("#docs .extra")).toHaveText("Saudi food authority listing");
  await page.locator("#ask button").click();
  await expect(page.locator("#ewho")).toContainText("name");
  await expect(page.locator("#who")).toBeFocused();
  await page.locator("#who").fill("Test Trader");
  await page.locator("#reach").fill("trader@example.com");
  await page.locator("#sample").check();
  await page.locator("#ask button").click();
  await expect(page.locator("#sent")).toContainText("nobody will write to you");
  await page.locator("#sent a").click();
  const l = page.locator(".lead", { hasText: "Test Trader" });
  await expect(l).toContainText("78 tonnes");
  await expect(l).toContainText("Test Brand");
  await expect(l).toContainText("Wants a sample first");
  await l.locator("select").selectOption("quoted");
  await page.reload();
  await expect(page.locator(".lead", { hasText: "Test Trader" }).locator("select")).toHaveValue("quoted");
  await page.locator("#clear").click();
  await expect(page.locator(".lead", { hasText: "Test Trader" })).toHaveCount(0);
});
test("changing language keeps the order", async ({ page }) => {
  await page.goto("./?probe");
  await go(page, "#load");
  await page.locator("#more").click();
  await page.evaluate(() => scrollTo(0, 0));
  await page.locator(".lang").click();
  await expect(page.locator("html")).toHaveAttribute("lang", "hi");
  await expect(page.locator("#boxes")).toHaveText("2");
});
test("every control of a step is on the screen and nothing covers it", async ({ page }) => {
  await page.goto("./?probe");
  await expect(page.locator("body.poured")).toBeVisible({ timeout: 15000 });
  await page.waitForTimeout(900);
  for (const [step, c] of [["#grain", "[data-kind],[data-made]"], ["#tray", "[data-broken],#count"], ["#sack", "#brand,[data-bag]"], ["#load", "#less,#more"], ["#ship", "#port,[data-basis]"]]) {
    await go(page, step);
    await page.waitForTimeout(250);
    expect(await page.evaluate((c) => [...document.querySelectorAll(c)].filter((b) => /** @type {HTMLElement} */ (b).offsetParent).filter((b) => { const r = b.getBoundingClientRect(); return r.bottom > innerHeight + 1 || !b.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)); }).length, c), step).toBe(0);
  }
});
test("it still works as pictures when the browser cannot draw", async ({ page }) => {
  await page.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = /** @type {any} */ (function (/** @type {string} */ k, /** @type {any[]} */ ...a) { return k === "webgl2" ? null : /** @type {any} */ (g).call(this, k, ...a); }); });
  await page.goto("./");
  await go(page, "#load");
  await page.locator("#more").click();
  await expect(page.locator("#lines")).toContainText("2 containers");
});
test("the menu on a phone opens, closes and gives focus back", async ({ page, isMobile }) => {
  test.skip(!isMobile);
  await page.goto("./");
  const b = page.locator(".open-menu");
  await b.click();
  await expect(page.locator("#menu a").first()).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.locator("#menu a").first()).toBeHidden();
  await expect(b).toBeFocused();
});
