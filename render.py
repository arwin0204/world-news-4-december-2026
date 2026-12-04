#!/usr/bin/env python3
"""Draw the front page for Friday, 4 December 2026.

Everything is drawn with Pillow vector shapes and text -- no external
images, no network. Deterministic: same bytes on every run.
Run:  python3 render.py [out.png]
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 28)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
LIGHT = (233, 228, 214)
BLUE = (36, 90, 150)
TEAL = (16, 110, 110)
ORANGE = (196, 94, 20)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 17)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 24


def headline(draw, x, y, max_w, text, size=30):
    f = font(SERIF, size)
    return para(draw, x, y, max_w, text, f, leading=1.12)


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def box(draw, x, y, w, h, fill=(255, 255, 255), outline=INK, width=2):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)


def skyline(draw, x, y, w, h):
    """Damaged city skyline: dark blocks, one leaning, smoke."""
    draw.rectangle([x, y + h - 4, x + w, y + h], fill=NAVY)
    blocks = [(0, 52, 46, 96), (52, 30, 44, 96), (102, 62, 40, 96),
              (148, 40, 48, 96), (202, 58, 42, 96), (250, 34, 44, 96)]
    for bx, by, bw, bh in blocks:
        draw.rectangle([x + bx, y + by, x + bx + bw, y + h - 4], fill=NAVY)
        for wy in range(y + by + 10, y + h - 12, 16):
            for wx in range(x + bx + 8, x + bx + bw - 8, 14):
                draw.rectangle([wx, wy, wx + 6, wy + 8], fill=GOLD)
    # smoke + flame over the mall block
    draw.ellipse([x + 210, y + 8, x + 250, y + 34], fill=(120, 120, 118))
    draw.ellipse([x + 228, y - 2, x + 258, y + 20], fill=(150, 150, 146))
    draw.polygon([(x + 262, y + 34), (x + 272, y + 12), (x + 282, y + 34)],
                 fill=ORANGE)


def chart_down(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    for gy in range(4):
        yy = y + 12 + gy * (h - 24) // 3
        draw.line([(x + 10, yy), (x + w - 10, yy)], fill=(220, 220, 214), width=1)
    pts = [(x + 12, y + 18), (x + 50, y + 30), (x + 88, y + 26),
           (x + 126, y + 52), (x + 164, y + 48), (x + 202, y + 78),
           (x + 240, y + 92), (x + w - 12, y + h - 14)]
    draw.line(pts, fill=RED, width=5, joint="curve")
    for px, py in pts[::2]:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
    draw.text((x + 12, y + h - 26), "-14%", font=font(SANS_B, 26), fill=RED)


def parliament(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    # dome
    draw.pieslice([x + w // 2 - 52, y + 8, x + w // 2 + 52, y + 78],
                  180, 360, fill=TEAL)
    draw.rectangle([x + w // 2 - 4, y + 2, x + w // 2 + 4, y + 14], fill=GOLD)
    draw.rectangle([x + 28, y + 62, x + w - 28, y + h - 14], fill=TEAL)
    for i in range(5):
        cx = x + 48 + i * 44
        draw.rectangle([cx, y + 74, cx + 18, y + h - 14], fill=(255, 255, 255))


def sun_waves(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 244, 214))
    cx, cy = x + w // 2, y + 42
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 34, 48
        x1 = cx + r1 * math.cos(math.radians(ang))
        y1 = cy + r1 * math.sin(math.radians(ang))
        x2 = cx + r2 * math.cos(math.radians(ang))
        y2 = cy + r2 * math.sin(math.radians(ang))
        draw.line([(x1, y1), (x2, y2)], fill=ORANGE, width=4)
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=ORANGE)
    for i, wy in enumerate((y + h - 34, y + h - 20)):
        for xx in range(x + 10, x + w - 10, 26):
            draw.arc([xx, wy, xx + 22, wy + 16], 180, 360, fill=BLUE, width=3)


def boat(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    for wy in (y + h - 22, y + h - 10):
        for xx in range(x + 6, x + w - 6, 30):
            draw.arc([xx, wy, xx + 26, wy + 14], 180, 360, fill=BLUE, width=3)
    # hull
    draw.polygon([(x + 40, y + 58), (x + w - 40, y + 58),
                  (x + w - 70, y + 88), (x + 70, y + 88)], fill=(120, 62, 32))
    draw.rectangle([x + 110, y + 30, x + 118, y + 58], fill=INK)
    draw.polygon([(x + 118, y + 30), (x + 168, y + 48), (x + 118, y + 48)],
                 fill=RED)
    for px in range(x + 70, x + w - 60, 26):
        draw.ellipse([px, y + 44, px + 8, y + 52], fill=INK)


def train_flags(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    # two flags
    draw.rectangle([x + 30, y + 14, x + 30, y + 66], fill=INK, width=3)
    draw.polygon([(x + 30, y + 14), (x + 86, y + 24), (x + 30, y + 36)],
                 fill=RED)
    draw.ellipse([x + 58, y + 20, x + 68, y + 30], fill=(255, 255, 255))
    draw.rectangle([x + 110, y + 14, x + 110, y + 66], fill=INK, width=3)
    draw.rectangle([x + 110, y + 14, x + 166, y + 38], fill=BLUE)
    draw.ellipse([x + 128, y + 18, x + 148, y + 34], fill=(255, 255, 255))
    # train
    draw.rectangle([x + 24, y + 72, x + w - 24, y + 104], fill=NAVY)
    for wx in range(x + 36, x + w - 36, 34):
        draw.rectangle([wx, y + 80, wx + 20, y + 94], fill=GOLD)
    for wx in (x + 48, x + w - 60):
        draw.ellipse([wx, y + 102, wx + 18, y + 118], fill=INK)


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # --- masthead ---
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.text((512, 10), "THE WORLD TODAY", font=font(SERIF, 62),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 84), "F R I D A Y ,  4  D E C E M B E R  2 0 2 6",
           font=font(SANS_B, 26), fill=GOLD, anchor="ma")
    d.text((28, 132), "THE WORLD IN ONE PAGE",
           font=font(SANS_B, 17), fill=GREY)
    d.text((996, 132), "REPORTED 4 DECEMBER 2026",
           font=font(SANS_B, 17), fill=GREY, anchor="ra")
    rule(d, 24, 158, 976, width=3)

    # --- hero row: Kyiv (left) + Kim (right) ---
    box(d, 24, 172, 596, 300)
    kicker(d, 44, 186, "Ukraine  •  War in Europe")
    headline(d, 44, 212, 556, "Russian strike hits Kyiv mall, 4 killed", 30)
    skyline(d, 44, 292, 300, 96)
    para(d, 360, 268, 240, "A Russian strike hit a busy shopping mall in Kyiv. "
         "Rescue teams pulled survivors from the wreckage as air raids "
         "continued across the capital.", font(SANS, 19), leading=1.3)
    d.text((44, 440), "KYIV  •  REUTERS / BBC",
           font=font(SANS_B, 15), fill=GREY)

    box(d, 636, 172, 364, 300)
    kicker(d, 656, 186, "Asia  •  Diplomacy")
    headline(d, 656, 212, 324, "Kim heads home from China", 28)
    train_flags(d, 656, 292, 324, 112)
    para(d, 656, 412, 324, "Kim Jong Un left by armoured train after talks "
         "with Xi Jinping.",
         font(SANS, 18), leading=1.25)

    # --- middle row: three stories ---
    my = 492
    box(d, 24, my, 320, 252)
    kicker(d, 44, my + 14, "Markets  •  Crypto crash")
    headline(d, 44, my + 40, 280, "Bitcoin dives 14% as crypto falls below $2 trillion", 24)
    chart_down(d, 44, my + 122, 280, 108)

    box(d, 360, my, 320, 252)
    kicker(d, 380, my + 14, "India  •  Parliament")
    headline(d, 380, my + 40, 280, "India passes women's quota and redraws its map", 24)
    parliament(d, 380, my + 122, 280, 96)
    d.text((380, my + 224), "Rajya Sabha vote: 177-65",
           font=font(SANS_B, 15), fill=NAVY)

    box(d, 696, my, 304, 252)
    kicker(d, 716, my + 14, "Climate  •  Record heat")
    headline(d, 716, my + 40, 264, "Strongest El Niño on record to peak now", 24)
    sun_waves(d, 716, my + 122, 264, 108)

    # captions under middle boxes
    para(d, 44, my + 236, 280, "", font(SANS, 14))

    # --- bottom row: migrant boat + briefs ---
    by = 764
    box(d, 24, by, 596, 176)
    kicker(d, 44, by + 12, "Africa  •  Tragedy at sea")
    headline(d, 44, by + 38, 330, "100+ feared dead as migrant boat sinks", 24)
    para(d, 44, by + 112, 330, "The boat from Senegal ran out of food and water on "
         "the Atlantic route to Spain's Canary Islands, off Mauritania.",
         font(SANS, 17), leading=1.25)
    boat(d, 396, by + 22, 204, 132)

    box(d, 636, by, 364, 176, fill=LIGHT)
    d.text((656, by + 12), "ALSO TODAY", font=font(SANS_B, 18), fill=NAVY)
    rule(d, 656, by + 38, 324, color=NAVY, width=2)
    briefs = [
        ("CHESS", "Gukesh draws Game 7 of the World Championship."),
        ("NOBEL", "Norway moves to remove its Peace Prize chief."),
        ("QUAKE", "Magnitude 5.5 tremor shakes Corum, Turkey."),
    ]
    yy = by + 48
    for tag, text in briefs:
        d.text((656, yy), tag, font=font(SANS_B, 16), fill=RED)
        para(d, 736, yy, 244, text, font(SANS, 16), leading=1.2)
        yy += 42

    # --- footer ---
    rule(d, 24, 962, 976, width=2)
    d.text((512, 972), "Sources: Reuters  •  BBC  •  WMO / United Nations  •  The Hindu  •  Jagran",
           font=font(SANS, 15), fill=GREY, anchor="ma")
    d.text((512, 994), "All six stories were reported on Friday, 4 December 2026.",
           font=font(SANS_B, 15), fill=GREY, anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = draw_page()
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
