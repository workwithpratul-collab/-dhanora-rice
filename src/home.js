import { LIMITS, MAX_BOXES, PORTS, START, TONNES, bagsIn, check, papers, tonnes } from "./domain/rice.js";
import { calm } from "./stage/gl.js";
import { makeLoad, makeSack, makeShip } from "./stage/plates.js";
import { makeTray } from "./stage/tray.js";
import { $, $$, el, get, put } from "./ui/dom.js";
import { menu } from "./ui/menu.js";
import { ruler } from "./ui/ruler.js";
import { num, t } from "./words.js";

menu();
const up = document.body.dataset.up ?? "./", tall = matchMedia("(max-aspect-ratio: 4/5)").matches, k = tall ? "p" : "d";
/** @type {import("./domain/rice.js").Order} */
const order = { ...START };
try {
  Object.assign(order, JSON.parse(get("dhanora.order") ?? "{}"));
} catch {
  // An old or broken note: start fresh.
}
const say = (/** @type {string} */ id, /** @type {string} */ s) => { const e = $(id); if (e) e.textContent = s; };
const scenes = $$(".scene").sort((a, b) => Number(a.dataset.scene) - Number(b.dataset.scene));
const canvas = (/** @type {number} */ i) => { const c = el("canvas"); scenes[i].append(c); return c; };

/* ---------- the four pictures that answer back, and the film that opens */
const tray = makeTray(canvas(1), `${up}grain/`), sack = makeSack(canvas(2), `${up}load/`), load = makeLoad(canvas(3), `${up}load/`, k), ship = makeShip(canvas(4), `${up}load/`, k, tall ? 0.668 : 0.778);
if (!tray || !sack || !load || !ship) document.documentElement.classList.add("flat");
const film = /** @type {HTMLVideoElement} */ (el("video", { muted: true, playsInline: true, preload: "auto", tabIndex: -1 }));
film.setAttribute("muted", "");
film.setAttribute("playsinline", "");
film.src = `${up}grain/pour-${k}.mp4`;
scenes[0].append(film);
async function pour() {
  const done = () => document.body.classList.add("poured");
  film.addEventListener("ended", done, { once: true });
  film.addEventListener("timeupdate", () => film.currentTime > 1.55 && document.body.classList.add("clear"));
  if (calm()) {
    film.addEventListener("loadedmetadata", () => { film.currentTime = film.duration - 0.05; done(); }, { once: true });
    film.load();
    return;
  }
  // One quiet moment with a single grain before the rest arrive.
  await new Promise((r) => setTimeout(r, 1500));
  film.addEventListener("playing", () => scenes[0].classList.add("live"), { once: true });
  try {
    await film.play();
  } catch {
    scenes[0].classList.add("live");
    done();
  }
  setTimeout(done, 5200);
}
if (calm()) scenes[0].classList.add("live");
pour();

/* ---------- what is chosen */
const kg = () => order.bag;
function tell() {
  for (const what of /** @type {const} */ (["kind", "made", "broken", "bag", "basis"])) for (const b of $$(`button[data-${what}]`)) b.setAttribute("aria-pressed", String(b.dataset[what] === String(order[what])));
  const n = bagsIn(kg()), all = { b: order.boxes, t: num(tonnes(order.boxes)), n: num(bagsIn(kg(), order.boxes)) };
  say("#h2c", t("c.h", { n: num(n) }));
  say("#loadp", t("c.p", { t: TONNES }));
  say("#boxes", String(order.boxes));
  say("#all", t(order.boxes === 1 ? "c.one" : "c.all", all));
  const lines = $("#lines"), row = (/** @type {string} */ a, /** @type {string} */ b) => el("div", {}, el("dt", {}, t(a)), el("dd", {}, b));
  lines?.replaceChildren(
    row("q.rice", `${t(`k.${order.kind}`)}, ${t(`m.${order.made}`)}`),
    row("q.limits", t("q.limits.t", { b: order.broken, m: LIMITS.moisture, f: LIMITS.foreign, d: LIMITS.damaged, c: LIMITS.colour })),
    row("q.sack", `${t("kg", { n: order.bag })}, ${order.brand.trim() || t("q.nobrand")}`),
    row("q.load", t(order.boxes === 1 ? "c.one" : "c.all", all)),
    row("q.port", t(`o.${order.port}`)),
    row("q.price", t("q.price.t", { i: t(`i.${order.basis}`) })),
  );
  $("#docs")?.replaceChildren(...papers(order).map((p) => el("li", { class: /** @type {string[]} */ (PORTS[order.port].add).includes(p) ? "extra" : "" }, t(`a.${p}`))));
  put("dhanora.order", JSON.stringify(order));
}
const print = () => sack?.print((order.brand.trim() || t("b.yours")).toUpperCase(), [t("b.non"), t("b.net", { n: order.bag }), t("b.made")], order.bag === 50);
/** @param {string} what @param {string} v */
function choose(what, v) {
  /** @type {any} */ (order)[what] = ["broken", "bag"].includes(what) ? Number(v) : v;
  tell();
  if (what === "kind" || what === "made") tray?.rice(order.kind, order.made);
  if (what === "broken") spread();
  if (what === "bag") {
    print();
    sack?.set(order.bag);
    load?.kind(order.bag);
    full = false;
  }
}
for (const what of ["kind", "made", "broken", "bag", "basis"]) for (const b of $$(`button[data-${what}]`)) b.addEventListener("click", () => choose(what, b.dataset[what] ?? ""));
const brand = /** @type {HTMLInputElement} */ ($("#brand"));
brand.value = order.brand;
let typing = 0;
brand.addEventListener("input", () => {
  order.brand = brand.value.replace(/\s+/g, " ").slice(0, 22);
  clearTimeout(typing);
  typing = window.setTimeout(print, 60);
  tell();
});
const port = /** @type {HTMLSelectElement} */ ($("#port"));
port.value = order.port;
port.addEventListener("change", () => choose("port", port.value));
const box = (/** @type {number} */ d) => () => {
  order.boxes = Math.max(1, Math.min(MAX_BOXES, order.boxes + d));
  ship?.boxes(order.boxes);
  tell();
};
$("#less")?.addEventListener("click", box(-1));
$("#more")?.addEventListener("click", box(1));

/* ---------- the tray */
const field = /** @type {HTMLElement} */ ($("#field")), countBtn = /** @type {HTMLButtonElement} */ ($("#count"));
let poured = 0, counting = 0, made = { pieces: 0, grams: 0 };
/** The space between the words and the buttons, measured on the tray and not on the page. */
function space() {
  const s = /** @type {HTMLElement} */ ($("#tray")).getBoundingClientRect(), r = field.getBoundingClientRect(), pad = tall ? 14 : 30;
  return { x: r.x + pad, y: r.y - s.y + pad * 0.4, width: r.width - pad * 2, height: Math.max(80, r.height - pad * 0.8) };
}
function spread() {
  counting++;
  countBtn.textContent = countBtn.dataset.count ?? "";
  countBtn.dataset.now = "";
  say("#out", t("s.rule"));
  if (tray) made = tray.pour(order.broken, space());
  poured = order.broken;
}
countBtn.addEventListener("click", async () => {
  if (countBtn.dataset.now) return spread();
  if (!tray) return;
  const me = ++counting, ms = tray.count(), t0 = performance.now(), words = (/** @type {number} */ n) => t("s.out", { n, g: ((made.grams * n) / made.pieces).toFixed(2), p: Math.round(((made.grams * n) / made.pieces) * 10) });
  countBtn.dataset.now = "1";
  countBtn.textContent = countBtn.dataset.again ?? "";
  const out = $("#out");
  out?.setAttribute("aria-live", "off");
  while (me === counting) {
    const q = ms ? Math.min(1, (performance.now() - t0) / ms) : 1;
    if (q >= 1) out?.setAttribute("aria-live", "polite");
    say("#out", words(Math.round(made.pieces * q)));
    if (q >= 1) break;
    await new Promise((r) => setTimeout(r, 40));
  }
});
addEventListener("pointermove", (e) => e.pointerType === "mouse" && tray?.lamp((e.clientX / innerWidth) * 2 - 1, (e.clientY / innerHeight) * 2 - 1), { passive: true });

/* ---------- pulling back, from one grain to a ship */
/** Metres across the screen in each picture. */
const WIDE = tall ? [0.0118, 0.2, 0.62, 6.6, 88] : [0.0132, 0.34, 1.35, 8.2, 186];
const PULL = 4.2;
const steps = $$(".step"), scale = ruler(/** @type {HTMLElement} */ ($("#ruler")));
const show = [() => {}, (/** @type {boolean} */ on) => tray?.lp.show(on), (/** @type {boolean} */ on) => sack?.lp.show(on), (/** @type {boolean} */ on) => load?.lp.show(on), (/** @type {boolean} */ on) => ship?.lp.show(on)];
let raf = 0, full = false, seen = -1;
const smooth = (/** @type {number} */ a, /** @type {number} */ b, /** @type {number} */ x) => { const q = Math.max(0, Math.min(1, (x - a) / (b - a))); return q * q * (3 - 2 * q); };
function look() {
  raf = 0;
  const H = innerHeight;
  let at = 0, q = 0;
  steps.forEach((s, i) => {
    if (i === steps.length - 1) return;
    const a = s.getBoundingClientRect().bottom, b = steps[i + 1].getBoundingClientRect().top; // from "all of this read" to "the next begins"
    const k = Math.max(0, Math.min(1, (H * 0.92 - a) / Math.max(1, b - a - H * 0.12)));
    if (k > 0) { at = i; q = k; }
    if (k >= 1) { at = i + 1; q = 0; }
  });
  const e = smooth(0, 1, q);
  scenes.forEach((s, i) => {
    const on = i === at || (i === at + 1 && q > 0);
    s.style.visibility = on ? "visible" : "hidden";
    show[i](on);
    if (!on) return;
    const small = i === at;
    const z = calm() ? 1 : small ? PULL ** -e : PULL ** (1 - e);
    s.style.transform = z === 1 ? "" : `scale(${z.toFixed(4)})`;
    s.style.opacity = small ? String(1 - smooth(0.42, 0.86, q)) : "1";
    s.style.setProperty("--round", small && q > 0 ? String(1 - smooth(0, 0.5, q)) : "1");
    s.style.zIndex = String(10 - i);
    s.classList.toggle("going", small && q > 0);
  });
  scale.set(WIDE[at] * (at < 4 ? (WIDE[at + 1] / WIDE[at]) ** e : 1), q === 0);
  const now = q > 0.6 ? at + 1 : at;
  if (now !== seen) {
    seen = now;
    if (now === 1 && poured !== order.broken) spread();
    
  }
  if (at === 3 && q === 0 && !full) stack();
  document.body.classList.toggle("light", (/** @type {HTMLElement} */ ($("#order")).getBoundingClientRect().top) < 60);
}
async function stack() {
  full = true;
  const n = bagsIn(kg()), t0 = performance.now(), ms = calm() ? 0 : 3400, me = kg();
  load?.fill(ms || 1);
  for (;;) {
    const q = ms ? Math.min(1, (performance.now() - t0) / ms) : 1;
    say("#tally", t("c.count", { n: num(Math.round(n * q)), t: Math.round(TONNES * q) }));
    if (q >= 1 || me !== kg()) break;
    await new Promise((r) => setTimeout(r, 40));
  }
}
/** Fits each picture to this screen. */
function frame() {
  const a = innerWidth / innerHeight;
  if (sack) {
    // the sack stands between the words and the buttons
    Object.assign(sack.fit, { ratio: 1, top: 1, h: a < 0.8 ? Math.max(1, 0.9 / a) : 1.06, y: a < 0.8 ? 0.6 : 0.52, fade: a < 0.8 ? [0.9, 1.12] : [0.96, 1.2], side: a < 0.8 ? [0.62, 0.8] : [0.45, 0.74], x: a < 0.8 ? 0.5 : 0.3 });
    if (a < 0.8) sack.fit.y = 0.5 + (sack.fit.h - 1) * 0.06;
  }
  if (load) {
    // the container stands under the headline and over the buttons, whole on every screen
    const r = tall ? 1080 / 1620 : 16 / 9, h = Math.max(tall ? 1 : 1.42, (r / a) * (tall ? 1 : 1.12));
    Object.assign(load.fit, { ratio: r, h, y: tall ? 0.5 + (h - 1) * 0.02 : 0.497, fade: [0.96, 1.15], x: tall ? 0.5 : 1 - (h * a) / r / 2 });
  }
  if (ship) {
    const r = tall ? 1080 / 2200 : 16 / 9;
    Object.assign(ship.fit, { ratio: r, h: a > r ? r / a : 1, y: a > r ? 1 - r / a / 2 - (1 - r / a) * 0.35 : 0.5 });
  }
}
addEventListener("scroll", () => { if (!raf) raf = requestAnimationFrame(look); }, { passive: true });
let width = innerWidth;
addEventListener("resize", () => {
  frame();
  look();
  if (innerWidth !== width && poured) spread(); // a phone's address bar must not spill the rice again
  width = innerWidth;
});

/* ---------- sending it */
const form = /** @type {HTMLFormElement} */ ($("#ask"));
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const f = new FormData(form), v = { who: String(f.get("who")), reach: String(f.get("reach")) }, bad = check(v);
  for (const id of ["who", "reach"]) {
    say(`#e${id}`, bad[id] ? t(`q.e.${id}`) : "");
    const i = $(`#${id}`);
    if (bad[id]) {
      i?.setAttribute("aria-invalid", "true");
      i?.setAttribute("aria-describedby", `e${id}`);
    } else i?.removeAttribute("aria-invalid");
  }
  if (Object.keys(bad).length) return void $(bad.who ? "#who" : "#reach")?.focus();
  const list = JSON.parse(get("dhanora.leads") ?? "[]");
  list.push({ id: `l${Date.now()}`, who: v.who.trim(), reach: v.reach.trim(), order: { ...order, brand: order.brand.trim(), sample: f.has("sample") }, at: Date.now(), state: "new" });
  put("dhanora.leads", JSON.stringify(list.slice(-40)));
  const sent = /** @type {HTMLElement} */ ($("#sent"));
  say("#sent h3", t("q.sent", { w: v.who.trim() }));
  say("#sent p", t("q.sent.t", { l: t(order.boxes === 1 ? "c.one" : "c.all", { b: order.boxes, t: num(tonnes(order.boxes)), n: num(bagsIn(kg(), order.boxes)) }), o: t(`o.${order.port}`) }));
  form.hidden = true;
  sent.hidden = false;
  sent.focus({ preventScroll: true });
});

/* ---------- start */
tell();
frame();
const flat = () => document.documentElement.classList.add("flat");
const soon = (/** @type {Element} */ e, /** @type {() => Promise<unknown>|undefined} */ go) => {
  const o = new IntersectionObserver((x) => { if (x.some((y) => y.isIntersecting)) { o.disconnect(); go()?.catch(flat); } }, { rootMargin: "160% 0px" });
  o.observe(e);
};
if (tray && sack && load && ship) {
  tray.rice(order.kind, order.made);
  load.kind(order.bag);
  tray.start().then(() => { scenes[1].classList.add("live"); look(); }).catch(flat);
  soon(steps[2], async () => {
    await document.fonts.load("700 100px Khand", "Aअ");
    print();
    const p = sack.set(order.bag);
    scenes[2].classList.add("live");
    look();
    await p;
  });
  soon(steps[3], async () => { await load.start(); scenes[3].classList.add("live"); look(); });
  soon(steps[4], async () => { await ship.start(); ship.boxes(order.boxes); scenes[4].classList.add("live"); look(); });
}
look();
