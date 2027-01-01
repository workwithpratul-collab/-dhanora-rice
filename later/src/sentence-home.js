import { BAGS, BROKEN, KINDS, LIMITS, MADE, MAX_BOXES, MAX_NAME, PORTS, EVERY, START, TONNES, bagsIn, check, clean, distance, extra, guide, pack, tonnes, unpack } from "./domain/rice.js";
import { $, $$, el, get, put } from "./ui/dom.js";
import { menu } from "./ui/menu.js";
import { calm, makeStage } from "./ui/stage.js";
import { boxes, lang, num, t } from "./words.js";

const PARTS = ["boxes", "rice", "broken", "bag", "brand", "port"];
const need = (/** @type {string} */ s) => /** @type {any} */ ($(s));
menu(() => pack(o));
let o = location.hash.length > 5 ? unpack(location.hash.slice(1)) : unpack(pack({ ...START, ...JSON.parse(get("dhanora.sentence") ?? "{}") }));
let open = "", seen = "rice";
const stage = makeStage(need("#stage"), document.body.dataset.up ?? "./", () => need(".say").offsetTop + need(".say").offsetHeight + 14), hero = need("#hero"), panel = need("#panel"), slots = /** @type {Record<string, HTMLElement>} */ (Object.fromEntries($$("[data-part]", need("#line")).map((b) => [b.dataset.part, b])));

/** What each gold part of the sentence says. */
const says = () => ({ boxes: boxes(o.boxes), rice: t(`s.${o.made}.${o.kind}`), broken: t("s.broken", { n: o.broken }), bag: t(`s.bag.${o.bag}`), brand: o.brand.trim() || t("s.brand"), port: o.port === "other" ? o.place.trim() || t("s.other") : t(`p.${o.port}`) });
function write() {
  for (const [k, v] of Object.entries(says())) slots[k].textContent = v;
  need("#sum").textContent = t("sum", { t: num(tonnes(o.boxes)), n: num(bagsIn(o.bag, o.boxes)), p: num(guide(o).tonne) });
  stage.lay();
  put("dhanora.sentence", JSON.stringify({ ...o, sample: false }));
}
/** Every change goes through here. @param {Partial<typeof o>} x @param {string} part */
function change(x, part) {
  o = { ...o, ...x };
  write();
  stage.set((seen = part), o);
}
/** A row of choices. @param {string} key @param {(string|number)[]} L @param {(v:any)=>[string,string]} say @param {string} part @param {string} [title] */
function pick(key, L, say, part, title) {
  const now = () => /** @type {any} */ (o)[key];
  const G = L.map((v) => {
    const [a, b] = say(v), i = /** @type {HTMLInputElement} */ (el("input", { type: "radio", name: key, value: v, checked: String(now()) === String(v) }));
    i.addEventListener("change", () => {
      change({ [key]: typeof v === "number" ? v : i.value }, part);
      if (key === "port") panel.querySelector(".place")?.toggleAttribute("hidden", v !== "other"), about();
    });
    return el("label", { class: "opt" }, i, el("span", {}, el("b", {}, a), el("small", {}, b)));
  });
  return el("fieldset", { class: `opts n${L.length}` }, el("legend", title ? {} : { class: "hide" }, title ?? t(`pan.${part}`)), el("div", { class: "row" }, ...G));
}
function about() {
  const p = $(".about", panel);
  if (p) p.textContent = o.port === "other" ? t("route.o") : t("route", { k: num(distance(o.port)), d: extra(o).map((a) => t(`a.${a.id}`)).join(", ") });
}
/** @type {Record<string, () => Node[]>} */
const inside = {
  boxes() {
    const out = el("output", {}, num(o.boxes)), r = /** @type {HTMLInputElement} */ (el("input", { type: "range", min: 1, max: MAX_BOXES, value: o.boxes, "aria-label": t("pan.boxes") }));
    const set = (/** @type {number} */ n) => {
      const b = Math.min(MAX_BOXES, Math.max(1, n));
      out.textContent = num(b);
      r.value = String(b);
      less.disabled = b === 1;
      more.disabled = b === MAX_BOXES;
      change({ boxes: b }, "boxes");
      for (const n of [b - 1, b + 1]) if (n > 0 && n <= MAX_BOXES) stage.fetch(`yard-${n}`);
    };
    const less = el("button", { type: "button", "aria-label": t("less"), disabled: o.boxes === 1 }, "−"), more = el("button", { type: "button", "aria-label": t("more"), disabled: o.boxes === MAX_BOXES }, "+");
    less.addEventListener("click", () => set(o.boxes - 1));
    more.addEventListener("click", () => set(o.boxes + 1));
    r.addEventListener("input", () => set(Number(r.value)));
    return [el("div", { class: "count" }, less, out, more, r), el("p", { class: "note" }, t("box.note", { t: TONNES }))];
  },
  rice: () => [el("div", { class: "two" }, pick("made", Object.keys(MADE), (v) => [t(`m.${v}`), t(`m.${v}.t`)], "rice", t("g.made")), pick("kind", Object.keys(KINDS), (v) => [t(`k.${v}`), t(`k.${v}.t`, { n: num(KINDS[/** @type {"ir64"} */ (v)].mm) })], "rice", t("g.kind")))],
  broken: () => [pick("broken", BROKEN, (v) => [`${v}%`, t(`r.${v}`)], "broken")],
  bag: () => [pick("bag", Object.keys(BAGS).map(Number).toSorted((a, b) => b - a), (v) => [t("kg", { n: v }), t(`b.${v}`)], "bag")],
  brand() {
    const i = /** @type {HTMLInputElement} */ (el("input", { id: "brand", maxLength: MAX_NAME, value: o.brand, autocomplete: "off", spellcheck: false, placeholder: t("s.brand"), dir: "auto" }));
    i.addEventListener("input", () => change({ brand: clean(i.value, MAX_NAME).toUpperCase() }, "brand"));
    i.addEventListener("keydown", (e) => e.key === "Enter" && next("brand"));
    return [el("div", { class: "fld" }, el("label", { for: "brand" }, t("brand.l")), i), el("p", { class: "note" }, t("brand.t"))];
  },
  port() {
    const i = /** @type {HTMLInputElement} */ (el("input", { id: "place", maxLength: 40, value: o.place, autocomplete: "off", dir: "auto" }));
    i.addEventListener("input", () => change({ place: clean(i.value, 40) }, "port"));
    return [pick("port", [...Object.keys(PORTS), "other"], (v) => [t(`p.${v}`), t(`c.${v}`)], "port"), el("div", { class: "fld place", hidden: o.port !== "other" }, el("label", { for: "place" }, t("place")), i), el("p", { class: "note about" })];
  },
};
/** @param {string} part */
function show(part) {
  open = part;
  hero.classList.toggle("open", !!part);
  panel.hidden = !part;
  for (const k of PARTS) slots[k].setAttribute("aria-expanded", String(k === part));
  if (!part) return fit();
  const n = PARTS[PARTS.indexOf(part) + 1], shut = el("button", { type: "button", class: "x", "aria-label": t("close") }), on = el("button", { type: "button", class: "on" }, n ? t("next", { w: t(`nx.${n}`) }) : t("go"));
  shut.addEventListener("click", () => away());
  on.addEventListener("click", () => next(part));
  panel.setAttribute("aria-label", t(`pan.${part}`));
  panel.replaceChildren(el("h2", {}, t(`pan.${part}`)), shut, el("div", { class: "in" }, ...inside[part]()), on);
  about();
  stage.set((seen = part), o);
  fit();
}
/** The picture moves up so that it is never behind the choices. */
const fit = () => {
  hero.style.setProperty("--up", open ? `${panel.offsetHeight}px` : "0px");
  stage.lay();
};
new ResizeObserver(fit).observe(panel);
function away() {
  const b = slots[open];
  show("");
  b?.focus();
}
/** @param {string} part */
function next(part) {
  const n = PARTS[PARTS.indexOf(part) + 1];
  if (!n) {
    show("");
    return sheet();
  }
  show(n);
  focus();
}
const focus = () => /** @type {HTMLElement|null} */ (panel.querySelector("input:checked, input:not([type=radio]), output + button"))?.focus({ preventScroll: true });
for (const k of PARTS)
  slots[k].addEventListener("click", () => {
    if (open === k) return away();
    show(k);
    if (matchMedia("(hover: hover)").matches || k === "brand") focus();
    hero.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  });
addEventListener("keydown", (e) => e.key === "Escape" && open && !dlg.open && away());

// the order on one page
const dlg = /** @type {HTMLDialogElement} */ (need("#sheet")), form = /** @type {HTMLFormElement} */ (need("#ask"));
function sheet() {
  const g = guide(o), L = LIMITS;
  /** @type {[string,string][]} */
  const R = [
    ["q.rice", `${t(`k.${o.kind}`)}, ${t(`m.${o.made}`)}`],
    ["q.broken", o.broken === 100 ? t("q.only") : t("q.most", { n: o.broken })],
    ["q.limits", t("q.limits.t", { m: L.moisture, f: num(L.foreign), d: L.damaged, c: num(L.colour) })],
    ["q.sack", `${num(bagsIn(o.bag, o.boxes))} × ${t("kg", { n: o.bag })}, ${t(`b.${o.bag}`)}`],
    ["q.print", o.brand.trim() || t("q.nobrand")],
    ["q.load", t("q.load.t", { b: boxes(o.boxes), t: num(tonnes(o.boxes)) })],
    ["q.port", o.port === "other" ? o.place.trim() || t("s.other") : `${t(`p.${o.port}`)}, ${t(`c.${o.port}`)}`],
    ["q.price", t("q.price.t", { p: num(g.tonne), a: num(g.all) })],
  ];
  need("#lines").replaceChildren(...R.map(([k, v]) => el("div", {}, el("dt", {}, t(k)), el("dd", {}, v))));
  need("#mark").replaceChildren(stage.ink(o.brand.trim() || t("s.brand"), o.bag));
  need("#mark").className = `mark ${BAGS[/** @type {50} */ (o.bag)].cloth}`;
  need("#docs").replaceChildren(...EVERY.map((a) => el("li", {}, t(`a.${a}`))), ...extra(o).map((a) => el("li", { class: "extra" }, `${t(`a.${a.id}`)} (${t(`by.${a.by}`)})`)));
  /** @type {HTMLInputElement} */ (form.querySelector(`[value="${o.basis}"]`)).checked = true;
  need("#sent").hidden = true;
  form.hidden = false;
  if (dlg.open) return;
  dlg.showModal();
  dlg.scrollTop = 0;
  need("#qh").focus({ preventScroll: true });
}
need("#go").addEventListener("click", () => {
  show("");
  sheet();
});
need("#shut").addEventListener("click", () => dlg.close());
dlg.addEventListener("click", (e) => e.target === dlg && dlg.close());
dlg.addEventListener("close", () => need("#go").focus({ preventScroll: true }));
form.addEventListener("change", () => {
  o = { ...o, basis: String(new FormData(form).get("basis")), sample: need("#sample").checked };
  write();
});
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const f = { who: need("#who").value, reach: need("#reach").value }, bad = check(f);
  for (const k of ["who", "reach"]) {
    need(`#${k}`).setAttribute("aria-invalid", String(!!bad[k]));
    need(`#e${k}`).textContent = bad[k] ? t(`q.e.${k}`) : "";
  }
  if (bad.who || bad.reach) return need(bad.who ? "#who" : "#reach").focus();
  // a real mill sends the order from here, see docs/HANDOVER.md
  put("dhanora.leads", JSON.stringify([{ id: `m${Date.now()}`, ...f, order: o, at: Date.now(), state: "new" }, ...JSON.parse(get("dhanora.leads") ?? "[]")].slice(0, 20)));
  form.hidden = true;
  const s = need("#sent");
  s.querySelector("h3").textContent = t("q.sent", { w: f.who.trim() });
  s.hidden = false;
  s.focus();
});
need("#pdf").addEventListener("click", () => print());
need("#link").addEventListener("click", async (/** @type {Event} */ e) => {
  const b = /** @type {HTMLElement} */ (e.currentTarget), url = `${location.href.split("#")[0]}#${pack(o)}`, w = b.textContent ?? "";
  try {
    await navigator.clipboard.writeText(url);
    b.textContent = b.dataset.done ?? "";
    setTimeout(() => (b.textContent = w), 2500);
  } catch {
    location.hash = pack(o); // the address bar then holds the link
  }
});
addEventListener("hashchange", () => {
  if (location.hash.length < 6 || location.hash === "#main") return;
  o = unpack(location.hash.slice(1));
  show("");
  write();
  stage.set(seen, o);
});
// a phone keyboard takes half the screen: the page shrinks to what is left, so the sacks stay in view
visualViewport?.addEventListener("resize", () => {
  const v = /** @type {VisualViewport} */ (visualViewport), up = open && innerHeight - v.height > 120;
  hero.style.setProperty("--h", up ? `${v.height}px` : "");
  hero.classList.toggle("typing", !!up);
  if (up) hero.scrollIntoView({ block: "start" });
});
document.documentElement.classList.add("js");
write();
if (pack(o) !== pack(START) || lang) stage.set("rice", o);
if ("requestIdleCallback" in window) requestIdleCallback(() => (stage.fetch(`yard-${o.boxes}`), stage.fetch("goods-sacks")));
