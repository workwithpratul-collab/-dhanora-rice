// Counts whole and broken grains in a photo of rice spread on something dark. No page access, always tested.
// Not on the public site: it has only met three made-up pictures, never a real phone photo (see drafts/photo.html).
/** @typedef {{x:number, y:number, long:number, wide:number, area:number, broken:boolean, joined:boolean}} Piece */
/** @param {{data:Uint8ClampedArray, width:number, height:number}} im */
export function count(im) {
  const { data, width: w, height: h } = im, n = w * h, g = new Float32Array(n), b = new Float32Array(n);
  for (let i = 0; i < n; i++) g[i] = 0.299 * data[i * 4] + 0.587 * data[i * 4 + 1] + 0.114 * data[i * 4 + 2];
  // a light blur, so specks do not count
  const k = [1, 4, 6, 4, 1];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let j = -2; j <= 2; j++) s += k[j + 2] * g[y * w + Math.min(w - 1, Math.max(0, x + j))]; b[y * w + x] = s / 16; }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let j = -2; j <= 2; j++) s += k[j + 2] * b[Math.min(h - 1, Math.max(0, y + j)) * w + x]; g[y * w + x] = s / 16; }
  // the brightness that best parts rice from tray (Otsu)
  const H = new Float64Array(256);
  for (const v of g) H[Math.min(255, Math.round(v))]++;
  let all = 0, low = 0, at = 0, best = -1, cut = 128;
  H.forEach((c, i) => (all += c * i));
  for (let i = 0; i < 256; i++) {
    low += H[i];
    if (!low || low === n) continue;
    at += H[i] * i;
    const d = at / low - (all - at) / (n - low), v = low * (n - low) * d * d;
    if (v > best) [best, cut] = [v, i];
  }
  // joined bright pixels are one piece
  const seen = new Uint8Array(n), stack = new Int32Array(n);
  /** @type {Piece[]} */
  const P = [];
  for (let s = 0; s < n; s++) {
    if (seen[s] || g[s] <= cut) continue;
    let top = 0, m = 0, sx = 0, sy = 0, xx = 0, yy = 0, xy = 0, edge = false;
    /** @type {number[]} */
    const pts = [];
    stack[top++] = s;
    seen[s] = 1;
    while (top) {
      const i = stack[--top], x = i % w, y = (i / w) | 0;
      m++; sx += x; sy += y; xx += x * x; yy += y * y; xy += x * y;
      pts.push(i);
      if (!x || !y || x === w - 1 || y === h - 1) { edge = true; }
      for (const j of [x ? i - 1 : -1, x < w - 1 ? i + 1 : -1, i - w, i + w]) if (j >= 0 && j < n && !seen[j] && g[j] > cut) { seen[j] = 1; stack[top++] = j; }
    }
    if (m < n * 2e-4 || edge) continue; // dust, and grains the frame cuts through
    const cx = sx / m, cy = sy / m, a = 0.5 * Math.atan2(2 * (xy / m - cx * cy), xx / m - cx * cx - (yy / m - cy * cy)), c = Math.cos(a), q = Math.sin(a);
    let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9;
    for (const i of pts) { const x = (i % w) - cx, y = ((i / w) | 0) - cy, u = x * c + y * q, v = y * c - x * q; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); }
    P.push({ x: cx, y: cy, long: u1 - u0 + 1, wide: v1 - v0 + 1, area: m, broken: false, joined: false });
  }
  if (P.length < 5) return { pieces: P, whole: 0, broken: 0, byCount: 0, byArea: 0, joined: 0 };
  const mid = (/** @type {number[]} */ L) => L.toSorted((a, b) => a - b)[Math.floor(L.length / 2)] ?? 0;
  const half = mid(P.map((p) => p.long)), whole = mid(P.filter((p) => p.long >= half).map((p) => p.long)), size = mid(P.filter((p) => p.long >= half).map((p) => p.area));
  for (const p of P) {
    p.joined = p.area > size * 1.6; // two grains that touch: the person should part them and try again
    p.broken = !p.joined && p.long < whole * 0.75;
  }
  const L = P.filter((p) => !p.joined), B = L.filter((p) => p.broken), sum = (/** @type {Piece[]} */ X) => X.reduce((s, p) => s + p.area, 0);
  return { pieces: P, whole, broken: B.length, byCount: (100 * B.length) / Math.max(1, L.length), byArea: (100 * sum(B)) / Math.max(1, sum(L)), joined: P.length - L.length };
}
