"""The Blender pictures were made in a green studio. This turns the studio into the red of a gamcha and leaves rice, sacks and steel alone.
python3 tools/red.py <folder with the green pictures>"""
import glob, os, sys
import numpy as np
from PIL import Image
RED = np.array([.455, .098, .115])
def red(src, out):
    a = np.asarray(Image.open(src).convert("RGB")).astype(float) / 255
    g = a[..., 1]; sat = (g - a[..., 0]) / np.maximum(g, .04)  # the studio is strongly green, a white sack in shade only a little
    m = np.clip((sat - .3) * 7, 0, 1) * np.clip((g - .03) * 60, 0, 1)
    L = (a * [.25, .6, .15]).sum(2); h = L.shape[0] // 4; w = m[:h] > .95; base = np.median(L[:h][w]) if w.sum() > 500 else .3  # the wall at the top is always the same red
    r = L / base; r = np.where(r > 1, 1 + np.tanh((r - 1) * .45) * .62, r); wall = RED * r[..., None]
    grey = L[..., None] * np.array([1.04, .98, .95]); spill = np.clip((a[..., 1] - a[..., 0]) * 9, 0, 1)[..., None] * (1 - m[..., None])
    Image.fromarray((np.clip((a * (1 - spill) + grey * spill) * (1 - m[..., None]) + wall * m[..., None], 0, 1) * 255).astype("uint8")).save(out, quality=85, method=6)
if __name__ == "__main__":
    for f in sorted(glob.glob(sys.argv[1] + "/*.webp")): red(f, "public/art/" + os.path.basename(f))
