import { $ } from "./dom.js";
/** The menu on a phone, and the language on every page. @param {() => string} [order] what to carry over to the other language */
export function menu(order) {
  const l = /** @type {HTMLSelectElement|null} */ ($("#lang"));
  l?.addEventListener("change", () => (location.href = l.value + (order ? `#${order()}` : "")));
  const b = $(".open-menu"), n = $("#menu");
  if (!b || !n) return;
  const set = (/** @type {boolean} */ on) => {
    b.setAttribute("aria-expanded", String(on));
    b.textContent = (on ? b.dataset.close : b.dataset.open) ?? "";
    document.body.classList.toggle("menu", on);
  };
  b.addEventListener("click", () => set(b.getAttribute("aria-expanded") !== "true"));
  addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || b.getAttribute("aria-expanded") !== "true") return;
    set(false);
    b.focus();
  });
  n.addEventListener("click", (e) => e.target instanceof HTMLAnchorElement && set(false));
}
