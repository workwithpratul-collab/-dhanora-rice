// Everything that moves because you scrolled or pointed. With reduced motion nothing here runs and the page is simply there.
import Lenis from "lenis";
import { $, $$, el } from "./dom.js";
import { calm } from "./stage.js";
/** Runs once, when the element comes into the window. @param {Element} e @param {() => void} f @param {string} [margin] */
export const seen = (e, f, margin = "0px 0px -12% 0px") => {
  const o = new IntersectionObserver(([x]) => {
    if (!x.isIntersecting) return;
    o.disconnect();
    f();
  }, { rootMargin: margin });
  o.observe(e);
};
/** Headlines arrive thin and grow heavy, word by word. Each word keeps its final width, so no line ever jumps. */
function words(/** @type {HTMLElement} */ h) {
  const L = (h.textContent ?? "").trim().split(/\s+/);
  h.replaceChildren(...L.flatMap((w, i) => [el("span", { class: "w", style: `--i:${i}` }, w), ...(i < L.length - 1 ? [" "] : [])]));
}
const hold = () => {
  const L = $$(".bold:not(.in)");
  L.forEach((h) => h.classList.add("weigh"));
  const W = L.flatMap((h) => $$(".w", h));
  W.forEach((w) => (w.style.width = ""));
  const S = W.map((w) => w.getBoundingClientRect().width / Number.parseFloat(getComputedStyle(w).fontSize));
  W.forEach((w, i) => (w.style.width = `${(S[i] + 0.004).toFixed(3)}em`));
  L.forEach((h) => h.classList.remove("weigh"));
};
/** The container is opened. @returns {Promise<void>} */
function unlock() {
  const d = $("#doors"), root = document.documentElement;
  if (!d || !root.classList.contains("shut")) return Promise.resolve();
  const im = /** @type {HTMLImageElement|null} */ ($("#hero img")), wait = (/** @type {number} */ n) => new Promise((r) => setTimeout(r, n));
  return Promise.all([wait(750), Promise.race([im?.decode().catch(() => {}), wait(2600)])]).then(async () => {
    d.classList.add("open");
    setTimeout(() => {
      root.classList.remove("shut");
      d.remove();
    }, 1500);
    await wait(650);
  });
}
export function move() {
  const top = /** @type {HTMLElement} */ ($("#top"));
  let y0 = scrollY;
  const head = () => {
    const y = scrollY;
    top.classList.toggle("solid", y > innerHeight * 0.55);
    if (Math.abs(y - y0) < 6) return;
    top.classList.toggle("away", y > y0 && y > 300 && !document.body.classList.contains("menu") && !top.contains(document.activeElement));
    y0 = y;
  };
  addEventListener("scroll", head, { passive: true });
  head();
  const show = (/** @type {Element} */ e) => {
    e.classList.add("in");
    setTimeout(() => $$(".w", e).forEach((w) => (w.style.width = "")), 2600);
  };
  if (calm()) {
    $$(".bold, .up, .lift").forEach((e) => e.classList.add("in"));
    return null;
  }
  $$(".bold").forEach(words);
  const first = $("#hero");
  void document.fonts.ready.then(hold);
  addEventListener("resize", hold);
  $$(".bold, .up, .lift").filter((e) => !first?.contains(e)).forEach((e) => seen(e, () => show(e)));
  for (const g of $$(".facts ul, .faq dl")) [...g.children].forEach((c, i) => /** @type {HTMLElement} */ (c).style.setProperty("--n", String(i % 4)));
  void Promise.all([unlock(), document.fonts.ready]).then(() => first && [...first.querySelectorAll(".bold, .up")].forEach(show));
  // photographs drift a little slower than the page
  const slow = $$(".hero .shot img, .price .shot img, .mill .lift img");
  let raf = 0;
  const drift = () => {
    raf = 0;
    for (const i of slow) {
      const r = /** @type {HTMLElement} */ (i.closest(".shot, .lift")).getBoundingClientRect();
      if (r.bottom >= 0 && r.top <= innerHeight) i.style.setProperty("--y", `${(((r.top + r.height / 2 - innerHeight / 2) / innerHeight) * -5).toFixed(2)}%`);
    }
  };
  addEventListener("scroll", () => (raf ||= requestAnimationFrame(drift)), { passive: true });
  drift();
  return matchMedia("(hover: none)").matches ? null : new Lenis({ autoRaf: true, lerp: 0.12 });
}
