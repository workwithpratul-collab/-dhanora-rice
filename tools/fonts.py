"""Cuts the fonts down to the letters this site uses. Run it again after changing words.
python3 tools/fonts.py <folder with the @fontsource-variable packages>   (needs: pip install fonttools brotli)"""
import json, os, subprocess, sys
S = sys.argv[1]; words = "".join("".join(v.values()) for v in json.load(open("src/data/words.json", encoding="utf8")).values())
hindi = ",".join(f"U+{ord(c):04X}" for c in sorted(set(words)) if 0x900 <= ord(c) <= 0x97F) + ",U+200C,U+200D"; latin = "U+0020-007E,U+00A0-00FF,U+0152-0153,U+2013-2014,U+2018-201D,U+2026,U+202F"
for name, src, codes in (("anek-en", "anek-latin/files/anek-latin-latin-wght-normal", latin), ("anek-hi", "anek-devanagari/files/anek-devanagari-devanagari-wght-normal", hindi), ("readex-ar", "readex-pro/files/readex-pro-arabic-wght-normal", "U+0600-06FF,U+200C-200F")):
    out = f"src/fonts/{name}.woff2"; subprocess.run(["pyftsubset", f"{S}/{src}.woff2", f"--unicodes={codes}", "--flavor=woff2", "--layout-features=*", "--no-hinting", f"--output-file={out}"], check=True); print(out, os.path.getsize(out) // 1024, "KB")
