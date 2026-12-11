"""Ảnh chia sẻ Facebook 1200 x 630 cho từng bài, mỗi ngôn ngữ một ảnh (cần rsvg-convert và font Space Grotesk).
Chạy sau covers.py: python3 og.py
"""
import html
import os
import re
import subprocess
import textwrap

from build import POSTS, T, ROOT

IMG = os.path.join(ROOT, "static", "img")
OUT = os.path.join(ROOT, "static", "og")


def make(p, lang):
    cover = open(os.path.join(IMG, p.get("img_" + lang, p["img"]) + ".svg"), encoding="utf-8").read()
    cover = re.sub(r'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"',
                   '<svg viewBox="0 0 1600 900" x="0" y="0" width="1200" height="630" preserveAspectRatio="xMidYMid slice"', cover, count=1)
    title = p[lang]["title"]
    lines = textwrap.wrap(title, 19 if len(title) <= 32 else (24 if lang == "vi" else 26))
    size = 58 if len(lines) <= 3 else 48
    lh = size * 1.14
    y0 = 315 - (len(lines) - 1) * lh / 2 + 10
    tl = "".join(f'<text x="70" y="{y0 + i * lh:.0f}" font-family="Space Grotesk Light, Space Grotesk, DejaVu Sans" '
                 f'font-weight="700" font-size="{size}" fill="#F2F5FA">{html.escape(s)}</text>' for i, s in enumerate(lines))
    kick = f'{T[lang]["site"].upper()} · {p["code"]}'
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs><linearGradient id="ov" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0B1020" stop-opacity=".94"/>
<stop offset=".5" stop-color="#0B1020" stop-opacity=".7"/><stop offset="1" stop-color="#0B1020" stop-opacity="0"/></linearGradient></defs>
{cover}<rect width="1200" height="630" fill="url(#ov)"/>
<rect x="70" y="{y0 - size - 62:.0f}" width="6" height="26" fill="#FFB454"/>
<text x="88" y="{y0 - size - 42:.0f}" font-family="DejaVu Sans Mono" font-size="20" letter-spacing="2" fill="#FFB454">{html.escape(kick)}</text>
{tl}
<text x="70" y="568" font-family="DejaVu Sans Mono" font-size="22" fill="#35E0C2">signals2099.com</text>
<text x="1130" y="568" text-anchor="end" font-family="DejaVu Sans" font-size="22" fill="#C5CEE3">Sunny Kepler</text>
</svg>"""
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, f"{p['img']}-{lang}.svg")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(svg)
    png = tmp[:-4] + ".png"
    subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", tmp, "-o", png], check=True)
    subprocess.run(["convert", png, "-strip", "-quality", "86", png[:-4] + ".jpg"], check=True)
    os.remove(tmp)
    os.remove(png)
    return png[:-4] + ".jpg"


if __name__ == "__main__":
    for p in POSTS:
        for lang in ("vi", "en"):
            print(make(p, lang))
