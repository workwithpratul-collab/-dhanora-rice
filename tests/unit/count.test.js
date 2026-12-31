import { expect, test } from "vitest";
import { count } from "../../src/domain/count.js";
/** Draws pale ovals on a dark tray: [x, y, length, angle] @param {number[][]} L */
function tray(L, w = 600, h = 600) {
  const d = new Uint8ClampedArray(w * h * 4);
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const on = L.some(([cx, cy, l, a]) => { const u = (x - cx) * Math.cos(a) + (y - cy) * Math.sin(a), v = (y - cy) * Math.cos(a) - (x - cx) * Math.sin(a); return (u / (l / 2)) ** 2 + (v / 9) ** 2 < 1; }), i = (y * w + x) * 4;
      d.set(on ? [225, 220, 205, 255] : [38, 44, 40, 255], i);
    }
  return { data: d, width: w, height: h };
}
const grid = (/** @type {number[]} */ lengths) => lengths.map((l, i) => [70 + (i % 6) * 90, 70 + Math.floor(i / 6) * 90, l, i * 0.7]);
test("finds every grain and the broken ones, whatever way they lie", () => {
  const r = count(tray(grid([60, 61, 59, 30, 60, 62, 58, 60, 25, 61, 60, 59, 60, 35, 60, 61, 60, 60])));
  expect(r.pieces).toHaveLength(18);
  expect(r.broken).toBe(3);
  expect(r.byCount).toBeCloseTo(16.7, 0);
  expect(r.joined).toBe(0);
});
test("grains that touch are set aside, not guessed at", () => {
  const r = count(tray([...grid([60, 60, 61, 59, 60, 60, 30]), [300, 420, 60, 0], [345, 420, 60, 0.4]]));
  expect(r.joined).toBe(1);
  expect(r.broken).toBe(1);
});
test("an empty tray gives no answer", () => expect(count(tray([])).whole).toBe(0));
