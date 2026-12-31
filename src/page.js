import { START, bagsIn, order, samples, there, tonnes, waiting } from "./domain/rice.js";
import { $, el, get, put } from "./ui/dom.js";
import { menu } from "./ui/menu.js";
import { boxes, lang, num, t } from "./words.js";

menu();
// how five, fifteen, twenty five and a hundred percent broken look
const see = $("#see");
see?.addEventListener("change", async (e) => {
  const v = /** @type {HTMLInputElement} */ (e.target).value, im = /** @type {HTMLImageElement} */ (see.querySelector("picture img")), src = `${document.body.dataset.up}art/rice-ir64-raw-${v}-d.webp`, next = new Image();
  next.src = src;
  await next.decode().catch(() => {});
  if (see.querySelector(`[value="${v}"]:checked`)) {
    im.previousElementSibling?.remove();
    im.src = src;
  }
});
const board = $("#leads");
if (board) {
  /** @returns {import("./domain/rice.js").Lead[]} */
  const mine = () => JSON.parse(get("dhanora.leads") ?? "[]").map((/** @type {any} */ l) => ({ ...l, order: { ...START, ...l.order } }));
  const marks = () => JSON.parse(get("dhanora.marks") ?? "{}");
  const draw = () => {
    const now = new Date(), m = marks(), L = order([...mine(), ...samples(+now)].map((l) => ({ ...l, state: m[l.id] ?? l.state }))), top = Math.max(...L.map((l) => l.order.boxes));
    const w = $("#wait");
    if (w) w.textContent = t("f.wait", { t: num(waiting(L)) });
    board.replaceChildren(
      ...L.map((l) => {
        const o = l.order, c = there(o.port, now, lang);
        const pick = el("select", { "aria-label": `${t("f.state")}: ${l.who}` }, ...["new", "quoted", "sample", "won", "lost"].map((s) => el("option", { value: s, selected: s === l.state }, t(`f.${s}`))));
        pick.addEventListener("change", () => {
          put("dhanora.marks", JSON.stringify({ ...marks(), [l.id]: pick.value }));
          draw();
          /** @type {HTMLElement|null} */ (board.querySelector(`[data-id="${l.id}"] select`))?.focus();
        });
        const card = el(
          "article",
          { class: `lead ${l.state}`, "data-id": l.id },
          el("div", { class: "size" }, el("b", {}, t("f.t", { t: num(tonnes(o.boxes)) })), el("span", {}, boxes(o.boxes))),
          el("div", {}, el("h2", {}, l.who), el("p", {}, l.reach)),
          el("div", {}, el("p", {}, `${t(`k.${o.kind}`)}, ${t(`m.${o.made}`)}, ${t("v.1")} ${o.broken}%`), el("p", {}, `${num(bagsIn(o.bag, o.boxes))} × ${t("kg", { n: o.bag })}, ${o.brand || t("q.nobrand")}`), ...(o.sample ? [el("p", { class: "want" }, t("f.wants"))] : [])),
          el("div", {}, el("p", {}, `${o.port === "other" ? o.place || t("p.other") : t(`p.${o.port}`)}, ${o.basis.toUpperCase()}`), ...(c ? [el("p", { class: c.open ? "ok" : "no" }, `${t("f.time", { c: c.clock })}. ${t(c.open ? "f.ok" : "f.no")}`)] : [])),
          pick,
        );
        card.style.setProperty("--w", `${(o.boxes / top) * 100}%`);
        return card;
      }),
    );
  };
  draw();
  setInterval(() => !board.contains(document.activeElement) && draw(), 60000);
  $("#clear")?.addEventListener("click", () => {
    put("dhanora.leads", "[]");
    put("dhanora.marks", "{}");
    draw();
  });
}
