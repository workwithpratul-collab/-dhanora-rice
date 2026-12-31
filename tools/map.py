"""Draws the coastlines of the world once, small. Natural Earth 1:110m land, public domain.
python3 tools/map.py <ne_110m_land.geojson>"""
import json, math, sys
def p(lon, lat): return 1000 * (lon + 180) / 360, 500 - 1000 / (2 * math.pi) * math.log(math.tan(math.pi / 4 + math.radians(max(-62, min(78, lat))) / 2))
out = []
for f in json.load(open(sys.argv[1]))["features"]:
    g = f["geometry"]; P = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    for poly in P:
        for r in poly:
            if max(y for _, y in r) < -56: continue
            q = []
            for x, y in r:
                a = tuple(round(v, 1) for v in p(x, y))
                if not q or a != q[-1]: q.append(a)
            if len(q) > 3: out.append("M" + "L".join(f"{x:g} {y:g}" for x, y in q) + "Z")
open("src/data/land.js", "w").write("// Made by tools/map.py from Natural Earth (public domain).\nexport const LAND = \"" + "".join(out) + "\";\n"); print(sum(map(len, out)) // 1024, "KB")
