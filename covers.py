"""Vẽ ảnh minh họa SVG cùng một phong cách cho trang Tín Hiệu Từ 2099.

Bảng màu cố định: nền #0B1020, xanh ngọc #35E0C2, hổ phách #FFB454.
Chạy: python3 covers.py  (ghi vào static/img/)
"""
import math
import os
import random

BG, BG2, TEAL, AMBER = "#0B1020", "#121A31", "#35E0C2", "#FFB454"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "img")


def stars(rng, n, w, h, ymax=None, amber_every=17):
    ymax = ymax or h
    out = []
    for i in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, ymax)
        r = rng.choice([0.7, 0.9, 1.1, 1.4, 1.8])
        o = rng.uniform(0.25, 0.9)
        c = AMBER if i % amber_every == 0 else "#DDE7FF"
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" opacity="{o:.2f}"/>')
    return "".join(out)


def ridge(rng, w, base, amp, step, seed_shift=0):
    pts, x = [], 0
    while x <= w + step:
        y = base - amp * (0.5 + 0.5 * math.sin((x + seed_shift) / 170.0)) - rng.uniform(0, amp * 0.45)
        pts.append(f"{x:.0f},{y:.0f}")
        x += step
    return "M0,900 L" + " L".join(pts) + f" L{w},900 Z"


def defs_common():
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060914"/>'
            f'<stop offset=".7" stop-color="{BG}"/><stop offset="1" stop-color="{BG2}"/></linearGradient>'
            f'<radialGradient id="glowT" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{TEAL}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="glowA" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMBER}" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>'
            '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
            '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#fff" opacity=".035"/></pattern>')


def svg(w, h, defs, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title><defs>{defs_common()}{defs}</defs>'
            f'<rect width="{w}" height="{h}" fill="url(#sky)"/>{body}'
            f'<rect width="{w}" height="{h}" fill="url(#scan)"/></svg>')


def dish(cx, cy, s=1.0, ang=-32):
    """Ăng ten chảo thu tín hiệu, mặt chảo hướng lên trời."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-14 0 L-60 120 M14 0 L60 120 M0 0 L0 120" stroke="#1C2847" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-90" y="116" width="180" height="16" rx="4" fill="#141D38"/>'
            f'<g transform="rotate({ang})">'
            f'<path d="M-150 -40 Q0 70 150 -40 Z" fill="#101833" stroke="{TEAL}" stroke-width="3" stroke-opacity=".8"/>'
            f'<ellipse cx="0" cy="-40" rx="150" ry="20" fill="#0D1530" stroke="{TEAL}" stroke-width="3"/>'
            f'<path d="M-150 -40 Q0 70 150 -40" fill="none" stroke="{TEAL}" stroke-opacity=".25" stroke-width="1.5" transform="scale(.66 .8) translate(0 -10)"/>'
            f'<path d="M0 14 L0 -150 M-60 -36 L0 -150 M60 -36 L0 -150" stroke="#2A3A63" stroke-width="5"/>'
            f'<circle cx="0" cy="-156" r="30" fill="url(#glowA)"/><circle cx="0" cy="-156" r="9" fill="{AMBER}"/>'
            '</g></g>')


def arcs(cx, cy, ang, n=5, r0=70, gap=58, color=TEAL):
    out = []
    for i in range(n):
        r = r0 + i * gap
        a1, a2 = math.radians(ang - 28), math.radians(ang + 28)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        op = 0.85 - i * 0.15
        out.append(f'<path d="M{x1:.0f} {y1:.0f} A{r} {r} 0 0 1 {x2:.0f} {y2:.0f}" fill="none" stroke="{color}" '
                   f'stroke-width="{4 - i * 0.5:.1f}" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(out)


def hero():
    rng = random.Random(2099)
    w, h = 1600, 900
    body = (stars(rng, 260, w, h, ymax=640)
            + f'<circle cx="1180" cy="300" r="420" fill="url(#glowT)"/>'
            + f'<path d="{ridge(rng, w, 720, 140, 40, 90)}" fill="#0E1631"/>'
            + f'<path d="{ridge(rng, w, 800, 90, 30, 400)}" fill="#0A1024"/>'
            + dish(1160, 610, 1.15)
            + arcs(1065, 458, -122, n=6, r0=80, gap=62)
            + f'<path d="M0 860 L{w} 860" stroke="{TEAL}" stroke-opacity=".12"/>')
    return svg(w, h, "", body, "Ăng ten chảo trên đỉnh núi nhận tín hiệu từ bầu trời sao")


def story_mirror():
    """Truyện TH-2099/001: hành lang máy chủ trong lòng núi, sàn bóng như tấm gương, người kỹ sư cầm đèn."""
    rng = random.Random(11)
    w, h = 1600, 900
    vx, vy = 800, 420          # điểm tụ
    floor_y = 640              # mép dưới dãy máy gần nhất
    parts, refl = [], []

    def rack(side, i):
        """Một tủ máy ở vách trái (side=-1) hoặc phải (side=1), độ sâu i."""
        s0, s1 = 1 / (1 + i * 0.55), 1 / (1 + (i + 0.78) * 0.55)
        def pt(s, dy):
            return vx + side * 640 * s, vy + dy * s
        x0t, y0t = pt(s0, -330); x0b, y0b = pt(s0, floor_y - vy)
        x1t, y1t = pt(s1, -330); x1b, y1b = pt(s1, floor_y - vy)
        g = [f'<path d="M{x0t:.0f} {y0t:.0f} L{x1t:.0f} {y1t:.0f} L{x1b:.0f} {y1b:.0f} L{x0b:.0f} {y0b:.0f} Z" '
             f'fill="#0E1834" stroke="#25395F" stroke-width="{max(0.6, 2 * s0):.1f}"/>']
        rows, cols = 9, 5
        for r in range(rows):
            for c in range(cols):
                u = (c + 0.5) / cols
                v = (r + 0.6) / (rows + 0.4)
                s = s0 + (s1 - s0) * u
                x, y = pt(s, -330 + v * (floor_y - vy + 330))
                on = rng.random() < 0.6
                col = AMBER if rng.random() < 0.13 else TEAL
                ww, hh = 16 * s, 5 * s
                g.append(f'<rect x="{x - ww / 2:.1f}" y="{y:.1f}" width="{ww:.1f}" height="{hh:.1f}" rx="{hh / 3:.1f}" '
                         f'fill="{col}" opacity="{0.95 if on else 0.15}"/>')
        return "".join(g)

    for i in range(6, -1, -1):
        for side in (-1, 1):
            parts.append(rack(side, i))
    racks = "".join(parts)
    defs = (f'<linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1631"/>'
            f'<stop offset="1" stop-color="#05080F"/></linearGradient>'
            '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/>'
            '<stop offset=".7" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="m"><rect x="0" y="{floor_y}" width="{w}" height="{h - floor_y}" fill="url(#fade)"/></mask>'
            f'<radialGradient id="beam" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(800 600) scale(520 260)">'
            f'<stop offset="0" stop-color="{AMBER}" stop-opacity=".45"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="scr" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{TEAL}" stop-opacity=".9"/>'
            f'<stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>')
    # trần và vách xa
    ceil = f'<path d="M0 0 L{w} 0 L{vx + 640 * 0.2:.0f} {vy - 330 * 0.2:.0f} L{vx - 640 * 0.2:.0f} {vy - 330 * 0.2:.0f} Z" fill="#070B18"/>'
    lines = "".join(f'<path d="M{vx} {vy} L{x} 0" stroke="{TEAL}" stroke-opacity=".08" stroke-width="2"/>' for x in range(0, w + 1, 200))
    floor = f'<path d="M0 {floor_y} L{w} {floor_y} L{w} {h} L0 {h} Z" fill="url(#fl)"/>'
    grid = "".join(f'<path d="M{vx} {vy} L{x} {h}" stroke="{TEAL}" stroke-opacity=".07"/>' for x in range(-800, w + 801, 160))
    screen = (f'<circle cx="{vx}" cy="{vy - 10}" r="120" fill="url(#scr)" opacity=".55"/>'
              f'<rect x="{vx - 46}" y="{vy - 44}" width="92" height="64" rx="6" fill="#06231E" stroke="{TEAL}" stroke-width="3"/>'
              f'<path d="M{vx - 30} {vy - 18} l12 10 l-12 10" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linecap="round"/>'
              f'<rect x="{vx - 8}" y="{vy + 2}" width="22" height="5" fill="{TEAL}"/>')
    person = ('<g transform="translate(800 642)">'
              '<ellipse cx="0" cy="118" rx="70" ry="10" fill="#000" opacity=".5"/>'
              '<circle cx="0" cy="-2" r="20" fill="#04070E"/>'
              '<path d="M-30 24 Q0 10 30 24 L34 118 L-34 118 Z" fill="#04070E"/>'
              f'<circle cx="26" cy="54" r="7" fill="{AMBER}"/></g>')
    body = (stars(rng, 40, w, 160) + ceil + lines
            + f'<rect x="0" y="0" width="{w}" height="{floor_y}" fill="url(#glowT)" opacity=".25"/>'
            + racks + screen + floor + grid
            + f'<g mask="url(#m)"><g transform="translate(0 {2 * floor_y}) scale(1 -1)">{racks}{screen}</g></g>'
            + f'<path d="M0 {floor_y} L{w} {floor_y}" stroke="{TEAL}" stroke-opacity=".35"/>'
            + f'<path d="M800 690 L700 {vy} L900 {vy} Z" fill="url(#beam)" opacity=".6"/>'
            + person)
    return svg(w, h, defs, body, "Hành lang máy chủ trong lòng núi còn sáng đèn, sàn bóng như tấm gương, một kỹ sư cầm đèn đứng nhìn màn hình cuối hành lang")


def first_signal():
    """TH-2099/000: tín hiệu đi xuyên bức tường thời gian, từ 2099 (phải) về 2026 (trái)."""
    rng = random.Random(0)
    w, h = 1600, 900
    cy = 450
    bricks = []
    for r in range(0, 18):
        y = r * 50
        off = 0 if r % 2 == 0 else 40
        for c in range(-1, 3):
            x = 700 + off + c * 80
            if 700 <= x <= 860:
                bricks.append(f'<rect x="{x}" y="{y + 2}" width="76" height="46" rx="3" fill="#121C38" stroke="#22345E"/>')
    wall = (f'<rect x="700" y="0" width="200" height="{h}" fill="#0C142B"/>' + "".join(bricks)
            + f'<path d="M790 0 L770 180 L812 300 L780 {cy} L820 600 L788 760 L806 {h}" fill="none" stroke="{TEAL}" stroke-width="3" opacity=".75"/>'
            + f'<path d="M790 0 L770 180 L812 300 L780 {cy} L820 600 L788 760 L806 {h}" fill="none" stroke="{TEAL}" stroke-width="14" opacity=".2" filter="url(#blur)"/>')
    def wave(x0, x1, amp, freq, color, sw, op):
        pts = []
        for x in range(x0, x1 + 1, 6):
            pts.append(f"{x},{cy + amp * math.sin((x - x0) / freq):.1f}")
        return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{op}" stroke-linejoin="round"/>'
    right = wave(900, 1600, 120, 34, AMBER, 4, .95) + wave(900, 1600, 120, 34, AMBER, 14, .25)
    left = wave(0, 700, 38, 34, TEAL, 4, .95) + wave(0, 700, 38, 34, TEAL, 14, .25)
    labels = (f'<text x="1480" y="240" fill="{AMBER}" font-family="DejaVu Sans Mono, monospace" font-size="56" text-anchor="end" opacity=".9">2099</text>'
              f'<text x="120" y="240" fill="{TEAL}" font-family="DejaVu Sans Mono, monospace" font-size="56" opacity=".9">2026</text>')
    noise = "".join(f'<rect x="{rng.uniform(910, 1580):.0f}" y="{rng.uniform(250, 650):.0f}" width="{rng.choice([2, 3, 4])}" '
                    f'height="{rng.choice([2, 3])}" fill="{AMBER}" opacity="{rng.uniform(.2, .7):.2f}"/>' for _ in range(90))
    body = (stars(rng, 180, w, h) + f'<circle cx="1250" cy="{cy}" r="420" fill="url(#glowA)" opacity=".35"/>'
            + f'<circle cx="350" cy="{cy}" r="380" fill="url(#glowT)" opacity=".6"/>'
            + noise + right + left + wall + labels)
    return svg(w, h, "", body, "Sóng tín hiệu từ năm 2099 đi xuyên qua vết nứt của bức tường thời gian về năm 2026")


def pred_body():
    """Dự đoán DD-01: nhịp tim chuyển thành dòng thời gian 2030 đến 2075, giữa các tế bào."""
    rng = random.Random(7)
    w, h = 1600, 900
    cells = []
    for _ in range(14):
        cx, cy, r = rng.uniform(80, 1520), rng.uniform(80, 820), rng.uniform(40, 150)
        cells.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="none" stroke="{TEAL}" stroke-opacity=".12" stroke-width="2"/>'
                     f'<circle cx="{cx + r * .2:.0f}" cy="{cy - r * .15:.0f}" r="{r * .28:.0f}" fill="{TEAL}" opacity=".06"/>')
    bots = []
    for _ in range(26):
        x, y, s = rng.uniform(60, 1540), rng.uniform(60, 840), rng.uniform(5, 10)
        pts = " ".join(f"{x + s * math.cos(math.radians(60 * k)):.1f},{y + s * math.sin(math.radians(60 * k)):.1f}" for k in range(6))
        bots.append(f'<polygon points="{pts}" fill="none" stroke="{AMBER}" stroke-opacity=".55" stroke-width="1.6"/>')
    # nhịp tim
    y0 = 470
    ecg = f"M0 {y0} L180 {y0} L215 {y0 - 30} L240 {y0} L270 {y0} L295 {y0 + 40} L330 {y0 - 210} L365 {y0 + 90} L395 {y0} L470 {y0} L1600 {y0}"
    ticks = []
    for i, yr in enumerate(range(2030, 2080, 5)):
        x = 520 + i * 112
        big = yr in (2030, 2075)
        ticks.append(f'<circle cx="{x}" cy="{y0}" r="{16 if big else 11}" fill="url(#glowA)"/>'
                     f'<circle cx="{x}" cy="{y0}" r="{7 if big else 5}" fill="{AMBER}"/>'
                     f'<text x="{x}" y="{y0 + 48 if i % 2 == 0 else y0 - 30}" fill="#C9D3EA" font-family="DejaVu Sans Mono, monospace" '
                     f'font-size="22" text-anchor="middle" opacity=".85">{yr}</text>')
    body = ("".join(cells) + stars(rng, 60, w, h)
            + f'<circle cx="330" cy="{y0 - 60}" r="300" fill="url(#glowT)"/>'
            + f'<path d="{ecg}" fill="none" stroke="{TEAL}" stroke-width="10" opacity=".35" filter="url(#blur)"/>'
            + f'<path d="{ecg}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-linejoin="round"/>'
            + "".join(bots) + "".join(ticks))
    return svg(w, h, "", body, "Đường nhịp tim chuyển thành dòng thời gian từ năm 2030 đến 2075 giữa các tế bào")


def pred_money():
    """Dự đoán DD-02: lá số trăm năm, quỹ đạo các hành tinh, đồng xu mặt đồng hồ, dòng thời gian 2035 đến 2099."""
    rng = random.Random(11)
    w, h = 1600, 900
    cx, cy = 1060, 370
    orbits, planets = [], []
    for i, (r, ang, pr, col) in enumerate(((140, 200, 7, "#DDE7FF"), (215, 320, 12, AMBER), (290, 35, 10, AMBER),
                                            (365, 250, 9, TEAL), (440, 120, 8, TEAL))):
        orbits.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .42:.0f}" fill="none" stroke="#3A4A75" '
                      f'stroke-width="1.6" stroke-dasharray="{"6 8" if i % 2 else "2 0"}" opacity=".8"/>')
        px, py = cx + r * math.cos(math.radians(ang)), cy + r * .42 * math.sin(math.radians(ang))
        planets.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{pr * 2.6:.0f}" fill="url(#glowA)"/>'
                       f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{pr}" fill="{col}"/>')
        if i == 2:  # Thổ tinh có vành
            planets.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{pr * 2.1:.0f}" ry="{pr * .6:.0f}" fill="none" '
                           f'stroke="{AMBER}" stroke-width="2" transform="rotate(-18 {px:.0f} {py:.0f})"/>')
    # vòng hoàng đạo chia 12 cung
    zod = [f'<circle cx="{cx}" cy="{cy}" r="520" fill="none" stroke="{TEAL}" stroke-opacity=".18" stroke-width="2"/>',
           f'<circle cx="{cx}" cy="{cy}" r="560" fill="none" stroke="{TEAL}" stroke-opacity=".12" stroke-width="1"/>']
    for k in range(12):
        a = math.radians(k * 30)
        zod.append(f'<line x1="{cx + 520 * math.cos(a):.0f}" y1="{cy + 520 * math.sin(a):.0f}" '
                   f'x2="{cx + 560 * math.cos(a):.0f}" y2="{cy + 560 * math.sin(a):.0f}" stroke="{TEAL}" stroke-opacity=".3" stroke-width="2"/>')
    # đồng xu mặt đồng hồ ở tâm
    ticks = "".join(f'<line x1="{cx + 52 * math.cos(math.radians(t * 30)):.1f}" y1="{cy + 52 * math.sin(math.radians(t * 30)):.1f}" '
                    f'x2="{cx + 62 * math.cos(math.radians(t * 30)):.1f}" y2="{cy + 62 * math.sin(math.radians(t * 30)):.1f}" '
                    f'stroke="#2B1B00" stroke-width="4" stroke-linecap="round"/>' for t in range(12))
    coin = (f'<circle cx="{cx}" cy="{cy}" r="170" fill="url(#glowA)"/>'
            f'<circle cx="{cx}" cy="{cy}" r="74" fill="{AMBER}"/><circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="#2B1B00" stroke-width="2" opacity=".5"/>'
            + ticks +
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 44}" stroke="#2B1B00" stroke-width="6" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx + 32}" y2="{cy + 14}" stroke="#2B1B00" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="#2B1B00"/>')
    # sao chổi
    comet = (f'<path d="M300 150 L560 250" stroke="{TEAL}" stroke-width="14" stroke-linecap="round" opacity=".18" filter="url(#blur)"/>'
             f'<path d="M330 162 L560 250" stroke="#DDE7FF" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
             f'<circle cx="562" cy="251" r="22" fill="url(#glowT)"/><circle cx="562" cy="251" r="6" fill="#F2F5FA"/>')
    # dòng thời gian 7 cánh cổng
    y0 = 680
    yrs = (2035, 2045, 2055, 2065, 2075, 2085, 2099)
    tl = [f'<line x1="80" y1="{y0}" x2="1520" y2="{y0}" stroke="{TEAL}" stroke-width="3" opacity=".7"/>']
    for i, yr in enumerate(yrs):
        x = 140 + i * 220
        last = yr == 2099
        tl.append(f'<rect x="{x - 15}" y="{y0 - 40}" width="30" height="40" rx="15" fill="none" stroke="{AMBER}" stroke-width="2.5" opacity=".9"/>'
                  f'<circle cx="{x}" cy="{y0}" r="{18 if last else 12}" fill="url(#glowA)"/>'
                  f'<circle cx="{x}" cy="{y0}" r="{8 if last else 5}" fill="{AMBER}"/>'
                  f'<text x="{x}" y="{y0 + 44}" fill="#C9D3EA" font-family="DejaVu Sans Mono, monospace" font-size="24" '
                  f'text-anchor="middle" opacity=".9">{yr}</text>')
    body = (stars(rng, 110, w, h, ymax=640) + "".join(zod) + "".join(orbits) + coin + "".join(planets) + comet + "".join(tl))
    return svg(w, h, "", body, "Lá số trăm năm: quỹ đạo các hành tinh quanh đồng xu mặt đồng hồ, sao chổi và dòng thời gian 2035 đến 2099")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("hero", hero), ("th-000", first_signal), ("th-001", story_mirror), ("dd-01", pred_body), ("dd-02", pred_money)):
        with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(fn())
        print(name, os.path.getsize(os.path.join(OUT, name + ".svg")))
