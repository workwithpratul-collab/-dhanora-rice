"""Takes finished renders into the site. python3 tools/rice/gather.py <folder of renders>   (needs: pip install pillow numpy)"""
import os, shutil, sys
import numpy as np
from PIL import Image
S = sys.argv[1]; L = "public/load"; G = "public/grain"; os.makedirs(L, exist_ok=True); os.makedirs(G, exist_ok=True)
def sky(a):   # the render's evening blue leans violet
    a = a.astype(np.float32) / 255; r, g, b = a[..., 0], a[..., 1], a[..., 2]; w = np.clip((b - np.maximum(r, g)) * 8, 0, 1); return (np.clip(np.stack([r * (1 - .22 * w), g * (1 + .05 * w), b], -1), 0, 1) * 255 + .5).astype(np.uint8)
for n in [f"box-{k}-{c}" for k in (0, 25, 50) for c in "dp"] + ["ship-d", "ship-p"] + [f"sack-{k}" for k in (5, 25, 50)]:
    if os.path.exists(f"{S}/{n}.webp"): Image.fromarray(sky(np.asarray(Image.open(f"{S}/{n}.webp").convert("RGB")))).save(f"{L}/{n}.webp", quality=84, method=6)
for k in (25, 50):
    for c in "dp":
        a = np.load(f"{S}/boxid-{k}-{c}.npz")["c"][..., 0].astype(np.float32); near = np.stack([np.roll(a, (i, j), (0, 1)) for i in range(-2, 3) for j in range(-2, 3)]); a = np.where(near.min(0) < .002, near.max(0), a)   # a half-covered edge belongs to the later sack, or it would show too early
        Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).convert("RGB").save(f"{L}/order-{k}-{c}.webp", lossless=True, method=6)
for c in "dp":
    a = np.load(f"{S}/shipid-{c}.npz")["c"][..., 0].astype(np.float32); i = np.round(np.clip(a, 0, 1) * 21); Image.fromarray((i / 21 * 255 + .5).astype(np.uint8)).convert("RGB").save(f"{L}/mine-{c}.webp", lossless=True, method=6)
for k in (5, 25, 50):   # where each point of the sack sits on the flat cloth: u on the left half, v on the right, 16 bits each
    a = np.load(f"{S}/sack-{k}-uv.npz")["c"].astype(np.float32)[::2, ::2]; m = np.clip(a[..., 2], 0, 1); q = np.where(m[..., None] > .02, a[..., :2] / np.maximum(m, .02)[..., None], 0)
    for _ in range(14):   # carry the numbers a little past the edge, so soft filtering never mixes in nothing
        e = m <= .02 if _ == 0 else e & (cnt == 0); w = np.where(e, 0, 1.)[..., None]; s = sum(np.roll(q * w, d, x) for d in (1, -1) for x in (0, 1)); cnt = sum(np.roll(w, d, x) for d in (1, -1) for x in (0, 1))[..., 0]; q = np.where((e & (cnt > 0))[..., None], s / np.maximum(cnt, 1)[..., None], q)
    v = (np.clip(q, 0, 1) * 65535 + .5).astype(np.uint16); H = v.shape[0]; o = np.zeros((H, H * 2, 3), np.uint8)
    for j in (0, 1): o[:, H * j:H * (j + 1), 0] = v[..., j] >> 8; o[:, H * j:H * (j + 1), 1] = v[..., j] & 255
    o[:, :H, 2] = (m * 255).astype(np.uint8); Image.fromarray(o).save(f"{L}/cloth-{k}.webp", lossless=True, method=6)
g = Image.open(f"{S}/grains.png").convert("RGBA"); a = np.asarray(g).copy(); al = a[..., 3:4] / 255.; rgb = a[..., :3].astype(np.float32); mean = rgb[a[..., 3] > 250].mean(0); a[..., :3] = np.where(al > .5, rgb, mean); Image.fromarray(a).save(f"{G}/grains.webp", quality=90, alpha_quality=95, exact=True, method=6)
n = np.asarray(Image.open(f"{S}/grains-n-raw.png").convert("RGB")).copy(); n[a[..., 3] < 8] = (128, 128, 255); Image.fromarray(n).save(f"{G}/faces.webp", quality=95, method=6)
for d in (L, G): print(d, {f: os.path.getsize(f"{d}/{f}") // 1024 for f in sorted(os.listdir(d))})
