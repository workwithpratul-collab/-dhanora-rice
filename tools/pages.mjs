// Writes every page in four languages from the templates in pages/. English sits at the root.
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { BAGS, BROKEN, EVERY, KINDS, LANGS, LIMITS, LOCALE, OURS, PORTS, START, TONNES, bagsIn } from "../src/domain/rice.js";

const read = (/** @type {string} */ p) => readFileSync(p, "utf8");
export const NAMES = readdirSync("pages").filter((f) => f.endsWith(".html")).map((f) => f.slice(0, -5));
/** @typedef {typeof LANGS[number]} Lang */
const TONGUE = { en: "English", hi: "\u0939\u093f\u0928\u094d\u0926\u0940", fr: "Fran\u00e7ais", ar: "\u0627\u0644\u0639\u0631\u0628\u064a\u0629" };
const SOURCES = [
  ["APEDA: requirements for exporting rice", "https://apeda.gov.in/node/6866"],
  ["Hapag-Lloyd: cargo tracking note for Benin", "https://www.hapag-lloyd.com/fr/services-information/news/2019/08/benin---implementation-of-ectn-number--electronic-cargo-tracking.html"],
  ["trade.gov: Kenya import requirements", "https://trade.gov/knowledge-product/kenya-import-requirements-and-documentation"],
  ["Business Recorder: Asia rice prices, 11 December 2026", "https://www.brecorder.com/news/40453117"],
  ["S&amp;P Global, 27 April 2026: Benin’s import authorisation for rice", ""],
];
/** @param {string} name @param {Lang} lang */
function page(name, lang) {
  const W = JSON.parse(read("src/data/words.json")), nf = new Intl.NumberFormat(lang === "hi" ? "en-IN" : LOCALE[lang]);
  const t = (/** @type {string} */ k, /** @type {Record<string,any>} */ g = {}) => {
    if (!W[k]) throw new Error(`No words for ${k}`);
    return W[k][lang].replace(/\{(\w+)\}/g, (/** @type {string} */ m, /** @type {string} */ q) => g[q] ?? m);
  };
  const home = name === "home", up = (home ? "" : "../") + (lang === "en" ? "" : "../"), here = home ? "./" : "../";
  const to = (/** @type {Lang} */ l) => `${up || "./"}${l === "en" ? "" : `${l}/`}${home ? "" : `${name}/`}`;
  const slot = (/** @type {string} */ k, /** @type {string} */ v) => `<button type="button" class="slot" data-part="${k}" aria-expanded="false" aria-controls="panel">${v}</button>`;
  const says = /** @type {Record<string,string>} */ ({ boxes: t("box.two", { n: START.boxes }), rice: t(`s.${START.made}.${START.kind}`), broken: t("s.broken", { n: START.broken }), bag: t(`s.bag.${START.bag}`), brand: t("s.brand"), port: t(`p.${START.port}`) });
  const pic = (/** @type {string} */ n) => `<picture><img src="%up%art/${n}-d.webp" alt="" loading="lazy" width="1920" height="1080" /></picture>`;
  /** @type {Record<string, () => string>} */
  const lists = {
    alternates: () => LANGS.map((l) => `<link vite-ignore rel="alternate" hreflang="${l}" href="${to(l)}" />`).join("\n    "),
    langs: () => LANGS.map((l) => `<option value="${to(l)}" lang="${l}"${l === lang ? " selected" : ""}>${TONGUE[l]}</option>`).join(""),
    tongues: () => LANGS.map((l) => `<a href="${to(l)}" lang="${l}" hreflang="${l}"${l === lang ? ' aria-current="true"' : ""}>${TONGUE[l]}</a>`).join(""),
    line: () => t("say").replace(/\{(\w+)\}/g, (/** @type {string} */ _, /** @type {string} */ k) => slot(k, says[k])),
    stages: () => ["paddy", "rice-ir64-parboiled-5", "rice-ir64-raw-25", "goods-sacks", "yard-5"].map((n, i) => `<section class="band"><h2>${t(`w.${i + 1}`)}</h2><p>${t(`w.${i + 1}.t`)}</p>${pic(n)}</section>`).join("\n"),
    grades: () => `<fieldset class="opts"><legend class="hide">${t("v.see")}</legend><div class="row">${BROKEN.map((n, i) => `<label class="opt"><input type="radio" name="grade" value="${n}"${i ? "" : " checked"} /><span><b>${n}%</b><small>${t(`r.${n}`)}</small></span></label>`).join("")}</div></fieldset>`,
    limits: () => `<table><thead><tr><th scope="col">${t("v.what")}</th><th scope="col">${t("v.most")}</th><th scope="col">${t("v.how")}</th></tr></thead><tbody>${[t("v.1.m"), ...[LIMITS.moisture, LIMITS.foreign, LIMITS.damaged, LIMITS.colour].map((n) => `${nf.format(n)}%`)].map((m, i) => `<tr><th scope="row">${t(`v.${i + 1}`)}</th><td>${m}</td><td>${t(`v.${i + 1}.h`)}</td></tr>`).join("")}</tbody></table>`,
    all: () => EVERY.map((p) => `<li>${t(`a.${p}`)}</li>`).join(""),
    ours: () => OURS.map((p) => `<li>${t(`a.${p}`)}</li>`).join(""),
    more: () => Object.entries(PORTS).map(([k, p]) => `<li><b>${t(`p.${k}`)}, ${t(`c.${k}`)}</b> <span>${p.add.map((a) => `${t(`a.${a.id}`)} (${t(`by.${a.by}`)})`).join("; ")}</span></li>`).join("\n"),
    sources: () => SOURCES.map(([n, u]) => (u ? `<li><a href="${u}" rel="noopener">${n}</a></li>` : `<li>${n}</li>`)).join("\n"),
    zrice: () => `<ul>${Object.entries(KINDS).map(([k, x]) => `<li>${t(`k.${k}`)}: ${t(`k.${k}.t`, { n: nf.format(x.mm) })}</li>`).join("")}<li>${t("m.parboiled")}: ${t("m.parboiled.t")}</li><li>${t("m.raw")}: ${t("m.raw.t")}</li>${BROKEN.map((n) => `<li>${t("s.broken", { n })}: ${t(`r.${n}`)}</li>`).join("")}</ul>`,
    zsacks: () => `<table><tbody>${Object.keys(BAGS).map((k) => `<tr><th scope="row">${t("kg", { n: k })}, ${t(`b.${k}`)}</th><td>${nf.format(bagsIn(Number(k)))}, ${t("f.t", { t: TONNES })}</td></tr>`).join("")}</tbody></table>`,
  };
  let html = read(`pages/${name}.html`);
  for (let i = 0; i < 2; i++) html = html.replace(/<!-- part (\w+) -->/g, (_, n) => read(`pages/parts/${n}.html`));
  return html
    .replace(/<!-- list (\w+) -->/g, (_, n) => lists[n]())
    .replace(/\{\{([\w.-]+)\}\}/g, (_, k) => t(k))
    .replaceAll("%lang%", lang)
    .replaceAll("%dir%", lang === "ar" ? "rtl" : "ltr")
    .replaceAll("%up%", up || "./")
    .replaceAll("%home%", here)
    .replace(new RegExp(` data-me="${name}"`, "g"), ' aria-current="page"')
    .replace(/ data-me="\w+"/g, "");
}
/** @returns {string[]} the files written */
export function makePages() {
  return NAMES.flatMap((name) =>
    LANGS.map((lang) => {
      const file = `${lang === "en" ? "" : `${lang}/`}${name === "home" ? "" : `${name}/`}index.html`;
      if (file.includes("/")) mkdirSync(dirname(file), { recursive: true });
      writeFileSync(file, page(name, lang));
      return file;
    }),
  );
}
if (process.argv[1]?.endsWith("pages.mjs")) console.log(makePages().join("\n"));
