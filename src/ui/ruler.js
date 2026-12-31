import { t } from "../words.js";
/** A real ruler along the top. Its marks keep the true distance for whatever is on the screen. @param {HTMLElement} box */
export function ruler(box) {
  const c = /** @type {HTMLCanvasElement} */ (box.querySelector("canvas")), x = /** @type {CanvasRenderingContext2D} */ (c.getContext("2d"));
  let m = 0.012, said = "";
  const name = (/** @type {number} */ v) => (v >= 0.995 ? t("z.m", { n: +v.toPrecision(3) }) : v >= 0.00995 ? t("z.cm", { n: +(v * 100).toPrecision(3) }) : t("z.mm", { n: +(v * 1000).toPrecision(3) }));
  function draw() {
    const w = box.clientWidth, h = box.clientHeight, d = Math.min(2, devicePixelRatio || 1);
    if (c.width !== Math.round(w * d)) {
      c.width = Math.round(w * d);
      c.height = Math.round(h * d);
    }
    x.setTransform(d, 0, 0, d, 0, 0);
    x.clearRect(0, 0, w, h);
    const ppm = w / m, base = 10 ** Math.floor(Math.log10((w < 600 ? 110 : 170) / ppm)), step = [1, 2, 5, 10].map((k) => k * base).find((s) => s * ppm >= (w < 600 ? 74 : 120)) ?? base * 10;
    x.fillStyle = "#f3efe4";
    x.font = '600 13px Mukta, "Nirmala UI", sans-serif';
    x.textBaseline = "alphabetic";
    const sub = step / 10;
    for (let i = 0; i * sub * ppm < w; i++) {
      const px = i * sub * ppm, big = i % 10 === 0;
      x.globalAlpha = big ? 1 : 0.55;
      x.fillRect(Math.round(px), 0, 1, big ? 13 : i % 5 === 0 ? 8 : 5);
      if (big && i) x.fillText(name(i * sub), px + 5, 22);
    }
    x.globalAlpha = 1;
    const now = `${t("z.scale")}: ${name(m)}`;
    if (now !== said && !moving) box.setAttribute("aria-label", (said = now));
  }
  let moving = false;
  return {
    /** @param {number} metres across the screen */
    set(metres, still = true) {
      m = metres;
      moving = !still;
      draw();
    },
    draw,
  };
}
