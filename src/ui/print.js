// Prints the buyer's name on the cloth of the sacks. The picture brings a small map that says, for every
// point of a sack, which point of the flat cloth it is, so folds bend the letters the way real folds do.
import { t } from "../words.js";
const W = 420, H = 690, F = "Anek, Readex, 'Nirmala UI', 'Arial Narrow', sans-serif";
/** The flat print of one sack. @param {string} brand @param {number} kg */
export function ink(brand, kg) {
  const c = document.createElement("canvas"), x = /** @type {CanvasRenderingContext2D} */ (c.getContext("2d", { willReadFrequently: true })), jute = kg === 50, one = jute ? "#173d25" : "#0d5a2e", two = jute ? "#3a2c14" : "#a86400";
  c.width = W;
  c.height = H;
  x.textAlign = "center";
  const words = brand.split(" ").filter(Boolean);
  let L = [brand.trim()];
  if (words.length > 1 && brand.length > 7) {
    let best = 1e9;
    for (let i = 1; i < words.length; i++) {
      const P = [words.slice(0, i).join(" "), words.slice(i).join(" ")], m = Math.max(P[0].length, P[1].length);
      if (m < best) [best, L] = [m, P];
    }
  }
  let s = 150;
  do x.font = `800 ${(s -= 3)}px ${F}`;
  while (s > 24 && Math.max(...L.map((l) => x.measureText(l).width)) > 262);
  // an ear of rice in a ring
  x.strokeStyle = x.fillStyle = two;
  x.lineWidth = 5;
  x.beginPath();
  x.arc(210, 172, 46, 0, 7);
  x.stroke();
  x.lineWidth = 3;
  x.beginPath();
  x.moveTo(204, 210);
  x.quadraticCurveTo(214, 170, 204, 138);
  x.stroke();
  for (let i = 0; i < 5; i++)
    for (const d of [-1, 1]) {
      x.save();
      x.translate(210 - i * 1.2, 196 - i * 13);
      x.rotate(d * 0.7);
      x.beginPath();
      x.ellipse(0, -9, 4.4, 10, 0, 0, 7);
      x.fill();
      x.restore();
    }
  x.fillStyle = one;
  const top = 262 + (L.length === 1 ? 24 : 0);
  L.forEach((l, i) => x.fillText(l, 210, top + s * 0.72 + i * s * 0.92));
  const y = top + s * 0.92 * L.length + 8;
  x.fillRect(80, y, 260, 5);
  x.fillStyle = two;
  [t("b.non"), t("b.net", { n: kg }), t("b.made")].forEach((l, i) => {
    x.font = `600 ${i === 1 ? 27 : 23}px ${F}`;
    x.fillText(l, 210, y + 38 + i * 32);
  });
  return c;
}
/** @typedef {{w:number, h:number, at:Uint32Array, u:Uint16Array, v:Uint16Array, id:Uint8Array}} Cloth */
/** @param {string} up */
export function printer(up) {
  /** @type {Record<string, Promise<Cloth>>} */
  const cloths = {};
  const cloth = (/** @type {string} */ k) =>
    (cloths[k] ??= (async () => {
      const r = await fetch(`${up}art/sacks-${k}.bin`);
      if (!r.ok || !r.body) throw new Error("No cloth");
      const b = await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer(), [w, h, n] = new Uint32Array(b, 0, 3);
      // numbers were stored as steps from their neighbour, which packs smaller
      const add = (/** @type {Uint16Array|Uint32Array} */ a) => { for (let i = 1; i < a.length; i++) a[i] += a[i - 1]; return a; };
      return { w, h, at: /** @type {Uint32Array} */ (add(new Uint32Array(b, 12, n))), u: /** @type {Uint16Array} */ (add(new Uint16Array(b, 12 + 4 * n, n))), v: /** @type {Uint16Array} */ (add(new Uint16Array(b, 12 + 6 * n, n))), id: new Uint8Array(b, 12 + 8 * n, n) };
    })());
  let turn = 0;
  /** @param {HTMLElement} box @param {import("../domain/rice.js").Order} o @param {string} k */
  async function print(box, o, k) {
    const mine = ++turn;
    let C;
    try {
      C = await cloth(k);
      await document.fonts.load(`800 40px Anek`);
    } catch {
      return; // the sacks stay blank, the order still works
    }
    if (mine !== turn) return;
    let c = box.querySelector("canvas");
    if (!c) {
      c = document.createElement("canvas");
      box.append(c);
    }
    if (c.width !== C.w) [c.width, c.height] = [C.w, C.h];
    const x = /** @type {CanvasRenderingContext2D} */ (c.getContext("2d")), out = x.createImageData(C.w, C.h), D = out.data, name = o.brand.trim() || t("s.brand");
    const I = [50, 25, 5].map((kg) => /** @type {CanvasRenderingContext2D} */ (ink(name, kg).getContext("2d")).getImageData(0, 0, W, H).data);
    for (let i = 0; i < C.at.length; i++) {
      const S = I[C.id[i] - 1], a = (C.u[i] / 65535) * (W - 2), b = (1 - C.v[i] / 65535) * (H - 2), xi = a | 0, yi = b | 0, fx = a - xi, fy = b - yi, j = (yi * W + xi) * 4;
      let r = 0, g = 0, bl = 0, al = 0;
      for (const [q, m] of [[j, (1 - fx) * (1 - fy)], [j + 4, fx * (1 - fy)], [j + W * 4, (1 - fx) * fy], [j + W * 4 + 4, fx * fy]]) {
        const p = S[q + 3] * m;
        r += S[q] * p;
        g += S[q + 1] * p;
        bl += S[q + 2] * p;
        al += p;
      }
      if (al < 2) continue;
      const z = C.at[i] * 4;
      D[z] = r / al;
      D[z + 1] = g / al;
      D[z + 2] = bl / al;
      D[z + 3] = al * 0.93;
    }
    x.putImageData(out, 0, 0);
  }
  print.ink = ink;
  return print;
}
