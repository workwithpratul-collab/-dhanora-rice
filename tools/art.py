"""Turns the finished pictures into the ones the site uses. python3 tools/art.py <folder of renders>"""
import gzip, os, sys
import numpy as np
from PIL import Image
S = sys.argv[1]; O = "public/art"; os.makedirs(O, exist_ok=True); n = 0
for f in sorted(os.listdir(S)):
    if not f.endswith(".webp") or f.endswith("-uv.webp") or not f.startswith(("rice-", "yard-", "goods-", "paddy-")): continue
    im = Image.open(f"{S}/{f}").convert("RGB"); w = 1920 if f.endswith("-d.webp") else 860
    if "parboiled" in f:   # parboiled rice is a touch warmer than the render: only the grains, never the green behind them
        x = np.asarray(im).astype(np.float32); m = np.clip((x[..., 0] - x[..., 1] + 14) / 24, 0, 1)[..., None]; im = Image.fromarray(np.clip(x * (1 + m * (np.array([1.045, .955, .93], np.float32) - 1)), 0, 255).astype(np.uint8))
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width != w else im; q = 80 if f.startswith(("rice", "paddy")) else 84; im.save(f"{O}/{f}", quality=q, method=6); n += 1
for k in "dp":
    p = f"{S}/goods-sacks-{k}-uv.png"
    if not os.path.exists(p): continue
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.uint32); h, w = a.shape[0], a.shape[1] // 2; L, R = a[:, :w], a[:, w:]; idm = np.rint(L[..., 2] / 85).astype(np.uint8); u = (L[..., 0] << 8 | L[..., 1]).astype(np.uint16); v = (R[..., 0] << 8 | R[..., 1]).astype(np.uint16)
    m = (idm > 0) & (u > 65535 * .14) & (u < 65535 * .86) & (v > 65535 * .12) & (v < 65535 * .88); at = np.flatnonzero(m).astype(np.uint32); d = lambda x: np.diff(x, prepend=x.dtype.type(0)).astype(x.dtype)
    b = np.array([w, h, len(at)], np.uint32).tobytes() + d(at).tobytes() + d(u[m]).tobytes() + d(v[m]).tobytes() + idm[m].tobytes(); open(f"{O}/sacks-{k}.bin", "wb").write(gzip.compress(b, 9)); print(k, w, h, len(at), os.path.getsize(f"{O}/sacks-{k}.bin") // 1024, "KB")
print(n, "pictures")
