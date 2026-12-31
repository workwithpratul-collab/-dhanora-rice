// Writes every page twice, in English and in Hindi, from the templates in pages/.
import { mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";
import { BAGS, BROKEN, KINDS, LIMITS, MADE, PAPERS, PORTS, TONNES, bagsIn } from "../src/domain/rice.js";

const read = (/** @type {string} */ p) => readFileSync(p, "utf8");
export const NAMES = readdirSync("pages").filter((f) => f.endsWith(".html")).map((f) => f.slice(0, -5));
const nf = new Intl.NumberFormat("en-IN");
/** @param {string} name @param {"en"|"hi"} lang */
function page(name, lang) {
  const W = JSON.parse(read("src/data/words.json"));
  const t = (/** @type {string} */ k, /** @type {Record<string,any>} */ g = {}) => {
    if (!W[k]) throw new Error(`No words for ${k}`);
    return W[k][lang].replace(/\{(\w+)\}/g, (/** @type {string} */ m, /** @type {string} */ q) => g[q] ?? m);
  };
  const home = name === "home", up = (home ? "" : "../") + (lang === "hi" ? "../" : "");
  const here = home ? "./" : "../";
  const other = lang === "en" ? `${home ? "" : "../"}hi/${home ? "" : `${name}/`}` : home ? "../" : `../../${name}/`;
  const bt = (/** @type {string} */ what, /** @type {string|number} */ v, /** @type {string} */ body) => `<button type="button" data-${what}="${v}" aria-pressed="false">${body}</button>`;
  /** @type {Record<string, () => string>} */
  const lists = {
    kinds: () => Object.entries(KINDS).map(([k, x]) => bt("kind", k, `<b>${t(`k.${k}`)}</b> <span>${t("mm", { n: x.mm })}</span>`)).join("\n"),
    made: () => Object.keys(MADE).map((k) => bt("made", k, `<b>${t(`m.${k}`)}</b>`)).join("\n"),
    broken: () => BROKEN.map((n) => bt("broken", n, `<b>${t("pc", { n })}</b>`)).join("\n"),
    bags: () => Object.entries(BAGS).map(([k, b]) => bt("bag", k, `<b>${t("kg", { n: k })}</b> <span>${t(b.cloth === "jute" ? "b.jute" : k === "5" ? "b.pack" : "b.poly")}</span>`)).join("\n"),
    ports: () => Object.keys(PORTS).map((k) => `<option value="${k}">${t(`o.${k}`)}</option>`).join(""),
    basis: () => ["fob", "cif"].map((k) => bt("basis", k, `<b>${t(`i.${k}`)}</b>`)).join("\n"),
    steps: () => [1, 2, 3, 4, 5, 6, 7].map((i) => `<li><h2>${t(`w.${i}`)}</h2><p>${t(`w.${i}.t`)}</p></li>`).join("\n"),
    limits: () => `<table><thead><tr><th scope="col">${t("v.what")}</th><th scope="col">${t("v.most")}</th><th scope="col">${t("v.how")}</th></tr></thead><tbody>${[t("v.1.m"), ...[LIMITS.moisture, LIMITS.foreign, LIMITS.damaged, LIMITS.colour].map((n) => `${n}%`)].map((m, i) => `<tr><th scope="row">${t(`v.${i + 1}`)}</th><td>${m}</td><td>${t(`v.${i + 1}.h`)}</td></tr>`).join("")}</tbody></table>`,
    all: () => PAPERS.map((p) => `<li>${t(`a.${p}`)}</li>`).join(""),
    more: () => Object.entries(PORTS).map(([k, p]) => `<li><b>${t(`o.${k}`)}</b> <span>${p.add.length ? p.add.map((a) => t(`a.${a}`)).join(", ") : t("y.none")}</span></li>`).join("\n"),
    zrice: () => `<ul>${Object.entries(KINDS).map(([k, x]) => `<li>${t(`k.${k}`)}, ${t("mm", { n: x.mm })}</li>`).join("")}<li>${t("m.raw")}</li><li>${t("m.parboiled")}</li><li>${t("s.pick")}: ${BROKEN.map((n) => `${n}%`).join(", ")}</li></ul>`,
    zsacks: () => `<table><thead><tr><th scope="col">${t("x.sack")}</th><th scope="col">${t("x.n")}</th></tr></thead><tbody>${/** @type {(5|25|50)[]} */ ([5, 25, 50]).map((k) => `<tr><th scope="row">${t("kg", { n: k })}</th><td>${nf.format(bagsIn(k))}, ${t("f.t", { t: TONNES })}</td></tr>`).join("")}</tbody></table>`,
    states: () => "",
  };
  let html = read(`pages/${name}.html`);
  for (let i = 0; i < 2; i++) html = html.replace(/<!-- part (\w+) -->/g, (_, n) => read(`pages/parts/${n}.html`));
  return html
    .replace(/<!-- list (\w+) -->/g, (_, n) => lists[n]())
    .replace(/\{\{([\w.-]+)\}\}/g, (_, k) => t(k))
    .replaceAll("%lang%", lang)
    .replaceAll("%otherlang%", lang === "hi" ? "en" : "hi")
    .replaceAll("%up%", up || "./")
    .replaceAll("%home%", here)
    .replaceAll("%other%", other)
    .replace(new RegExp(` data-me="${name}"`, "g"), ' aria-current="page"')
    .replace(/ data-me="\w+"/g, "");
}
/** @returns {string[]} the files written */
export function makePages() {
  return NAMES.flatMap((name) =>
    /** @type {("en"|"hi")[]} */ (["en", "hi"]).map((lang) => {
      const file = `${lang === "hi" ? "hi/" : ""}${name === "home" ? "" : `${name}/`}index.html`;
      if (file.includes("/")) mkdirSync(dirname(file), { recursive: true });
      writeFileSync(file, page(name, lang));
      return file;
    }),
  );
}
if (process.argv[1]?.endsWith("pages.mjs")) console.log(makePages().join("\n"));
