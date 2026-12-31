// The one picture behind the sentence. It always shows the thing that was changed last.
import { FROM, PORTS, ROUTES } from "../domain/rice.js";
import { LAND } from "../data/land.js";
import { $, el } from "./dom.js";
import { t } from "../words.js";
import { printer } from "./print.js";

export const calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const phone = matchMedia("(max-width: 560px)");
/** Same drawing as tools/map.py. @param {number[]} p */
const flat = ([lon, lat]) => [(1000 * (lon + 180)) / 360, 500 - (1000 / (2 * Math.PI)) * Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360))];
const NS = "http://www.w3.org/2000/svg";
/** @param {string} tag @param {Record<string, any>} a */
const svg = (tag, a = {}) => {
  const e = document.createElementNS(NS, tag);
  for (const k in a) e.setAttribute(k, a[k]);
  return e;
};
/** @param {HTMLElement} root @param {string} up @param {() => number} free where the words end, so the route starts below them */
export function makeStage(root, up, free) {
  const pics = /** @type {HTMLElement} */ ($(".pics", root)), map = /** @type {HTMLElement} */ ($(".map", root)), print = printer(up);
  let token = 0, now = "";
  const src = (/** @type {string} */ n) => `${up}art/${n}-${phone.matches ? "p" : "d"}.webp`;
  /** Where things stand in a picture, as a share of its height from the bottom. Same numbers as tools/rice/goods.py. @param {string} name */
  function stands(name) {
    if (name === "goods-sacks") return phone.matches ? { base: 0.18, top: 0.52 } : { base: 0.09, top: 0.48 };
    if (!name.startsWith("yard")) return null;
    const n = Number(name.slice(5)), p = phone.matches, across = p ? (n === 1 ? 1 : n <= 4 ? 2 : n <= 9 ? 3 : 4) : Math.min(n, 5), H = Math.ceil(n / across) * 2.61, W = across * 2.6, base = p ? 0.2 : 0.12;
    return { base, top: base + H / (p ? Math.max(H / 0.42, (W * 1.22) / 0.463, 7.4) : Math.max(H / 0.41, (W * 1.16) / 1.78, 7)) };
  }
  /** Every picture fits itself into the room left under the words. */
  function lay() {
    const box = /** @type {HTMLElement|null} */ (pics.lastElementChild), W = root.clientWidth, H = root.clientHeight;
    if (!box || !W) return;
    const all = W * (phone.matches ? 2.16 : 0.5625), room = Math.max(90, H - free()), s = stands(box.dataset.name ?? "");
    if (!s) return void (box.style.bottom = `${Math.min(0, room - all * (phone.matches ? 0.37 : 0.53))}px`);
    const k = Math.min(1, room / (all * (s.top - s.base + 0.05)));
    box.style.width = `${k * 100}%`;
    box.style.left = `${(1 - k) * 50}%`;
    box.style.bottom = `${-all * k * (s.base - 0.045)}px`;
    box.classList.toggle("small", k < 0.99);
  }
  new ResizeObserver(lay).observe(root);
  /** @param {string} name @param {"heap"|"goods"} sort @param {(box:HTMLElement)=>Promise<void>|void} [extra] */
  async function show(name, sort, extra) {
    map.classList.remove("live");
    pics.classList.remove("off");
    const file = src(name);
    if (now === file) return extra?.(/** @type {HTMLElement} */ (pics.lastElementChild));
    const mine = ++token, im = /** @type {HTMLImageElement} */ (el("img", { src: file, alt: "", decoding: "async" }));
    try {
      await im.decode();
    } catch {
      return; // the last good picture stays
    }
    if (mine !== token) return;
    const box = el("div", { class: `pic ${sort}`, "data-name": name }, im);
    await extra?.(box);
    if (mine !== token) return;
    now = file;
    const old = [...pics.children];
    pics.append(box);
    lay();
    if (calm()) return old.forEach((o) => o.remove());
    box.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 420, easing: "ease-out" }).finished.then(() => old.forEach((o) => o.remove()), () => {});
  }
  // the map is drawn once, then the window over it moves
  const land = svg("path", { d: LAND, class: "land" }), way = svg("path", { class: "way" }), sent = svg("path", { class: "sent" }), ship = svg("g", { class: "boat" }), view = svg("svg", { role: "img", preserveAspectRatio: "xMidYMid slice" });
  ship.append(svg("rect", { x: -7, y: -4, width: 14, height: 8 }), svg("path", { d: "M-2.4 -4v8M2.4 -4v8" }));
  view.append(land, way, sent, ship);
  const pins = [el("b", { class: "pin" }), el("b", { class: "pin" })];
  map.append(view, ...pins);
  let box = [560, 470, 620, 300], raf = 0, sail = 1;
  /** @type {{port:string, L:number[][]}} */
  let trip = { port: "", L: [] };
  function draw() {
    const W = map.clientWidth || 1, H = map.clientHeight || 1, [cx, cy, w, h] = box, top = Math.min(H * 0.62, free()), k = Math.min(W / w, (H - top) / h), vw = W / k, vh = H / k, x0 = cx - vw / 2, y0 = cy - (top + (H - top) / 2) / k;
    map.style.setProperty("--free", `${top}px`);
    sent.setAttribute("stroke-width", String(4 / k));
    view.setAttribute("viewBox", `${x0} ${y0} ${vw} ${vh}`);
    const at = (/** @type {number[]} */ p) => [(p[0] - x0) * k, (p[1] - y0) * k];
    const L = trip.L, ends = L.length ? [L[0], L[L.length - 1]] : [flat(FROM)];
    pins.forEach((p, i) => {
      p.hidden = !ends[i];
      if (!ends[i]) return;
      const [x, y] = at(ends[i]);
      p.style.translate = `${x}px ${y}px`;
      p.classList.toggle("left", x > W - 170);
    });
    if (L.length < 2) return ship.setAttribute("visibility", "hidden");
    const path = /** @type {SVGPathElement} */ (way), all = path.getTotalLength(), d = all * sail, a = path.getPointAtLength(d);
    sent.setAttribute("stroke-dasharray", `${d} ${all}`);
    ship.setAttribute("visibility", "visible");
    ship.setAttribute("transform", `translate(${a.x} ${a.y}) scale(${1.5 / k})`);
  }
  /** @param {string} port @param {string} place */
  function route(port, place) {
    token++;
    pics.classList.add("off");
    map.classList.add("live");
    view.setAttribute("aria-label", t("map", { p: port === "other" ? place || t("p.other") : t(`p.${port}`) }));
    pins[0].textContent = t("vizag");
    pins[1].textContent = port === "other" ? "" : t(`p.${port}`);
    if (trip.port === port) return draw();
    const L = port === "other" ? [] : [FROM, ...ROUTES[port], PORTS[port].at].map(flat);
    trip = { port, L };
    // round corners: every bend is a gentle curve
    const f = (/** @type {number[]} */ p) => `${p[0].toFixed(2)} ${p[1].toFixed(2)}`, mid = (/** @type {number[]} */ a, /** @type {number[]} */ b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
    const d = L.length ? `M${f(L[0])}${L.slice(1, -1).map((p, i) => `${i ? "" : `L${f(mid(L[0], p))}`}Q${f(p)} ${f(mid(p, L[i + 2]))}`).join("")}L${f(L[L.length - 1])}` : "";
    way.setAttribute("d", d);
    sent.setAttribute("d", d);
    const xs = L.map((p) => p[0]), ys = L.map((p) => p[1]), to = L.length ? [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2, Math.max(60, (Math.max(...xs) - Math.min(...xs)) * 1.36), Math.max(40, (Math.max(...ys) - Math.min(...ys)) * 1.34)] : [560, 470, 620, 300];
    cancelAnimationFrame(raf);
    const from = box, t0 = performance.now();
    if (calm()) {
      box = to;
      sail = 1;
      return draw();
    }
    const step = (/** @type {number} */ ms) => {
      const p = Math.min(1, (ms - t0) / 900), e = 1 - (1 - p) ** 3, q = Math.min(1, Math.max(0, (ms - t0 - 500) / 2600));
      box = to.map((v, i) => from[i] + (v - from[i]) * e);
      sail = q < 0.5 ? 2 * q * q : 1 - 2 * (1 - q) ** 2;
      draw();
      if (p < 1 || q < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }
  new ResizeObserver(() => map.classList.contains("live") && draw()).observe(map);
  /** @type {{part:string, o:import("../domain/rice.js").Order}|null} */
  let last = null;
  phone.addEventListener("change", () => last && set(last.part, last.o));
  /** @param {string} part @param {import("../domain/rice.js").Order} o */
  function set(part, o) {
    last = { part, o };
    root.dataset.part = part;
    if (part === "port") return route(o.port, o.place);
    if (part === "boxes") return show(`yard-${o.boxes}`, "goods");
    if (part === "bag" || part === "brand") return show("goods-sacks", "goods", (box) => print(box, o, phone.matches ? "p" : "d"));
    return show(`rice-${o.kind}-${o.made}-${o.broken}`, "heap");
  }
  return { set, lay, fetch: (/** @type {string} */ n) => { new Image().src = src(n); }, ink: print.ink };
}
