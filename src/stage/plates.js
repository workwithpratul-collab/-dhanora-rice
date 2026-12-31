import { calm, loop, open } from "./gl.js";

const HEAD = `#version 300 es
precision highp float; in vec2 v; out vec4 o; uniform sampler2D A, B, C; uniform vec4 view; uniform float t; uniform vec2 fade, side; uniform float top;
vec2 at(){ return view.xy + (vec2(v.x, 1. - v.y) - .5) * view.zw; }
vec3 lin(vec3 c){ return pow(c, vec3(2.2)); } vec3 out_(vec3 c, vec2 p){ c = mix(c, vec3(.006), max(smoothstep(fade.x, fade.y, p.y), smoothstep(side.x, side.y, abs(p.x - .5)))); c = mix(c, vec3(.008, .012, .018), smoothstep(.0, -.05, p.y) * top); return pow(clamp(c, 0., 1.), vec3(1. / 2.2)); }
`;
/** The sack: cloth from the picture, letters printed on it by the page. */
const SACK = `${HEAD} uniform float jute, change; uniform sampler2D D;
void main(){ vec2 p = at(); vec3 c = lin(texture(A, p).rgb); c = mix(lin(texture(D, p).rgb), c, change);
  if (p.x > 0. && p.x < 1. && p.y > 0. && p.y < 1.) { vec3 u = texture(B, p).rgb; if (u.b > .5) { vec2 q = vec2(u.r, 1. - u.g) / 1.; vec4 ink = texture(C, q); float weave = smoothstep(.10, .55, dot(c, vec3(.33)) / mix(.62, .22, jute)); float a = ink.a * smoothstep(.55, .98, u.b) * change * mix(.95, .72 + .24 * weave, jute); c = mix(c, c * ink.rgb * mix(1.15, 1.5, jute), a); } }
  o = vec4(out_(c, p), 1.); }`;
/** The container: an empty one and a full one, and the order in which the sacks go in. */
const LOAD = `${HEAD} uniform float n, kind; uniform sampler2D D, E;
void main(){ vec2 p = at(); vec3 c = lin(texture(A, p).rgb); vec3 f = mix(lin(texture(B, p).rgb), lin(texture(D, p).rgb), kind); float i = mix(texture(C, p).r, texture(E, p).r, kind); bool in_ = p.x > 0. && p.x < 1. && p.y > 0. && p.y < 1.;
  float full = smoothstep(.985, 1., n); float in1 = i > .001 && i <= n ? 1. : 0.; float light = in1 * smoothstep(.05, 0., n - i) * (1. - full);
  // the floor and walls pick up the light of the load as it grows from the left
  if (in_) c = mix(c, f, max(in1, i > .001 ? 0. : smoothstep(0., .2, n - p.x * .9) * step(.001, n))); c *= (1. + light * .16) * mix(1., .3, smoothstep(0., -.4, p.x)); o = vec4(out_(c, p), 1.); }`;
/** The ship: the first boxes of the order light up, and the sea keeps moving. */
const SHIP = `${HEAD} uniform float n, line, glow;
void main(){ vec2 p = at(); float d = max(0., p.y - line); vec2 q = p; if (d > 0.) q += vec2(sin(p.y * 210. - t * 1.6 + sin(p.x * 40. + t)), cos(p.x * 90. + p.y * 160. + t * 1.3) * .6) * min(.0042, d * .035);
  vec3 c = lin(texture(A, q).rgb); float i = texture(B, p).r * 21.; if (i > .5 && i < n + .5) { float g = dot(c, vec3(.3, .6, .1)); vec3 y = vec3(1., .62, .05) * (.32 + g * 2.4); c = mix(c, y, clamp((n + .5 - i) * 2., 0., 1.)); c += vec3(.16, .09, .0) * (.5 + .5 * sin(t * 2.2 - i * .4)) * glow; }
  o = vec4(out_(c, p), 1.); }`;

/** @param {HTMLCanvasElement} canvas @param {string} frag @param {(g:NonNullable<ReturnType<typeof open>>)=>void} [each] */
function plate(canvas, frag, each) {
  const g = open(canvas, frag);
  if (!g) return null;
  const { gl, u } = g;
  ["A", "B", "C", "D", "E"].forEach((n, i) => gl.uniform1i(u(n), i));
  /** How the picture sits on this screen. fit: centre and height in picture units, for a picture of this shape. */
  const fit = { x: 0.5, y: 0.5, h: 1, ratio: 1, fade: [2, 3], side: [2, 3], top: 0 };
  const lp = loop(
    canvas,
    (ms) => {
      const w = (fit.h * canvas.width) / canvas.height / fit.ratio;
      gl.uniform4f(u("view"), fit.x, fit.y, w, fit.h);
      gl.uniform2f(u("fade"), fit.fade[0], fit.fade[1]);
      gl.uniform2f(u("side"), fit.side[0], fit.side[1]);
      gl.uniform1f(u("top"), fit.top);
      gl.uniform1f(u("t"), calm() ? 2 : (ms / 1000) % 900);
      each?.(g);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    },
    (scale) => {
      const dpr = Math.min(devicePixelRatio || 1, 1.75) * scale;
      canvas.width = Math.max(1, Math.round(canvas.clientWidth * dpr));
      canvas.height = Math.max(1, Math.round(canvas.clientHeight * dpr));
      gl.viewport(0, 0, canvas.width, canvas.height);
    },
  );
  return { ...g, fit, lp };
}
const ease = (/** @type {number} */ x) => 1 - (1 - x) ** 3;
/** Runs a number from one value to another. @param {(v:number)=>void} set */
function mover(set, from = 0) {
  let v = from, id = 0;
  return (/** @type {number} */ to, ms = 900) => {
    const a = v, s = performance.now(), me = ++id;
    return new Promise((ok) => {
      const step = () => {
        if (me !== id) return ok(false);
        const k = calm() || ms <= 0 ? 1 : Math.min(1, (performance.now() - s) / ms);
        v = a + (to - a) * k;
        set(v);
        if (k < 1) setTimeout(step, 16);
        else ok(true);
      };
      step();
    });
  };
}
/** @param {HTMLCanvasElement} canvas @param {string} base */
export function makeSack(canvas, base) {
  const S = { jute: 1, change: 1 };
  const p = plate(canvas, SACK, ({ gl, u }) => {
    gl.uniform1f(u("jute"), S.jute);
    gl.uniform1f(u("change"), S.change);
  });
  if (!p) return null;
  const { gl, bind, load, put } = p;
  /** @type {Map<number, Promise<{pic:WebGLTexture, map:WebGLTexture}>>} */
  const got = new Map();
  /** Where each point of the sack lies on the flat cloth: sixteen bits each way, packed into a small picture. */
  async function cloth(/** @type {number} */ kg) {
    const im = new Image();
    im.src = `${base}cloth-${kg}.webp`;
    await im.decode();
    const c = document.createElement("canvas"), n = im.height;
    c.width = n * 2;
    c.height = n;
    const x = /** @type {CanvasRenderingContext2D} */ (c.getContext("2d", { willReadFrequently: true, colorSpace: "srgb" }));
    x.drawImage(im, 0, 0);
    const a = x.getImageData(0, 0, n, n).data, b = x.getImageData(n, 0, n, n).data, f = new Float32Array(n * n * 4);
    for (let i = 0; i < n * n; i++) f.set([(a[i * 4] * 256 + a[i * 4 + 1]) / 65535, (b[i * 4] * 256 + b[i * 4 + 1]) / 65535, a[i * 4 + 2] / 255, 1], i * 4);
    const t = /** @type {WebGLTexture} */ (gl.createTexture());
    gl.activeTexture(gl.TEXTURE7);
    gl.bindTexture(gl.TEXTURE_2D, t);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, n, n, 0, gl.RGBA, gl.FLOAT, f);
    for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE);
    for (const k of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, k, gl.LINEAR);
    return t;
  }
  const need = (/** @type {number} */ kg) => {
    let q = got.get(kg);
    if (!q) {
      q = Promise.all([load(`${base}sack-${kg}.webp`, true, gl.MIRRORED_REPEAT), cloth(kg)]).then(([pic, map]) => ({ pic, map }));
      got.set(kg, q);
    }
    return q;
  };
  const move = mover((v) => {
    S.change = ease(v);
    p.lp.wake();
  });
  let old = /** @type {WebGLTexture|null} */ (null);
  const ink = document.createElement("canvas");
  return {
    fit: p.fit,
    lp: p.lp,
    /** @param {5|25|50} kg */
    async set(kg) {
      const { pic, map } = await need(kg);
      bind(3, old ?? pic);
      bind(0, pic);
      bind(1, map);
      old = pic;
      S.jute = kg === 50 ? 1 : 0;
      p.lp.begin();
      move(0, 0);
      await move(1, 700);
    },
    /** Prints the sack. @param {string} brand @param {string[]} small @param {boolean} jute */
    print(brand, small, jute) {
      ink.width = 1024;
      ink.height = 1660;
      const x = /** @type {CanvasRenderingContext2D} */ (ink.getContext("2d"));
      const one = jute ? "#1d1a16" : "#b3150f", two = jute ? "#7a1712" : "#123a7a", F = "Khand, 'Nirmala UI', 'Arial Narrow', sans-serif";
      x.clearRect(0, 0, 1024, 1660);
      x.textAlign = "center";
      x.fillStyle = one;
      const words = brand.split(/\s+/).filter(Boolean);
      /** @type {string[]} */
      let L = [brand];
      if (words.length > 1 && brand.length > 8) {
        const k = words.reduce((b, _, i) => { const a = words.slice(0, i).join(" ").length, c = words.slice(i).join(" ").length; return i && Math.max(a, c) < b.m ? { m: Math.max(a, c), i } : b; }, { m: 1e9, i: 1 }).i;
        L = [words.slice(0, k).join(" "), words.slice(k).join(" ")];
      }
      let s = 330;
      do {
        s -= 8;
        x.font = `700 ${s}px ${F}`;
      } while (s > 60 && Math.max(...L.map((l) => x.measureText(l).width)) > 560);
      const top = 470 + (L.length === 1 ? s * 0.4 : 0);
      L.forEach((l, i) => x.fillText(l, 512, top + s * 0.72 + i * s * 0.86));
      const y = top + s * (0.86 * L.length) + 40;
      x.fillRect(242, y, 540, 10);
      x.fillStyle = two;
      x.font = `700 80px ${F}`;
      x.fillText(small[0], 512, y + 104);
      x.font = `600 66px ${F}`;
      x.fillText(small[1], 512, y + 188);
      x.fillText(small[2], 512, y + 264);
      // an ear of rice above the name
      x.strokeStyle = x.fillStyle = two;
      x.lineWidth = 8;
      x.beginPath();
      x.moveTo(512, 440);
      x.quadraticCurveTo(520, 330, 470, 250);
      x.stroke();
      for (let i = 0; i < 9; i++) {
        const q = i / 9, ax = 512 - 42 * q * q, ay = 420 - 175 * q;
        for (const d of [-1, 1]) {
          x.save();
          x.translate(ax, ay);
          x.rotate(d * 0.75 - q * 0.3);
          x.beginPath();
          x.ellipse(0, -34, 11, 30, 0, 0, 7);
          x.fill();
          x.restore();
        }
      }
      bind(2, put(ink, true));
      p.lp.wake();
    },
  };
}
/** @param {HTMLCanvasElement} canvas @param {string} base @param {"d"|"p"} k */
export function makeLoad(canvas, base, k) {
  const S = { n: 0, kind: 0 };
  const p = plate(canvas, LOAD, ({ gl, u }) => {
    gl.uniform1f(u("n"), S.n);
    gl.uniform1f(u("kind"), S.kind);
  });
  if (!p) return null;
  const { gl, bind, load } = p, M = gl.MIRRORED_REPEAT;
  const move = mover((v) => {
    S.n = v;
    p.lp.wake();
  });
  return {
    fit: p.fit,
    lp: p.lp,
    async start() {
      const L = await Promise.all([load(`${base}box-0-${k}.webp`, true, M), load(`${base}box-50-${k}.webp`, true, M), load(`${base}order-50-${k}.webp`, false, gl.CLAMP_TO_EDGE, true), load(`${base}box-25-${k}.webp`, true, M), load(`${base}order-25-${k}.webp`, false, gl.CLAMP_TO_EDGE, true)]);
      L.forEach((t, i) => bind(i, t));
      p.lp.begin();
    },
    /** @param {5|25|50} kg */
    kind(kg) {
      S.kind = kg === 50 ? 0 : 1;
      p.lp.wake();
    },
    /** Sack by sack, from the far end to the door. */
    async fill(ms = 3600) {
      await move(0, 0);
      return move(1, ms);
    },
    done: () => move(1, 0),
  };
}
/** @param {HTMLCanvasElement} canvas @param {string} base @param {"d"|"p"} k @param {number} line where the sea starts in the picture */
export function makeShip(canvas, base, k, line) {
  const S = { n: 1 };
  const p = plate(canvas, SHIP, ({ gl, u }) => {
    gl.uniform1f(u("n"), S.n);
    gl.uniform1f(u("line"), line);
    gl.uniform1f(u("glow"), 1);
  });
  if (!p) return null;
  const { gl, bind, load } = p;
  const move = mover((v) => {
    S.n = v;
    p.lp.wake();
  }, 1);
  return {
    fit: p.fit,
    lp: p.lp,
    async start() {
      bind(0, await load(`${base}ship-${k}.webp`, true, gl.MIRRORED_REPEAT));
      bind(1, await load(`${base}mine-${k}.webp`, false, gl.CLAMP_TO_EDGE, true));
      p.lp.begin();
    },
    boxes: (/** @type {number} */ n) => move(n, 600),
  };
}
