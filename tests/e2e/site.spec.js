import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

const LANGS = ["", "hi/", "fr/", "ar/"], PAGES = ["", "mill/", "checks/", "papers/", "plain/", "office/"].flatMap((p) => LANGS.map((l) => l + p));
const PARTS = ["boxes", "rice", "broken", "bag", "brand", "port"];
/** @param {import("@playwright/test").Page} page */
const watch = (page) => {
  /** @type {string[]} */
  const bad = [];
  page.on("pageerror", (e) => bad.push(String(e)));
  page.on("console", (m) => m.type() === "error" && bad.push(m.text()));
  page.on("response", (r) => r.status() >= 400 && bad.push(`${r.status()} ${r.url()}`));
  return bad;
};
/** @param {import("@playwright/test").Page} page @param {string} k */
const slot = (page, k) => page.locator(`.slot[data-part="${k}"]`);
const axe = async (/** @type {import("@playwright/test").Page} */ page) => (await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze()).violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(" ")}`);
for (const p of PAGES)
  test(`/${p} loads clean, fits and is accessible`, async ({ page }) => {
    const bad = watch(page);
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(`./${p}`);
    await page.waitForLoadState("networkidle");
    expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
    await expect(page.locator("h1")).toHaveCount(1);
    await expect(page.locator(".end")).toContainText(/concept website|नमूना वेबसाइट|démonstration|موقع تجريبي/);
    expect(await axe(page)).toEqual([]);
    expect(bad).toEqual([]);
  });
for (const l of LANGS)
  test(`every choice opens, fits and is accessible in /${l}`, async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(`./${l}`);
    for (const k of PARTS) {
      await slot(page, k).click();
      const panel = page.locator("#panel");
      await expect(panel).toBeVisible();
      // the choices are on the screen, nothing covers them, and the sentence stays above them
      await expect
        .poll(() =>
          page.evaluate(() => {
            const P = /** @type {HTMLElement} */ (document.querySelector("#panel")), H = /** @type {HTMLElement} */ (document.querySelector("#hero")).getBoundingClientRect().bottom;
            const hidden = [...P.querySelectorAll("button:not(:disabled), input")].filter((b) => /** @type {HTMLElement} */ (b).offsetParent).filter((b) => { const r = b.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return r.bottom > H + 1 || !(e && (b.contains(e) || b.closest("label")?.contains(e))); }).length;
            const line = /** @type {HTMLElement} */ (document.querySelector("#line")).getBoundingClientRect().bottom;
            return { hidden, over: line > P.getBoundingClientRect().top, wide: document.documentElement.scrollWidth > innerWidth };
          }),
        )
        .toEqual({ hidden: 0, over: false, wide: false });
      expect(await axe(page)).toEqual([]);
    }
  });
test("the sentence, the sacks and the price follow every choice", async ({ page }) => {
  const bad = watch(page);
  await page.goto("./");
  await slot(page, "boxes").click();
  await page.locator(".count button").last().click();
  await expect(slot(page, "boxes")).toHaveText("3 containers");
  await expect(page.locator(".pic").last()).toHaveAttribute("data-name", "yard-3");
  await page.locator(".on").click();
  await page.locator('[name="made"][value="raw"]').check();
  await page.locator('[name="kind"][value="sona"]').check();
  await expect(slot(page, "rice")).toHaveText("white Sona Masuri");
  await page.locator(".on").click();
  await page.locator('[name="broken"][value="100"]').check();
  await expect(page.locator(".pic").last()).toHaveAttribute("data-name", "rice-sona-raw-100");
  await page.locator(".on").click();
  await page.locator('[name="bag"][value="25"]').check();
  await page.locator(".on").click();
  await page.locator("#brand").fill("test brand");
  await expect(slot(page, "brand")).toHaveText("TEST BRAND");
  // the name really is on the cloth
  await expect.poll(() => page.evaluate(() => { const c = /** @type {HTMLCanvasElement|null} */ (document.querySelector(".pic:last-child canvas")); if (!c) return 0; const D = /** @type {CanvasRenderingContext2D} */ (c.getContext("2d")).getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < D.length; i += 4) n += +(D[i] > 100); return n; })).toBeGreaterThan(500);
  await page.locator(".on").click();
  await page.locator('[name="port"][value="jeddah"]').check();
  await expect(page.locator(".about")).toContainText("Saudi food authority");
  await expect(page.locator(".map svg")).toHaveAttribute("aria-label", /Jeddah/);
  await page.locator(".on").click();
  await expect(page.locator("#lines")).toContainText("3,120 × 25 kg");
  await expect(page.locator("#lines")).toContainText("Broken rice only");
  await expect(page.locator("#docs .extra")).toContainText("SFDA");
  expect(bad).toEqual([]);
});
test("an order is checked, sent and lands on the board", async ({ page }) => {
  await page.goto("./#4~ir64~raw~15~50~other~cif~TEST NAME~Test Harbour");
  await expect(page.locator("#line")).toHaveText(/4 containers of white IR-64, 15% broken, in 50 kg jute sacks printed TEST NAME, to Test Harbour\./);
  await page.locator("#go").click();
  expect(await axe(page)).toEqual([]);
  await expect(page.locator('#ask [value="cif"]')).toBeChecked();
  await page.locator("#ask .go").click();
  await expect(page.locator("#ewho")).toContainText("name");
  await expect(page.locator("#who")).toBeFocused();
  await page.locator("#who").fill("Test Trader");
  await page.locator("#reach").fill("trader@example.com");
  await page.locator("#sample").check();
  await page.locator("#ask .go").click();
  await expect(page.locator("#sent")).toContainText("nobody will write to you");
  await page.locator("#sent a").click();
  const l = page.locator(".lead", { hasText: "Test Trader" });
  await expect(l).toContainText("104 tonnes");
  await expect(l).toContainText("Test Harbour, CIF");
  await expect(l).toContainText("Wants a sample first");
  await l.locator("select").selectOption("quoted");
  await page.reload();
  await expect(page.locator(".lead", { hasText: "Test Trader" }).locator("select")).toHaveValue("quoted");
  await page.locator("#clear").click();
  await expect(page.locator(".lead", { hasText: "Test Trader" })).toHaveCount(0);
});
test("changing language keeps the order", async ({ page }) => {
  await page.goto("./");
  await slot(page, "boxes").click();
  await page.locator(".count button").last().click();
  await page.locator("#lang").selectOption({ label: "العربية" });
  await expect(page.locator("html")).toHaveAttribute("dir", "rtl");
  await expect(slot(page, "boxes")).toHaveText("3 حاويات");
});
test("it can all be done with the keyboard", async ({ page, isMobile }) => {
  test.skip(isMobile);
  await page.goto("./");
  await slot(page, "broken").focus();
  await page.keyboard.press("Enter");
  await expect(page.locator('[name="broken"]:checked')).toBeFocused();
  await page.keyboard.press("ArrowRight");
  await expect(slot(page, "broken")).toHaveText("15% broken");
  await page.keyboard.press("Escape");
  await expect(slot(page, "broken")).toBeFocused();
  await expect(page.locator("#panel")).toBeHidden();
});
test("the picture never climbs into the words", async ({ page, isMobile }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  for (const [w, h] of isMobile ? [[360, 640], [390, 750], [430, 932]] : [[1366, 640], [1440, 900], [1920, 1000], [768, 1024], [1024, 768]]) {
    await page.setViewportSize({ width: w, height: h });
    await page.goto("./#20~ir64~raw~5~50~cotonou~fob~~");
    await slot(page, "boxes").click();
    await expect(page.locator(".pic").last()).toHaveAttribute("data-name", "yard-20");
    // the top container of the stack, worked out from the picture's own numbers
    await expect.poll(() => page.evaluate((p) => { const b = /** @type {HTMLElement} */ (document.querySelector(".pic:last-child")).getBoundingClientRect(), t = p ? 0.2 + (5 * 2.61) / Math.max(13.05 / 0.42, 27.4) : 0.12 + 0.41; return b.bottom - b.height * t - /** @type {HTMLElement} */ (document.querySelector("#line")).getBoundingClientRect().bottom; }, w <= 560), `${w}x${h}`).toBeGreaterThan(-2);
  }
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
