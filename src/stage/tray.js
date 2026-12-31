import { calm, loop } from "./gl.js";
import { KINDS, MADE, PIECES, WHOLES, sample } from "../domain/rice.js";

// Every grain is a small picture that also knows which way its surface faces, so it is lit where it lies.
const V = `#version 300 es
in vec2 q; in vec4 p; in vec4 r; uniform vec2 res; uniform float shade; out vec2 uv; out vec2 cs; out vec4 k; flat out float id;
void main(){ float c = cos(p.z), s = sin(p.z); vec2 size = vec2(.8, .32) * p.w; vec2 l = q * size * (1. + r.x * .9); vec2 w = p.xy + mat2(c, s, -s, c) * l * vec2(1., -1.) + shade * vec2(.035, .05) * p.w * (1. + r.x * 14.);
  float col = mod(r.y, 6.), row = floor(r.y / 6.); uv = (vec2(col, row) + vec2(q.x + .5, .5 - q.y)) / vec2(6., 5.); cs = vec2(c, s); k = r; id = r.y; gl_Position = vec4(w / res * 2. - 1., 0., 1.); gl_Position.y *= -1.; }`;
const F = `#version 300 es
precision highp float; in vec2 uv, cs; in vec4 k; flat in float id; uniform sampler2D A, N; uniform float shade; uniform vec3 light, tint; out vec4 o;
void main(){ float dim = k.z, a = texture(A, uv).a; if (shade > .5) { float b = textureLod(A, uv, 2.6).a; o = vec4(0., 0., 0., smoothstep(.05, .9, b) * .62 * (1. - dim * .7)); return; }
  if (a < .02) discard; vec3 c = pow(texture(A, uv).rgb, vec3(2.2)); vec3 n = texture(N, uv).rgb * 2. - 1.; n.xy = mat2(cs.x, cs.y, -cs.y, cs.x) * n.xy * vec2(1., 1.); n = normalize(n);
  vec3 L = normalize(light); float d = dot(n, L), wrap = clamp((d + .42) / 1.42, 0., 1.); vec3 h = normalize(L + vec3(0., 0., 1.)); float s = pow(max(dot(n, h), 0.), 46.) * .30, s2 = pow(max(dot(n, h), 0.), 9.) * .06; float rim = pow(1. - clamp(n.z, 0., 1.), 2.2);
  vec3 col = c * tint * (vec3(1.02, .985, .93) * wrap * wrap * 1.02 + vec3(.085, .10, .125)); col += c * tint * vec3(1., .86, .66) * rim * .16; col += s + s2; col *= mix(1., .20, dim); col = mix(col, col * vec3(1.06, 1., .94), k.w);
  o = vec4(pow(clamp(col, 0., 1.), vec3(1. / 2.2)), a); }`;
const GV = `#version 300 es
in vec2 q; out vec2 v; void main(){ v = q; gl_Position = vec4(q * 2., 0., 1.); }`;
const GF = `#version 300 es
precision highp float; in vec2 v; uniform vec2 res; out vec4 o; float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void main(){ vec2 p = v * res; float g = h(floor(p)) * .5 + h(floor(vec2(p.x * .06, p.y))) * .5; float l = exp(-dot(v - vec2(-.16, .16), v - vec2(-.16, .16)) * 4.5); vec3 c = vec3(.0105, .0108, .0112) + vec3(.040, .038, .035) * l * (.86 + .28 * g); o = vec4(pow(c, vec3(1. / 2.2)), 1.); }`;

/** @param {HTMLCanvasElement} canvas @param {string} base */
export function makeTray(canvas, base) {
  const gl = canvas.getContext("webgl2", { antialias: false, alpha: false });
  if (!gl) return null;
  /** @param {string} v @param {string} f */
  const prog = (v, f) => {
    const p = gl.createProgram();
    for (const [t, s] of /** @type {[number,string][]} */ ([[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]])) {
      const x = /** @type {WebGLShader} */ (gl.createShader(t));
      gl.shaderSource(x, s);
      gl.compileShader(x);
      if (!gl.getShaderParameter(x, gl.COMPILE_STATUS) && !gl.isContextLost()) console.error(gl.getShaderInfoLog(x));
      gl.attachShader(p, x);
    }
    gl.bindAttribLocation(p, 0, "q");
    gl.bindAttribLocation(p, 1, "p");
    gl.bindAttribLocation(p, 2, "r");
    gl.linkProgram(p);
    return p;
  };
  const P = prog(V, F), G = prog(GV, GF);
  const at = (/** @type {WebGLProgram} */ p, /** @type {string} */ n) => gl.getUniformLocation(p, n);
  const U = Object.fromEntries(["res", "shade", "light", "tint", "A", "N"].map((n) => [n, at(P, n)])), gres = at(G, "res");
  const quad = gl.createBuffer(), inst = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, quad);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-0.5, -0.5, 0.5, -0.5, -0.5, 0.5, 0.5, 0.5]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  gl.bindBuffer(gl.ARRAY_BUFFER, inst);
  for (const i of [1, 2]) {
    gl.enableVertexAttribArray(i);
    gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 32, (i - 1) * 16);
    gl.vertexAttribDivisor(i, 1);
  }
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

  /** @typedef {{v:number, broken:boolean, x:number, y:number, a:number, s:number, fx:number, fy:number, fa:number, wait:number, gx:number, gy:number, gs:number, go:number}} Grain */
  /** @type {Grain[]} */
  let grains = [];
  let box = { x: 0, y: 0, w: 100, h: 100 }, tint = [1, 1, 1], born = 0, counted = 0, light = [-0.5, 0.55, 0.75], aim = [-0.5, 0.55, 0.75], data = new Float32Array(0);
  const out3 = (/** @type {number} */ x) => 1 - (1 - x) ** 3;
  const settle = (/** @type {number} */ x) => (x < 0.62 ? (x / 0.62) ** 2 : 1 - Math.abs(Math.sin(((x - 0.62) / 0.38) * Math.PI)) * 0.06 * (1 - x) * 2.6);
  /** Spreads the grains and lets them push each other apart, so none lies inside another. */
  function lay() {
    const N = grains.length, s = Math.min(118, Math.sqrt((0.66 * box.w * box.h) / (N * 0.128)));
    // an even spread with no pattern to it, inside a rounded heap
    let n = Math.floor(Math.random() * 999);
    for (const g of grains) {
      let u, v;
      do {
        n++;
        u = ((n * 0.7548776662) % 1) * 2 - 1;
        v = ((n * 0.5698402910) % 1) * 2 - 1;
      } while (Math.abs(u) ** 3 + Math.abs(v) ** 3 > 1);
      g.x = box.x + box.w * (0.5 + 0.5 * u) + (Math.random() - 0.5) * s * 0.55;
      g.y = box.y + box.h * (0.5 + 0.5 * v) + (Math.random() - 0.5) * s * 0.55;
      g.a = Math.random() * 6.283;
      g.s = s;
    }
    const cell = s * 0.7, W = Math.ceil(innerWidth / cell) + 2;
    for (let k = 0; k < 14; k++) {
      /** @type {Map<number, number[]>} */
      const map = new Map();
      grains.forEach((g, i) => { const c = Math.floor(g.x / cell) + W * Math.floor(g.y / cell), l = map.get(c); if (l) l.push(i); else map.set(c, [i]); });
      grains.forEach((g, i) => {
        const cx = Math.floor(g.x / cell), cy = Math.floor(g.y / cell), hl = (g.broken ? PIECES[(g.v - WHOLES) % 8] : 1) * 0.24 * s, ux = Math.cos(g.a), uy = Math.sin(g.a);
        for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) for (const j of map.get(cx + dx + W * (cy + dy)) ?? []) {
          if (j <= i) continue;
          const o = grains[j], ol = (o.broken ? PIECES[(o.v - WHOLES) % 8] : 1) * 0.24 * s, vx = Math.cos(o.a), vy = Math.sin(o.a);
          for (const m of [-1, 0, 1]) for (const n of [-1, 0, 1]) {
            const ex = o.x + vx * ol * n - g.x - ux * hl * m, ey = o.y + vy * ol * n - g.y - uy * hl * m, d = Math.hypot(ex, ey) || 0.01, need = s * 0.185 - d;
            if (need > 0) { const f = (need / d) * 0.22; g.x -= ex * f; g.y -= ey * f; o.x += ex * f; o.y += ey * f; }
          }
        }
        g.x = Math.max(box.x, Math.min(box.x + box.w, g.x));
        g.y = Math.max(box.y, Math.min(box.y + box.h, g.y));
      });
    }
  }
  /** Rows of ten for the pieces that were counted. */
  function rows() {
    const B = grains.filter((g) => g.broken).sort((a, b) => PIECES[(b.v - WHOLES) % 8] - PIECES[(a.v - WHOLES) % 8]);
    let s = Math.min(118, grains[0]?.s * 1.5 || 60), per = 10, lines = 1;
    for (; s > 14; s -= 1) {
      per = Math.max(1, Math.floor((box.w + 0.25 * s) / (0.5 * s * 10 + 0.25 * s))) * 10;
      lines = Math.ceil(B.length / per);
      if (per >= 10 && box.w >= 5 * s && lines * 0.36 * s <= box.h) break;
    }
    const tens = Math.min(per, Math.max(10, Math.ceil(B.length / 10) * 10)) / 10, wide = tens * 5 * s + (tens - 1) * 0.25 * s, tall = lines * 0.36 * s;
    B.forEach((g, i) => {
      const c = i % per, l = Math.floor(i / per), t = Math.floor(c / 10);
      g.gx = box.x + (box.w - wide) / 2 + (c + 0.5) * 0.5 * s + t * 0.25 * s;
      g.gy = box.y + (box.h - tall) / 2 + (l + 0.5) * 0.36 * s;
      g.gs = s;
      g.go = i * Math.min(34, 2600 / B.length);
    });
    return B.length;
  }
  const lp = loop(
    canvas,
    (ms) => {
      const dpr = canvas.width / canvas.clientWidth || 1;
      for (let i = 0; i < 3; i++) light[i] += (aim[i] - light[i]) * 0.08;
      gl.useProgram(G);
      gl.uniform2f(gres, canvas.width, canvas.height);
      gl.vertexAttribDivisor(1, 0);
      gl.vertexAttribDivisor(2, 0);
      gl.disableVertexAttribArray(1);
      gl.disableVertexAttribArray(2);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      gl.enableVertexAttribArray(1);
      gl.enableVertexAttribArray(2);
      gl.vertexAttribDivisor(1, 1);
      gl.vertexAttribDivisor(2, 1);
      if (!grains.length) return;
      if (data.length !== grains.length * 8) data = new Float32Array(grains.length * 8);
      const quick = calm();
      // counted pieces are drawn last, on top
      const list = counted ? grains.toSorted((a, b) => +a.broken - +b.broken) : grains;
      list.forEach((g, i) => {
        const f = quick ? 1 : Math.max(0, Math.min(1, (ms - born - g.wait) / 820)), z = settle(f), up = 1 - z;
        let x = g.x + (g.fx - g.x) * up * 0.9, y = g.y + (g.fy - g.y) * up * 0.9, a = g.a + g.fa * up, s = g.s, lift = up * 1.4, dim = f <= 0 ? 1 : 0;
        if (counted) {
          const c = quick ? 1 : Math.max(0, Math.min(1, (ms - counted - (g.broken ? g.go : 0)) / (g.broken ? 620 : 700)));
          if (g.broken) {
            const e = out3(c);
            x += (g.gx - x) * e;
            y += (g.gy - y) * e;
            a += (Math.round(a / 6.283185) * 6.283185 - a) * e;
            s += (g.gs - s) * e;
            lift = Math.sin(c * Math.PI) * 0.35;
          } else dim = c;
        }
        data.set([x * dpr, y * dpr, a, f <= 0 ? 0 : s * dpr, lift, g.v, dim, g.broken ? 1 : 0], i * 8);
      });
      gl.useProgram(P);
      gl.bindBuffer(gl.ARRAY_BUFFER, inst);
      gl.bufferData(gl.ARRAY_BUFFER, data, gl.DYNAMIC_DRAW);
      gl.uniform2f(U.res, canvas.width, canvas.height);
      gl.uniform3f(U.light, light[0], light[1], light[2]);
      gl.uniform3f(U.tint, tint[0], tint[1], tint[2]);
      gl.uniform1i(U.A, 0);
      gl.uniform1i(U.N, 1);
      for (const s of [1, 0]) {
        gl.uniform1f(U.shade, s);
        gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 4, grains.length);
      }
    },
    (scale) => {
      const dpr = Math.min(devicePixelRatio || 1, 2) * scale;
      canvas.width = Math.max(1, Math.round(canvas.clientWidth * dpr));
      canvas.height = Math.max(1, Math.round(canvas.clientHeight * dpr));
      gl.viewport(0, 0, canvas.width, canvas.height);
    },
  );
  const tex = async (/** @type {string} */ src, /** @type {number} */ slot) => {
    const im = new Image();
    im.src = src;
    await im.decode();
    gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    gl.activeTexture(gl.TEXTURE0 + slot);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE);
  };
  return {
    lp,
    get grains() {
      return grains;
    },
    async start() {
      await Promise.all([tex(`${base}grains.webp`, 0), tex(`${base}faces.webp`, 1)]);
      lp.begin();
    },
    /** Pours a new ten grams into the space given. @param {number} percent @param {DOMRect|{x:number,y:number,width:number,height:number}} r */
    pour(percent, r) {
      const m = sample(percent);
      box = { x: r.x, y: r.y, w: r.width, h: r.height };
      counted = 0;
      grains = m.grains.map((g, i) => ({ ...g, x: 0, y: 0, a: 0, s: 0, fx: 0, fy: 0, fa: (Math.random() - 0.5) * 7, wait: (i / m.grains.length) * 900 + Math.random() * 220, gx: 0, gy: 0, gs: 0, go: 0 }));
      lay();
      for (const g of grains) {
        g.fx = box.x + box.w / 2 + (g.x - box.x - box.w / 2) * 0.2;
        g.fy = box.y - box.h * 0.5;
      }
      born = performance.now();
      lp.wake();
      return m;
    },
    /** Slides the broken pieces into rows. Returns how long it takes. */
    count() {
      const n = rows();
      counted = performance.now();
      lp.wake();
      return calm() ? 0 : n * Math.min(34, 2600 / n) + 620;
    },
    /** @param {keyof typeof KINDS} kind @param {keyof typeof MADE} made */
    rice(kind, made) {
      tint = KINDS[kind].tint.map((v, i) => v * MADE[made].tint[i]);
      lp.wake();
    },
    /** The lamp follows the hand. @param {number} x @param {number} y from -1 to 1 */
    lamp(x, y) {
      aim = [x * 0.9, -y * 0.9, 0.7];
      lp.wake();
    },
  };
}
