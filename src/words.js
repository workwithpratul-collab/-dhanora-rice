import words from "./data/words.json";
import { LOCALE } from "./domain/rice.js";
/** @typedef {keyof typeof LOCALE} Lang */
export const lang = /** @type {Lang} */ (document.documentElement.lang in LOCALE ? document.documentElement.lang : "en");
/** @param {string} k @param {Record<string, string|number>} [g] */
export function t(k, g = {}) {
  const w = /** @type {Record<string, Record<Lang, string>>} */ (words)[k];
  return (w?.[lang] ?? k).replace(/\{(\w+)\}/g, (m, q) => String(g[q] ?? m));
}
const nf = new Intl.NumberFormat(lang === "hi" ? "en-IN" : LOCALE[lang]), pr = new Intl.PluralRules(lang);
export const num = (/** @type {number} */ n) => nf.format(n);
/** Containers, in the plural each language needs. */
export const boxes = (/** @type {number} */ n) => t(n === 1 ? "box.one" : `box.${pr.select(n) === "one" ? "other" : pr.select(n)}`, { n });
