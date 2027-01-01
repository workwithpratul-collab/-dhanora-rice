// Writes every page in four languages from the templates in pages/. English sits at the root.
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { EVERY, KINDS, LANGS, LIMITS, LOCALE, PORTS, START, distance, guide } from "../src/domain/rice.js";

const read = (/** @type {string} */ p) => readFileSync(p, "utf8");
export const NAMES = readdirSync("pages").filter((f) => f.endsWith(".html")).map((f) => f.slice(0, -5));
/** @typedef {typeof LANGS[number]} Lang */
const TONGUE = { en: "English", hi: "\u0939\u093f\u0928\u094d\u0926\u0940", fr: "Fran\u00e7ais", ar: "\u0627\u0644\u0639\u0631\u0628\u064a\u0629" };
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
  /** @type {Record<string, () => string>} */
  const lists = {
    alternates: () => LANGS.map((l) => `<link vite-ignore rel="alternate" hreflang="${l}" href="${to(l)}" />`).join("\n    "),
    langs: () => LANGS.map((l) => `<option value="${to(l)}" lang="${l}"${l === lang ? " selected" : ""}>${TONGUE[l]}</option>`).join(""),
    tongues: () => LANGS.map((l) => `<a href="${to(l)}" lang="${l}" hreflang="${l}"${l === lang ? ' aria-current="true"' : ""}>${TONGUE[l]}</a>`).join(""),
    line: () => t("say").replace(/\{(\w+)\}/g, (/** @type {string} */ _, /** @type {string} */ k) => slot(k, says[k])),
    facts: () => [1, 2, 3, 4].map((i) => `<li class="up"><span>${t(`e.${i}`)}</span><b>${t(`e.${i}.t`)}</b></li>`).join("\n"),
    kinds: () => [["ir64", "raw"], ["ir64", "parboiled"], ["swarna", "parboiled"], ["sona", "raw"]].map(([k, m], i) => `<li class="bin${i === 1 ? " on" : ""}" tabindex="0"><img src="${up || "./"}art/rice-${k}-${m}-5-d.webp" alt="" loading="lazy" width="1920" height="1080" /><div class="card"><h3>${t(`k.${k}`)} <small>${t(`m.${m}`)}</small></h3><p class="sort">${t(`k.${k}.t`, { n: nf.format(KINDS[k].mm) })}</p><div class="more"><p>${t(`r.u${i + 1}`)}</p><p class="cash">${t("r.price", { p: nf.format(guide({ ...START, kind: k, made: m }).tonne) })}</p></div></div></li>`).join("\n"),
    steps: () => ["s-1", "paddy-d", "rice-ir64-parboiled-5-d", "s-4", "s-5", "s-6"].map((n, i) => `<li class="step" style="--i:${i}"><div class="txt"><span class="no" aria-hidden="true">${i + 1}</span><h3>${t(i ? `w.${i}` : "x.1")}</h3><p>${t(i ? `w.${i}.t` : "x.1.t")}</p></div><div class="im${n.length > 4 ? " low" : ""}"><img src="${up || "./"}art/${n}.webp" alt="" loading="lazy" width="620" height="760" /></div></li>`).join("\n"),
    limits: () => `<table><thead><tr><th scope="col">${t("v.what")}</th><th scope="col">${t("v.most")}</th><th scope="col">${t("v.how")}</th></tr></thead><tbody>${[t("v.1.m"), ...[LIMITS.moisture, LIMITS.foreign, LIMITS.damaged, LIMITS.colour].map((n) => `${nf.format(n)}%`)].map((m, i) => `<tr><th scope="row">${t(`v.${i + 1}`)}</th><td>${m}</td><td>${t(`v.${i + 1}.h`)}</td></tr>`).join("")}</tbody></table>`,
    ports: () => Object.entries(PORTS).map(([k, p]) => `<li data-port="${k}"><button type="button" aria-pressed="${k === START.port}"><b>${t(`p.${k}`)}</b> <span>${t(`c.${k}`)}</span></button><p class="km">${t("g.km", { k: nf.format(distance(k)) })}</p><p>${p.add.map((a) => `${t(`a.${a.id}`)} <small>(${t(`by.${a.by}`)})</small>`).join("<br />")}</p></li>`).join("\n"),
    all: () => EVERY.map((p) => t(`a.${p}`)).join(lang === "ar" ? "، " : ", "),
    asks: () => [1, 2, 3, 4, 5].map((i) => `<div class="up"><dt>${t(`f.${i}`)}</dt><dd>${t(`f.${i}.t`)}</dd></div>`).join("\n"),
  };
  const html = read(`pages/${name}.html`);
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
