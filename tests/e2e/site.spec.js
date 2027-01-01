import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

const LANGS = ["", "hi/", "fr/", "ar/"], CHOICES = ["boxes", "rice", "broken", "bag", "brand", "port"], PARTS = ["mill", "rice", "steps", "checks", "brand", "ports", "order", "questions"];
/** @typedef {import("@playwright/test").Page} Page */
const watch = (/** @type {Page} */ page) => {
  /** @type {string[]} */
  const bad = [];
  page.on("pageerror", (e) => bad.push(String(e)));
  page.on("console", (m) => m.type() === "error" && bad.push(m.text()));
  page.on("response", (r) => r.status() >= 400 && bad.push(`${r.status()} ${r.url()}`));
  return bad;
};
const slot = (/** @type {Page} */ page, /** @type {string} */ k) => page.locator(`.slot[data-part="${k}"]`);
const wide = (/** @type {Page} */ page) => page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
const axe = async (/** @type {Page} */ page) => (await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"]).analyze()).violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(" ")}`);
const still = (/** @type {Page} */ page) => page.emulateMedia({ reducedMotion: "reduce" });
for (const l of LANGS) {
  test(`/${l} loads clean, fits and is accessible`, async ({ page }) => {
    const bad = watch(page);
    await still(page);
    await page.goto(`./${l}`);
    await page.waitForLoadState("networkidle");
    await expect.poll(() => wide(page)).toBeLessThanOrEqual(0);
    await expect(page.locator("h1")).toHaveCount(1);
    await expect(page.locator(".end")).toContainText(/concept website|नमूना वेबसाइट|démonstration|موقع تجريبي/);
    expect(await axe(page)).toEqual([]);
    expect(bad).toEqual([]);
  });
  test(`everything in /${l} appears by scrolling alone, at every width`, async ({ page }) => {
    test.setTimeout(90000);
    const bad = watch(page);
    await page.goto(`./${l}`);
    await expect(page.locator("#doors")).toHaveCount(0, { timeout: 15000 });
    for (const s of PARTS) {
      const h = page.locator(`#${s} h2`).first();
      await h.evaluate((e) => window.scrollTo({ top: e.getBoundingClientRect().top + window.scrollY - window.innerHeight * 0.4, behavior: "instant" }));
      await expect(h).toHaveClass(/in/);
    }
    for (const [w, h] of [[320, 640], [768, 1024], [1024, 640], [1920, 1080]]) {
      await page.setViewportSize({ width: w, height: h });
      await expect.poll(() => wide(page), { message: String(w) }).toBeLessThanOrEqual(0);
    }
    expect(bad).toEqual([]);
  });
  test(`every choice opens and fits in /${l}`, async ({ page }) => {
    await still(page);
    await page.goto(`./${l}`);
    for (const k of CHOICES) {
      await slot(page, k).click();
      await expect(page.locator("#panel")).toBeVisible();
      await page.locator("#order").evaluate((e) => window.scrollTo({ top: e.getBoundingClientRect().top + window.scrollY, behavior: "instant" }));
      await expect
        .poll(() =>
          page.evaluate(() => {
            const P = /** @type {HTMLElement} */ (document.querySelector("#panel")), H = /** @type {HTMLElement} */ (document.querySelector("#order")).getBoundingClientRect().bottom, line = /** @type {HTMLElement} */ (document.querySelector("#line")).getBoundingClientRect().bottom, p = P.getBoundingClientRect();
            return { out: p.bottom > H + 1, over: line > p.top, wide: document.documentElement.scrollWidth > innerWidth };
          }), { message: k })
        .toEqual({ out: false, over: false, wide: false });
    }
    expect(await axe(page)).toEqual([]);
  });
}
test("the sentence, the picture and the price follow every choice", async ({ page }) => {
  await still(page);
  await page.goto("./");
  await page.locator("#order").scrollIntoViewIfNeeded();
  await expect(page.locator(".pic").last()).toHaveAttribute("data-name", "yard-2", { timeout: 15000 });
  await slot(page, "boxes").click();
  await page.locator(".count button").last().click();
  await expect(slot(page, "boxes")).toHaveText("3 containers");
  await expect(page.locator(".pic").last()).toHaveAttribute("data-name", "yard-3");
  await page.locator("#panel .on").click();
  await page.locator('[name="made"][value="raw"]').check();
  await expect(slot(page, "rice")).toHaveText("white IR-64");
  await expect(page.locator("#sum")).toContainText("78 tonnes");
  await expect(page.locator("#now")).toContainText("3 containers of white IR-64");
  await slot(page, "port").click();
  await page.locator('[name="port"][value="mombasa"]').check();
  await expect(page.locator(".about")).toContainText("Kenya");
  await page.keyboard.press("Escape");
  await expect(page.locator("#panel")).toBeHidden();
  await page.reload();
  await expect(slot(page, "port")).toHaveText("Mombasa");
});
test("a name typed beside the sacks reaches the sacks, the sentence and the order page", async ({ page }) => {
  await still(page);
  await page.goto("./");
  await page.locator("#mark-in").fill("golden field");
  await expect(page.locator("#sacks canvas")).toBeVisible();
  const ink = () => page.locator("#sacks canvas").evaluate((c) => { const e = /** @type {HTMLCanvasElement} */ (c), d = /** @type {CanvasRenderingContext2D} */ (e.getContext("2d")).getImageData(0, 0, e.width, e.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) n += d[i] > 40 ? 1 : 0; return n; });
  await expect.poll(ink).toBeGreaterThan(2000);
  await expect(slot(page, "brand")).toHaveText("GOLDEN FIELD");
  await page.locator("#one").click();
  await expect(page.locator("#lines")).toContainText("GOLDEN FIELD");
  await expect(page.locator("#docs")).toContainText("Cargo tracking note");
  await page.locator("#shut").click();
  await expect(page.locator("#sheet")).toBeHidden();
});
test("a shared link brings the order back, in every language", async ({ page }) => {
  await still(page);
  for (const l of LANGS) {
    await page.goto(`./${l}#5~sona~raw~15~25~jebelali~fob~PEARL~`);
    await expect(slot(page, "brand")).toHaveText("PEARL");
    await page.goto("about:blank");
  }
});
test("ports lead the map, rice bins open, the two heaps can be compared", async ({ page }) => {
  await still(page);
  await page.goto("./");
  await page.locator('[data-port="houston"] button').click();
  await expect(page.locator('[data-port="houston"]')).toHaveClass(/on/);
  await expect(page.locator(".way.on")).toHaveCount(1);
  await page.locator(".bin").nth(3).click();
  await expect(page.locator(".bin.on")).toHaveCount(1);
  await expect(page.locator(".bin").nth(3).locator(".more")).toBeVisible();
  await page.locator("#split input").fill("80");
  expect(await page.locator("#split").evaluate((e) => e.style.getPropertyValue("--c"))).toBe("0.8");
});
test("a price can be asked for, and mistakes are explained", async ({ page }) => {
  await still(page);
  await page.goto("./");
  await page.locator(".hero .btn").first().click();
  await expect(page.locator("#order")).toBeInViewport();
  await page.locator("#go").click();
  await page.locator("#ask .btn").click();
  await expect(page.locator("#who")).toBeFocused();
  await page.locator("#who").fill("Sample Foods");
  await page.locator("#reach").fill("abc");
  await page.locator("#ask .btn").click();
  await expect(page.locator("#ereach")).toContainText("country code");
  await page.locator("#reach").fill("+229 01 00 00 00 00");
  await page.locator("#ask .btn").click();
  await expect(page.locator("#sent")).toContainText("Thank you, Sample Foods");
  await expect(page.locator("#sent")).toContainText("nothing was sent");
});
test("the menu on a small screen opens, closes and gives focus back", async ({ page }) => {
  test.skip((page.viewportSize()?.width ?? 0) > 1248, "the links are always there");
  await still(page);
  await page.goto("./");
  await page.locator("#burger").click();
  await expect(page.locator("#menu a").first()).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.locator("#menu a").first()).toBeHidden();
  await expect(page.locator("#burger")).toBeFocused();
});
