// Six ports on one map. The lines draw themselves when the map is reached, and a ship sails to the port that leads.
import { FROM, PORTS, ROUTES } from "../domain/rice.js";
import { LAND } from "../data/land.js";
import { $, $$, el } from "./dom.js";
import { t } from "../words.js";
import { calm } from "./stage.js";
const NS = "http://www.w3.org/2000/svg", BOX = [214, 296, 586, 330];
/** @param {number[]} p */
const flat = ([lon, lat]) => [(1000 * (lon + 180)) / 360, 500 - (1000 / (2 * Math.PI)) * Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360))];
const svg = (/** @type {string} */ tag, /** @type {Record<string, any>} */ a) => {
  const e = document.createElementNS(NS, tag);
  for (const k in a) e.setAttribute(k, a[k]);
  return e;
};
const mid = (/** @type {number[]} */ a, /** @type {number[]} */ b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], f = (/** @type {number[]} */ p) => `${p[0].toFixed(2)} ${p[1].toFixed(2)}`;
/** @param {HTMLElement} root @param {HTMLElement} list */
export function makeWorld(root, list) {
  const view = svg("svg", { viewBox: BOX.join(" "), "aria-hidden": "true" }), rows = $$("[data-port]", list), boat = svg("circle", { r: 4.2, class: "boat" });
  view.append(svg("path", { d: LAND, class: "land" }));
  /** @type {Record<string, SVGPathElement>} */
  const ways = {};
  Object.keys(PORTS).forEach((k, i) => {
    const L = [FROM, ...ROUTES[k], PORTS[k].at].map(flat), d = `M${f(L[0])}${L.slice(1, -1).map((p, j) => `${j ? "" : `L${f(mid(L[0], p))}`}Q${f(p)} ${f(mid(p, L[j + 2]))}`).join("")}L${f(L[L.length - 1])}`;
    ways[k] = /** @type {SVGPathElement} */ (svg("path", { d, class: "way", pathLength: 1, style: `--n:${i}` }));
    view.append(ways[k]);
  });
  view.append(boat);
  root.append(view);
  const pin = (/** @type {number[]} */ at, /** @type {string} */ w, /** @type {string} */ c) => {
    const [x, y] = flat(at);
    return el("span", { class: `pin ${c}`, style: `left:${((x - BOX[0]) / BOX[2]) * 100}%;top:${((y - BOX[1]) / BOX[3]) * 100}%` }, el("b", {}, w));
  };
  root.append(pin(FROM, t("vizag"), "home"), ...Object.entries(PORTS).map(([k, p]) => pin(p.at, t(`p.${k}`), k)));
  let now = "", raf = 0, t0 = 0;
  const sail = (/** @type {number} */ ms) => {
    const w = ways[now], n = w.getTotalLength(), q = Math.min(1, ((ms - t0) / 5200) % 1.25), e = q < 0.5 ? 2 * q * q : 1 - 2 * (1 - q) ** 2, a = w.getPointAtLength(n * (calm() ? 1 : e));
    boat.setAttribute("cx", String(a.x));
    boat.setAttribute("cy", String(a.y));
    raf = calm() || !seen ? 0 : requestAnimationFrame(sail);
  };
  let seen = false;
  const lead = (/** @type {string} */ k) => {
    if (k === now) return;
    now = k;
    for (const q in ways) ways[q].classList.toggle("on", q === k);
    view.append(ways[k], boat);
    for (const r of rows) {
      r.classList.toggle("on", r.dataset.port === k);
      $("button", r)?.setAttribute("aria-pressed", String(r.dataset.port === k));
    }
    $$(".pin", root).forEach((p) => p.classList.toggle("on", p.classList.contains(k)));
    t0 = performance.now();
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(sail);
  };
  for (const r of rows) for (const e of ["pointerenter", "click", "focusin"]) r.addEventListener(e, () => lead(r.dataset.port ?? ""));
  new IntersectionObserver(([x]) => {
    seen = x.isIntersecting;
    if (seen) root.classList.add("in");
    if (seen && !raf) raf = requestAnimationFrame(sail);
  }, { rootMargin: "-10% 0px" }).observe(root);
  lead("cotonou");
}
