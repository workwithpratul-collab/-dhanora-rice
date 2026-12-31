// Facts and rules about an order. No page access, always tested. Every figure is a sample for a concept.
export const KINDS = {
  ir64: { mm: 6.2, tint: [1, 1, 1] },
  swarna: { mm: 5.4, tint: [1, 0.99, 0.96] },
  sona: { mm: 5.2, tint: [1, 1, 1] },
};
export const MADE = { raw: { tint: [1, 1, 1] }, parboiled: { tint: [1, 0.9, 0.66] } };
export const BROKEN = [5, 15, 25];
export const BAGS = { 5: { outer: 25, cloth: "poly" }, 25: { outer: 25, cloth: "poly" }, 50: { outer: 50, cloth: "jute" } };
export const TONNES = 26; // what one 20 ft container of rice can weigh
export const MAX_BOXES = 20;
/** Papers every shipment needs, then what a country adds. From APEDA's page on rice exports, read on 31 December 2026. */
export const PAPERS = ["iec", "rcmc", "phyto", "rcac"];
export const PORTS = {
  cotonou: { zone: "Africa/Porto-Novo", add: [] },
  mombasa: { zone: "Africa/Nairobi", add: [] },
  jebelali: { zone: "Asia/Dubai", add: [] },
  jeddah: { zone: "Asia/Riyadh", add: ["sfda"] },
  rotterdam: { zone: "Europe/Amsterdam", add: ["eic"] },
  houston: { zone: "America/Chicago", add: ["mill"] },
};
export const LIMITS = { moisture: 14, foreign: 0.1, damaged: 1, colour: 0.5 };
/** @typedef {{kind:keyof typeof KINDS, made:keyof typeof MADE, broken:number, bag:5|25|50, brand:string, boxes:number, port:keyof typeof PORTS, basis:"fob"|"cif", sample:boolean}} Order */
/** @type {Order} */
export const START = { kind: "ir64", made: "raw", broken: 5, bag: 50, brand: "", boxes: 1, port: "cotonou", basis: "fob", sample: false };
export const bagsIn = (/** @type {5|25|50} */ kg, boxes = 1) => (TONNES * 1000 * boxes) / kg;
export const tonnes = (/** @type {number} */ boxes) => TONNES * boxes;
/** @param {Order} o */
export const papers = (o) => [...PAPERS, ...PORTS[o.port].add];

/** Share of a whole grain left in each broken piece, in the order they sit in the picture of grains. */
export const PIECES = [0.24, 0.3, 0.36, 0.42, 0.47, 0.52, 0.57, 0.62];
export const WHOLES = 14;
export const VARIANTS = 30;
const GRAIN = 0.0205; // grams
/** A ten-gram sample with the right share of broken rice by weight. @param {number} percent @param {()=>number} rnd */
export function sample(percent, rnd = Math.random) {
  /** @type {{v:number, broken:boolean}[]} */
  const L = [];
  let g = 0;
  while (g < percent / 10 - 0.004) {
    const i = Math.floor(rnd() * (VARIANTS - WHOLES));
    L.push({ v: WHOLES + i, broken: true });
    g += PIECES[i % 8] * GRAIN;
  }
  const n = Math.round((10 - g) / GRAIN);
  for (let i = 0; i < n; i++) L.push({ v: Math.floor(rnd() * WHOLES), broken: false });
  for (let i = L.length - 1; i > 0; i--) {
    const j = Math.floor(rnd() * (i + 1));
    [L[i], L[j]] = [L[j], L[i]];
  }
  return { grains: L, pieces: L.length - n, grams: g };
}
/** The time where the buyer is, and whether it is polite to ring. @param {keyof typeof PORTS} port @param {Date} at @param {string} lang */
export function there(port, at, lang) {
  const o = /** @type {const} */ ({ timeZone: PORTS[port].zone });
  const h = Number(new Intl.DateTimeFormat("en-GB", { ...o, hour: "2-digit", hourCycle: "h23" }).format(at));
  const d = new Intl.DateTimeFormat("en-US", { ...o, weekday: "short" }).format(at);
  return { clock: new Intl.DateTimeFormat(lang === "hi" ? "hi-IN" : "en-GB", { ...o, hour: "2-digit", minute: "2-digit" }).format(at), open: h >= 9 && h < 18 && d !== "Sun" };
}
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
    { id: "s0", who: "Sample buyer A", reach: "buyer-a@example.com", order: o({ kind: "ir64", made: "parboiled", broken: 5, boxes: 12, port: "cotonou", basis: "cif" }), at: now - 5 * H, state: "new" },
    { id: "s1", who: "Sample buyer B", reach: "buyer-b@example.com", order: o({ kind: "sona", bag: 25, brand: "GULF PEARL", boxes: 4, port: "jebelali" }), at: now - 21 * H, state: "new" },
    { id: "s2", who: "Sample buyer C", reach: "buyer-c@example.com", order: o({ kind: "swarna", broken: 25, boxes: 6, port: "mombasa", sample: true }), at: now - 50 * H, state: "sample" },
    { id: "s3", who: "Sample buyer D", reach: "buyer-d@example.com", order: o({ kind: "ir64", bag: 5, brand: "HOME TABLE", boxes: 2, port: "rotterdam", basis: "cif" }), at: now - 90 * H, state: "quoted" },
  ];
}
