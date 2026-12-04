#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261204.

A newspaper front page summing up Friday 4 December 2026 world news.
Everything is drawn with Pillow primitives: no fetched images, no
timestamps, no randomness, so repeated runs are byte-identical.
"""

from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1024, 1024
M = 36  # outer margin

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (27, 58, 92)
RED = (160, 30, 30)
GREY = (90, 86, 78)
LINE = (180, 172, 156)
WHITE = (255, 255, 255)
SKY = (214, 232, 244)
GOLD = (201, 162, 39)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, fnt, fill, leading):
    """Draw lines stacked; returns y below the last line."""
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(d, x0, x1, y, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def draw_chip(d, x, y, s):
    """A microchip: dark square, pins, pale die, 'AI' on it."""
    pad = int(s * 0.16)
    d.rectangle([x + pad, y + pad, x + s - pad, y + s - pad],
                outline=INK, width=4, fill=NAVY)
    for i in range(4):
        t = pad + int((s - 2 * pad) * (i + 0.5) / 4)
        d.line([(x + t, y), (x + t, y + pad)], fill=INK, width=4)
        d.line([(x + t, y + s - pad), (x + t, y + s)], fill=INK, width=4)
        d.line([(x, y + t), (x + pad, y + t)], fill=INK, width=4)
        d.line([(x + s - pad, y + t), (x + s, y + t)], fill=INK, width=4)
    d.rectangle([x + int(s * 0.34), y + int(s * 0.34),
                 x + int(s * 0.66), y + int(s * 0.66)],
                outline=WHITE, width=3)
    f = font(SANS_B, int(s * 0.20))
    d.text((x + s / 2 - d.textlength("AI", font=f) / 2,
            y + s / 2 - int(s * 0.11)), "AI", font=f, fill=WHITE)


def draw_helmet(d, x, y, s):
    """A peacekeeper's helmet: dome, brim, chin strap."""
    d.pieslice([x + int(s * 0.14), y + int(s * 0.10),
                x + int(s * 0.86), y + int(s * 0.78)], 180, 360, fill=NAVY)
    d.rectangle([x + int(s * 0.06), y + int(s * 0.66),
                 x + int(s * 0.94), y + int(s * 0.78)], fill=NAVY)


def draw_sun_wave(d, x, y, s):
    """Sun above waves: record heat, record El Nino."""
    cx, cy, r = x + s / 2, y + int(s * 0.30), int(s * 0.20)
    for k in range(8):
        a = k * math.pi / 4
        d.line([(cx + (r + 5) * math.cos(a), cy + (r + 5) * math.sin(a)),
                (cx + (r + 15) * math.cos(a), cy + (r + 15) * math.sin(a))],
               fill=GOLD, width=4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(224, 122, 26))
    for j, wy in enumerate((0.66, 0.80, 0.93)):
        yy = y + int(s * wy)
        pts = []
        for i in range(9):
            px = x + int(s * i / 8)
            py = yy + (4 if (i + j) % 2 == 0 else -4)
            pts.append((px, py))
        d.line(pts, fill=NAVY, width=4)


def draw_ballot(d, x, y, s):
    """A ballot box with a paper going in."""
    d.rectangle([x + int(s * 0.14), y + int(s * 0.42),
                 x + int(s * 0.86), y + int(s * 0.92)],
                outline=INK, width=4, fill=NAVY)
    d.rectangle([x + int(s * 0.34), y + int(s * 0.42),
                 x + int(s * 0.66), y + int(s * 0.42)], fill=INK)
    d.polygon([(x + int(s * 0.32), y + int(s * 0.44)),
               (x + int(s * 0.44), y + int(s * 0.08)),
               (x + int(s * 0.62), y + int(s * 0.12)),
               (x + int(s * 0.54), y + int(s * 0.44))], fill=WHITE,
              outline=INK)
    f = font(SANS_B, int(s * 0.22))
    d.text((x + s / 2 - d.textlength("33%", font=f) / 2,
            y + int(s * 0.58)), "33%", font=f, fill=WHITE)


def draw_quake(d, x, y, s):
    """A seismograph trace over cracked ground."""
    d.rectangle([x, y, x + s, y + s], outline=INK, width=3, fill=WHITE)
    pts = [(x + int(s * 0.05), y + int(s * 0.45)),
           (x + int(s * 0.22), y + int(s * 0.45)),
           (x + int(s * 0.30), y + int(s * 0.20)),
           (x + int(s * 0.38), y + int(s * 0.72)),
           (x + int(s * 0.46), y + int(s * 0.30)),
           (x + int(s * 0.54), y + int(s * 0.62)),
           (x + int(s * 0.62), y + int(s * 0.45)),
           (x + int(s * 0.95), y + int(s * 0.45))]
    d.line(pts, fill=RED, width=4)
    d.line([(x + int(s * 0.30), y + int(s * 0.78)),
            (x + int(s * 0.42), y + int(s * 0.90)),
            (x + int(s * 0.55), y + int(s * 0.80)),
            (x + int(s * 0.70), y + int(s * 0.95))], fill=INK, width=3)


def draw_medal(d, x, y, s):
    """A prize medal on a ribbon."""
    d.polygon([(x + int(s * 0.30), y + int(s * 0.04)),
               (x + int(s * 0.48), y + int(s * 0.04)),
               (x + int(s * 0.58), y + int(s * 0.40)),
               (x + int(s * 0.42), y + int(s * 0.40))], fill=RED)
    d.polygon([(x + int(s * 0.52), y + int(s * 0.04)),
               (x + int(s * 0.70), y + int(s * 0.04)),
               (x + int(s * 0.58), y + int(s * 0.40)),
               (x + int(s * 0.42), y + int(s * 0.40))], fill=NAVY)
    cx, cy, r = x + s / 2, y + int(s * 0.64), int(s * 0.26)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=INK, width=3)
    d.ellipse([cx - int(r * 0.62), cy - int(r * 0.62),
               cx + int(r * 0.62), cy + int(r * 0.62)],
              outline=INK, width=2)


def draw_chess(d, x, y, s):
    """A small chessboard with a knight's head."""
    cell = s // 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * cell, y + r * cell,
                             x + (c + 1) * cell, y + (r + 1) * cell],
                            fill=INK)
    d.rectangle([x, y, x + s, y + s], outline=INK, width=3)
    # knight head, drawn in white over the board
    d.polygon([(x + int(s * 0.28), y + int(s * 0.95)),
               (x + int(s * 0.30), y + int(s * 0.45)),
               (x + int(s * 0.44), y + int(s * 0.18)),
               (x + int(s * 0.62), y + int(s * 0.28)),
               (x + int(s * 0.72), y + int(s * 0.42)),
               (x + int(s * 0.58), y + int(s * 0.52)),
               (x + int(s * 0.62), y + int(s * 0.95))],
              fill=WHITE, outline=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    f_title = font(SERIF_B, 64)
    d.text(((W - d.textlength(title, font=f_title)) / 2, 26),
           title, font=f_title, fill=INK)
    f_date = font(SANS_B, 20)
    date = "FRIDAY 4 DECEMBER 2026"
    d.text((M, 104), date, font=f_date, fill=NAVY)
    right = "WORLD EDITION"
    d.text((W - M - d.textlength(right, font=f_date), 104),
           right, font=f_date, fill=GREY)
    rule(d, M, W - M, 136, 3)
    rule(d, M, W - M, 142, 1)

    # ---- lead story: Nvidia Senate grilling ----
    lx, ly = M, 158
    lw = 620
    f_kick = font(SANS_B, 15)
    d.text((lx, ly), "WASHINGTON  —  SENATE GRILLING", font=f_kick, fill=RED)
    f_lead = font(SERIF_B, 34)
    lead_head = wrap(d, "NVIDIA CHIEF GRILLED OVER CHIPS REACHING CHINA",
                     f_lead, lw)
    y = block(d, lx, ly + 26, lead_head, f_lead, INK, 41)
    f_body = font(SANS, 17)
    lead_body = wrap(
        d,
        "Senators of both parties questioned Jensen Huang for three "
        "hours about advanced chips reaching China — and his affair "
        "with Alice Huang, a suspected Chinese spy. The panel vowed "
        "to keep digging.",
        f_body, lw)
    y = block(d, lx, y + 8, lead_body, f_body, INK, 23)
    assert y < 396, f"lead text overflows into the rule (ends at {y})"
    # lead pictogram: chip in a framed box
    px, py, ps = 700, 158, 200
    d.rectangle([px, py, px + ps, py + ps], outline=INK, width=3, fill=SKY)
    draw_chip(d, px + 14, py + 14, ps - 28)
    f_cap = font(SANS_B, 13)
    cap = "THE CHIP AT THE CENTRE OF IT"
    d.text((px + (ps - d.textlength(cap, font=f_cap)) / 2, py + ps + 8),
           cap, font=f_cap, fill=GREY)
    rule(d, M, W - M, 402, 2)

    # ---- secondary stories: 2 columns x 3 rows ----
    stories = [
        ("GAZA", "500 TROOPS FOR GAZA IN 60 DAYS",
         "Gen. Jasper Jeffers said the U.S.-led force will first "
         "deploy to Rafah to disarm Hamas. Morocco, Kosovo and "
         "Albania have signed up.",
         draw_helmet),
        ("CLIMATE", "STRONGEST EL NIÑO ON RECORD",
         "The U.N. weather agency says the event, the strongest "
         "since 1950, will peak in December or January and last "
         "into 2027.",
         draw_sun_wave),
        ("INDIA", "INDIA PASSES WOMEN'S QUOTA BILLS",
         "Parliament voted 177–65 to tie a 33% women's quota to "
         "new boundaries. The Lok Sabha ceiling rises to 850 seats.",
         draw_ballot),
        ("TURKEY", "QUAKE SHAKES CENTRAL TURKEY",
         "A magnitude 5.5 earthquake struck Çorum province and "
         "was felt in Ankara. No casualties were reported.",
         draw_quake),
        ("NOBEL", "NOBEL CHAIR OUSTED; TRUMP CHEERS",
         "Norway's Labour Party declined to give Jørgen Watne "
         "Frydnes a second term — a first in 125 years. Trump "
         "called the prize “politically controlled”.",
         draw_medal),
        ("CHESS", "SINDAROV STILL LEADS 5–3",
         "Game 8 in Geneva ended in a 41-move draw. The challenger "
         "needs 2½ more points to take Gukesh's crown. Game 9 is today.",
         draw_chess),
    ]
    f_skick = font(SANS_B, 13)
    f_shead = font(SERIF_B, 20)
    f_sbody = font(SANS, 14)
    cell_w, cell_h = 468, 172
    gap_x, gap_y = 16, 8
    top = 420
    for i, (kick, head, body, icon) in enumerate(stories):
        cx = M + (i % 2) * (cell_w + gap_x)
        cy = top + (i // 2) * (cell_h + gap_y)
        d.rectangle([cx, cy, cx + cell_w, cy + cell_h],
                    outline=LINE, width=1, fill=WHITE)
        icon(d, cx + 10, cy + 12, 92)
        tx = cx + 114
        d.text((tx, cy + 10), kick, font=f_skick, fill=RED)
        head_lines = wrap(d, head, f_shead, cell_w - 124)
        y = block(d, tx, cy + 30, head_lines, f_shead, INK, 24)
        body_lines = wrap(d, body, f_sbody, cell_w - 124)
        block(d, tx, y + 2, body_lines, f_sbody, INK, 18)

    # ---- footer strip ----
    fy = 962
    d.rectangle([M, fy, W - M, fy + 34], fill=NAVY)
    f_foot = font(SANS_B, 14)
    foot = "THE WORLD TODAY  •  FRIDAY 4 DECEMBER 2026  •  DRAWN ENTIRELY WITH CODE"
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, fy + 9),
           foot, font=f_foot, fill=WHITE)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
