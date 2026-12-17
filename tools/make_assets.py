#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium dashboard, magenta hyperlink graph
as hero, yellow bridge edges, hubs/KPIs on the right. The GIF walks
the undirected route guestbook - home - archive - mirror.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NODES = [("archive", 6), ("blog", 4), ("home", 4), ("webring", 4), ("wiki", 4),
         ("forum", 3), ("mirror", 2), ("photos", 2), ("guestbook", 1), ("lost", 0)]
LINKS = [("home", "webring"), ("webring", "home"), ("webring", "forum"),
         ("webring", "blog"), ("forum", "blog"), ("blog", "wiki"),
         ("blog", "photos"), ("wiki", "archive"), ("wiki", "forum"),
         ("archive", "home"), ("archive", "wiki"), ("archive", "mirror"),
         ("photos", "archive"), ("mirror", "archive"), ("home", "guestbook")]
BRIDGES = {tuple(sorted(e)) for e in [("archive", "mirror"), ("guestbook", "home")]}
PATH = ["guestbook", "home", "archive", "mirror"]
MAGENTA, LIGHT, YELLOW = (217, 70, 239), (232, 121, 249), (250, 204, 21)


def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def frame(step=3, pulse=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (22, 5, 18))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(22 + int(14 * y / H), 5, 18 + int(16 * y / H)))
    d.ellipse([-200, -240, 420, 320], fill=(112, 26, 117, 70))
    d.ellipse([840, 440, 1380, 920], fill=(162, 28, 175, 55))
    d.rounded_rectangle([48, 34, 620, 92], 28, fill=(255, 255, 255, 18), outline=(240, 171, 252, 80))
    d.text((72, 50), "ARA 1398 · Internet Memory Explorer", font=font(25, True), fill=(253, 244, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 92], 28, fill=MAGENTA if i == 0 else (255, 255, 255, 20))
        d.text((x + 15, 52), lab, font=font(20, True), fill=(255, 255, 255) if i == 0 else (250, 232, 255))
    d.text((52, 116), "Hyperlink graph · hubs · bridges", font=font(30, True), fill=(253, 244, 255))
    # hero graph panel
    d.rounded_rectangle([48, 172, 730, 700], 32, fill=(255, 255, 255, 14), outline=(240, 171, 252, 70), width=2)
    cx, cy, R = 389, 436, 195
    pos = {}
    for i, (nid, deg) in enumerate(NODES):
        a = -math.pi / 2 + 2 * math.pi * i / len(NODES)
        pos[nid] = (cx + R * math.cos(a), cy + R * math.sin(a))
    on_path = {tuple(sorted((PATH[i], PATH[i + 1]))) for i in range(min(step, len(PATH) - 1))}
    for src, dst in LINKS:
        key = tuple(sorted((src, dst)))
        if key in on_path:
            color, width = (255, 255, 255, 255), 6
        elif key in BRIDGES:
            color, width = YELLOW + (240,), 5
        else:
            color, width = LIGHT + (150,), 3
        d.line([pos[src], pos[dst]], fill=color, width=width)
    labels = []
    for nid, deg in NODES:
        x, y = pos[nid]
        r = 15 + 3 * deg + (4 * pulse if nid in PATH[:step + 1] else 0)
        fill = (112, 26, 117) if deg == 0 else (YELLOW if nid in PATH[:step + 1] else MAGENTA)
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=3)
        labels.append((nid, deg, x, y + r + 6))
    for nid, deg, x, ly in labels:
        label = f"{nid} ({deg})"
        tw = d.textlength(label, font=font(16, True))
        d.rounded_rectangle([x - tw / 2 - 5, ly - 2, x + tw / 2 + 5, ly + 22], 8, fill=(22, 5, 18, 200))
        d.text((x - tw / 2, ly), label, font=font(16, True), fill=(250, 232, 255))
    # right column: KPIs + hubs + curiosity
    kpis = [("10", "NODES"), ("15", "HYPERLINKS"), ("2", "COMPONENTS"), ("0.1667", "DENSITY")]
    for i, (val, lab) in enumerate(kpis):
        x = 762 + (i % 2) * 196
        y = 172 + (i // 2) * 118
        d.rounded_rectangle([x, y, x + 182, y + 104], 22, fill=(255, 255, 255, 16), outline=(240, 171, 252, 60))
        d.text((x + 18, y + 14), lab, font=font(14, True), fill=(240, 171, 252))
        d.text((x + 18, y + 40), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([762, 418, 1140, 700], 26, fill=(255, 255, 255, 14), outline=(240, 171, 252, 60), width=2)
    d.text((788, 440), "Hubs", font=font(24, True), fill=(253, 244, 255))
    for i, (nid, deg) in enumerate(NODES[:4]):
        y = 486 + i * 40
        d.rounded_rectangle([788, y, 1114, y + 32], 14, fill=(217, 70, 239, 45))
        d.text((802, y + 5), nid, font=font(18, True), fill=(255, 255, 255))
        d.text((1052, y + 5), f"degree {deg}", font=font(17), fill=(240, 171, 252))
    route = " - ".join(PATH[:step + 1])
    d.text((788, 656), "route: " + route, font=font(14, True), fill=YELLOW)
    return img


def main():
    assets = os.path.join(ROOT, "assets")
    os.makedirs(assets, exist_ok=True)
    frame(step=3).save(os.path.join(assets, "print.png"))
    frames = [frame(step=s, pulse=p) for s in range(4) for p in (0.0, 1.0)]
    frames[0].save(os.path.join(assets, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=420, loop=0)
    print("wrote assets/print.png and assets/demo.gif")


if __name__ == "__main__":
    main()
