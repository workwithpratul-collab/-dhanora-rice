// Facts and rules about an order. No page access, always tested. Guide prices are samples for a concept.
export const LANGS = /** @type {const} */ (["en", "hi", "fr", "ar"]);
export const KINDS = { ir64: { mm: 6.2, add: 0 }, swarna: { mm: 5.4, add: -14 }, sona: { mm: 5.2, add: 165 } };
export const MADE = { parboiled: { add: -3 }, raw: { add: 0 } };
export const BROKEN = [5, 15, 25, 100];
export const BAGS = { 50: { cloth: "jute", add: 14 }, 25: { cloth: "poly", add: 0 }, 5: { cloth: "poly", add: 26 } };
export const TONNES = 26; // what one 20 ft container of rice can weigh
export const MAX_BOXES = 20;
export const MAX_NAME = 18;
/** What a tonne of white long grain costs on the ship, by share of broken. Around the published 5% prices of December 2026. */
const BASE = /** @type {Record<number, number>} */ ({ 5: 404, 15: 393, 25: 384, 100: 291 });
/** Papers. `by` says who arranges it. */
export const EVERY = ["invoice", "packing", "lading", "origin", "phyto", "weight"];
export const OURS = ["iec", "rcmc", "rcac"];
/** @type {Record<string, {at:[number,number], zone:string, add:{id:string, by:"we"|"you"}[]}>} */
export const PORTS = {
  cotonou: { at: [2.43, 6.35], zone: "Africa/Porto-Novo", add: [{ id: "besc", by: "we" }, { id: "permit", by: "you" }] },
  mombasa: { at: [39.67, -4.05], zone: "Africa/Nairobi", add: [{ id: "coc", by: "we" }] },
  jebelali: { at: [55.03, 25.01], zone: "Asia/Dubai", add: [{ id: "health", by: "we" }] },
  jeddah: { at: [39.17, 21.48], zone: "Asia/Riyadh", add: [{ id: "sfda", by: "we" }] },
  rotterdam: { at: [4.05, 51.95], zone: "Europe/Amsterdam", add: [{ id: "eic", by: "we" }] },
  houston: { at: [-94.98, 29.61], zone: "America/Chicago", add: [{ id: "mill", by: "we" }] },
};
export const FROM = /** @type {[number, number]} */ ([83.3, 17.69]); // Visakhapatnam
const LANKA = [[86, 12], [84.2, 2.6]], HORN = [...LANKA, [71, 7.2], [53.5, 13.6], [47, 11.8], [43.9, 11.9], [42.9, 13.4], [42, 15.2]], MED = [...HORN, [38.4, 20.4], [35.2, 26.5], [34.1, 27.8], [33.1, 28.8], [32.5, 29.8], [32.3, 31.2], [31.4, 33.2], [19, 34.4], [11.3, 37.6], [7, 38], [-1, 36.4], [-5.6, 35.95]];
/** One usual way by sea, drawn with bent corners. A sketch: the shipping line decides. @type {Record<string, number[][]>} */
export const ROUTES = {
  cotonou: [...LANKA, [62, -14], [48, -30], [31, -37], [17.5, -37.5], [12, -26], [4, -4]],
  mombasa: [...LANKA, [62, -1], [44, -4]],
  jebelali: [...LANKA, [75, 4], [68.5, 17.5], [61, 24], [57.4, 24.9], [56.7, 27.2], [55.3, 25.9]],
  jeddah: [...HORN, [39.4, 19.8]],
  rotterdam: [...MED, [-10.6, 35.6], [-10.8, 44.6], [-6.4, 49.6], [0.2, 50.2], [2.2, 51.6]],
  houston: [...MED, [-25, 34], [-60, 28.6], [-77.9, 27.6], [-80.2, 23.9], [-86, 25.4], [-94, 28.6]],
};
/** Kilometres along a route, over the round earth. @param {string} port */
export function distance(port) {
  const R = ROUTES[port], r = Math.PI / 180;
  // the drawn line passes half way between its corners, so that is what gets measured
  const L = [FROM, ...R.slice(1).map((p, i) => [(p[0] + R[i][0]) / 2, (p[1] + R[i][1]) / 2]), PORTS[port].at];
  let s = 0;
  for (let i = 1; i < L.length; i++) {
    const [a, b] = L[i - 1], [c, d] = L[i];
    s += 2 * 6371 * Math.asin(Math.sqrt(Math.sin(((d - b) * r) / 2) ** 2 + Math.cos(b * r) * Math.cos(d * r) * Math.sin(((c - a) * r) / 2) ** 2));
  }
  return Math.round(s / 100) * 100;
}
export const LIMITS = { moisture: 14, foreign: 0.1, damaged: 1, colour: 0.5 };
/** @typedef {{kind:string, made:string, broken:number, bag:number, brand:string, boxes:number, port:string, place:string, basis:string, sample:boolean}} Order */
/** @type {Order} */
export const START = { kind: "ir64", made: "parboiled", broken: 5, bag: 50, brand: "", boxes: 2, port: "cotonou", place: "", basis: "fob", sample: false };
export const bagsIn = (/** @type {number} */ kg, boxes = 1) => (TONNES * 1000 * boxes) / kg;
export const tonnes = (/** @type {number} */ boxes) => TONNES * boxes;
/** A sample guide: dollars a tonne on the ship, and for the whole order. @param {Order} o */
export function guide(o) {
  const a = BASE[o.broken] + (o.broken === 100 ? 0 : KINDS[/** @type {"ir64"} */ (o.kind)].add) + MADE[/** @type {"raw"} */ (o.made)].add + BAGS[/** @type {50} */ (o.bag)].add;
  return { tonne: a, all: Math.round((a * tonnes(o.boxes)) / 100) * 100 };
}
/** What this port asks for on top. @param {Order} o */
export const extra = (o) => PORTS[o.port]?.add ?? [];
/** An order as a short address, so it can be sent to a partner. Never holds a name or a number of a person. @param {Order} o */
export const pack = (o) => [o.boxes, o.kind, o.made, o.broken, o.bag, o.port, o.basis, o.brand, o.port === "other" ? o.place : ""].map((x) => encodeURIComponent(String(x)).replaceAll("~", "%7E")).join("~");
/** @param {string} s @returns {Order} */
export function unpack(s) {
  /** @type {string[]} */
  let p;
  try {
    p = s.split("~").map(decodeURIComponent);
  } catch {
    return { ...START };
  }
  const one = (/** @type {string} */ v, /** @type {object} */ L, /** @type {any} */ d) => (Object.hasOwn(L, v ?? "") ? v : d), n = Number(p[0]);
  return {
    boxes: Number.isInteger(n) && n >= 1 && n <= MAX_BOXES ? n : START.boxes,
    kind: one(p[1], KINDS, START.kind),
    made: one(p[2], MADE, START.made),
    broken: BROKEN.includes(Number(p[3])) ? Number(p[3]) : START.broken,
    bag: Number(one(p[4], BAGS, START.bag)),
    port: one(p[5], { ...PORTS, other: 1 }, START.port),
    basis: p[6] === "cif" ? "cif" : "fob",
    brand: clean(p[7] ?? "", MAX_NAME),
    place: clean(p[8] ?? "", 40),
    sample: false,
  };
}
/** Only what can be printed. @param {string} s @param {number} n */
export const clean = (s, n) => s.replace(/[\p{C}<>]/gu, "").replace(/\s+/g, " ").trimStart().slice(0, n);
/** The time where the buyer is, and whether it is polite to ring. @param {string} port @param {Date} at @param {string} lang */
export function there(port, at, lang) {
  if (!PORTS[port]) return null;
  const o = /** @type {const} */ ({ timeZone: PORTS[port].zone });
  const h = Number(new Intl.DateTimeFormat("en-GB", { ...o, hour: "2-digit", hourCycle: "h23" }).format(at));
  const d = new Intl.DateTimeFormat("en-US", { ...o, weekday: "short" }).format(at);
  return { clock: new Intl.DateTimeFormat(LOCALE[/** @type {"en"} */ (lang)], { ...o, hour: "2-digit", minute: "2-digit" }).format(at), open: h >= 9 && h < 18 && d !== "Sun" };
}
export const LOCALE = { en: "en-GB", hi: "hi-IN", fr: "fr-FR", ar: "ar-SA-u-ca-gregory-nu-latn" };
/** @param {{who:string, reach:string}} f */
export function check(f) {
  /** @type {Record<string, true>} */
  const e = {};
  if (f.who.trim().length < 2) e.who = true;
  const mail = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.reach.trim()), digits = f.reach.replace(/\D/g, "").length;
  if (!mail && !(digits >= 8 && digits <= 15 && !/[a-z]/i.test(f.reach))) e.reach = true;
  return e;
}
/** @typedef {{id:string, who:string, reach:string, order:Order, at:number, state:"new"|"quoted"|"sample"|"won"|"lost"}} Lead */
/** Biggest first among those nobody has answered. @param {Lead[]} L */
export const order = (L) => L.toSorted((a, b) => +(b.state === "new") - +(a.state === "new") || b.order.boxes - a.order.boxes || a.at - b.at);
/** @param {Lead[]} L */
export const waiting = (L) => L.filter((l) => l.state === "new").reduce((s, l) => s + tonnes(l.order.boxes), 0);
/** @param {number} now @returns {Lead[]} */
export function samples(now) {
  const H = 3600e3, o = (/** @type {Partial<Order>} */ x) => ({ ...START, ...x });
  return [
    { id: "s0", who: "Sample buyer A", reach: "buyer-a@example.com", order: o({ boxes: 12, basis: "cif" }), at: now - 5 * H, state: "new" },
    { id: "s1", who: "Sample buyer B", reach: "buyer-b@example.com", order: o({ kind: "sona", made: "raw", bag: 25, brand: "SAMPLE PEARL", boxes: 4, port: "jebelali" }), at: now - 21 * H, state: "new" },
    { id: "s2", who: "Sample buyer C", reach: "buyer-c@example.com", order: o({ kind: "swarna", broken: 25, boxes: 6, port: "mombasa", sample: true }), at: now - 50 * H, state: "sample" },
    { id: "s3", who: "Sample buyer D", reach: "buyer-d@example.com", order: o({ made: "raw", bag: 5, brand: "SAMPLE TABLE", boxes: 2, port: "rotterdam", basis: "cif" }), at: now - 90 * H, state: "quoted" },
  ];
}
