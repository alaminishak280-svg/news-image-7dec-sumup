#!/usr/bin/env python3
"""Render THE WORLD front page for Monday, 7 December 2026.

Draws one 1024x1024 newspaper front page with six live-researched stories
and a small hand-drawn scene for each. Stdlib + Pillow only, fully
deterministic: no timestamps, no randomness, no network.

Usage: python3 tools/render_news.py   (writes entry.png next to main.py)
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
PAPER = (250, 246, 232)
INK = (24, 24, 22)
RED = (163, 22, 33)
GREY = (92, 88, 80)
RULE = (60, 58, 52)
SKY = (214, 228, 238)
SEA = (38, 74, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS_I = lambda s: font("DejaVuSans-Oblique.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Wrap text to a pixel width, returning a list of lines."""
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


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; return y just below the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def frame(draw, box, fill=None, outline=RULE, width=2):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- scenes
# Every scene draws inside its own box (x0, y0, x1, y1) using fractions of
# the box width/height, so the same scene works at any panel size.


def _sx(x0, w, f):
    return x0 + int(round(w * f))


def _sy(y0, h, f):
    return y0 + int(round(h * f))


def scene_tanker(d, x0, y0, x1, y1):
    """Strait of Hormuz: dusk sky, tanker, flames and smoke."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(238, 196, 130))
    d.ellipse([_sx(x0, w, .78), _sy(y0, h, .07), _sx(x0, w, .92),
               _sy(y0, h, .27)], fill=(245, 214, 140))
    d.rectangle([x0, _sy(y0, h, .60), x1, y1], fill=SEA)
    for fy in (.66, .76, .86):
        for fx in range(2, 96, 11):
            d.arc([_sx(x0, w, fx / 100.0), _sy(y0, h, fy),
                   _sx(x0, w, (fx + 8) / 100.0), _sy(y0, h, fy + .04)],
                  0, 180, fill=(150, 190, 220))
    d.polygon([(_sx(x0, w, .09), _sy(y0, h, .50)),
               (_sx(x0, w, .91), _sy(y0, h, .50)),
               (_sx(x0, w, .85), _sy(y0, h, .60)),
               (_sx(x0, w, .15), _sy(y0, h, .60))], fill=(28, 28, 30))
    d.rectangle([_sx(x0, w, .18), _sy(y0, h, .38), _sx(x0, w, .44),
                 _sy(y0, h, .50)], fill=(120, 40, 32))
    d.rectangle([_sx(x0, w, .47), _sy(y0, h, .41), _sx(x0, w, .70),
                 _sy(y0, h, .50)], fill=(40, 90, 60))
    d.rectangle([_sx(x0, w, .73), _sy(y0, h, .34), _sx(x0, w, .83),
                 _sy(y0, h, .50)], fill=(210, 210, 205))
    for fx, fh in ((.28, .13), (.37, .18), (.60, .15), (.68, .12)):
        px, py = _sx(x0, w, fx), _sy(y0, h, .38)
        d.polygon([(px - int(w * .035), py), (px, py - int(h * fh)),
                   (px + int(w * .035), py)], fill=(232, 110, 20))
        d.polygon([(px - int(w * .018), py), (px, py - int(h * (fh - .05))),
                   (px + int(w * .018), py)], fill=(245, 200, 40))
    for fx, drift in ((.31, 1), (.63, -1)):
        px = _sx(x0, w, fx)
        for i, r in enumerate((.05, .042, .034, .026)):
            rr = int(w * r)
            cx = px + drift * i * int(w * .02)
            cy = _sy(y0, h, .30 - i * .06)
            d.ellipse([cx - rr, cy, cx + rr, cy + 2 * rr], fill=(110, 110, 112))


def scene_fort(d, x0, y0, x1, y1):
    """Fort Hood: flagpole with US flag, columned headquarters, gate."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.ellipse([_sx(x0, w, .80), _sy(y0, h, .10), _sx(x0, w, .93),
               _sy(y0, h, .40)], fill=(245, 214, 140))
    d.rectangle([_sx(x0, w, .11), _sy(y0, h, .12), _sx(x0, w, .125),
                 _sy(y0, h, .86)], fill=(70, 66, 60))
    for i in range(7):
        d.rectangle([_sx(x0, w, .125), _sy(y0, h, .12 + i * .045),
                     _sx(x0, w, .30), _sy(y0, h, .16 + i * .045)],
                    fill=(178, 34, 52) if i % 2 == 0 else (240, 240, 235))
    d.rectangle([_sx(x0, w, .125), _sy(y0, h, .12), _sx(x0, w, .20),
                 _sy(y0, h, .28)], fill=(40, 60, 120))
    d.rectangle([_sx(x0, w, .35), _sy(y0, h, .46), _sx(x0, w, .96),
                 _sy(y0, h, .86)], fill=(226, 216, 196))
    d.polygon([(_sx(x0, w, .32), _sy(y0, h, .46)),
               (_sx(x0, w, .98), _sy(y0, h, .46)),
               (_sx(x0, w, .90), _sy(y0, h, .32)),
               (_sx(x0, w, .40), _sy(y0, h, .32))], fill=(150, 40, 36))
    for i in range(4):
        cx = _sx(x0, w, .40 + i * .13)
        d.rectangle([cx, _sy(y0, h, .50), cx + max(3, int(w * .035)),
                     _sy(y0, h, .78)], fill=(245, 240, 228))
    d.rectangle([_sx(x0, w, .35), _sy(y0, h, .78), _sx(x0, w, .96),
                 _sy(y0, h, .86)], fill=(120, 112, 96))
    d.rectangle([_sx(x0, w, .56), _sy(y0, h, .64), _sx(x0, w, .66),
                 _sy(y0, h, .78)], fill=(60, 52, 44))
    d.rectangle([x0, _sy(y0, h, .86), x1, y1], fill=(120, 140, 90))


def scene_gaza(d, x0, y0, x1, y1):
    """Gaza City at dawn: block skyline, one building struck, smoke."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(232, 200, 170))
    d.ellipse([_sx(x0, w, .06), _sy(y0, h, .12), _sx(x0, w, .18),
               _sy(y0, h, .42)], fill=(245, 214, 140))
    d.rectangle([x0, _sy(y0, h, .82), x1, y1], fill=(150, 128, 104))
    heights = [.46, .62, .40, .72, .50, .60, .42]
    bx = x0 + 4
    bw = int(w * .125)
    for i, hh in enumerate(heights):
        top = _sy(y0, h, .82 - hh)
        col = (96, 84, 72) if i != 3 else (70, 58, 48)
        d.rectangle([bx, top, bx + bw, _sy(y0, h, .82)], fill=col)
        for wy in range(top + 8, _sy(y0, h, .78), 14):
            for wx in range(bx + 4, bx + bw - 4, 11):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(210, 190, 150))
        bx += bw + 3
    sx = x0 + 4 + 3 * (bw + 3) + bw // 2
    d.polygon([(sx - 7, _sy(y0, h, .14)), (sx, _sy(y0, h, .02)),
               (sx + 7, _sy(y0, h, .14))], fill=(232, 110, 20))
    d.polygon([(sx - 3, _sy(y0, h, .14)), (sx, _sy(y0, h, .06)),
               (sx + 3, _sy(y0, h, .14))], fill=(245, 200, 40))
    for i, r in enumerate((.05, .042, .034)):
        rr = int(w * r)
        cy = _sy(y0, h, .10 - i * .09)
        d.ellipse([sx - rr, cy, sx + rr, cy + 2 * rr], fill=(86, 84, 82))


def scene_mine(d, x0, y0, x1, y1):
    """Reko Diq: desert mountains, terraced open pit, haul truck."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(238, 214, 170))
    d.ellipse([_sx(x0, w, .80), _sy(y0, h, .08), _sx(x0, w, .92),
               _sy(y0, h, .36)], fill=(245, 214, 140))
    d.polygon([(x0, _sy(y0, h, .68)), (_sx(x0, w, .29), _sy(y0, h, .20)),
               (_sx(x0, w, .60), _sy(y0, h, .68))], fill=(176, 128, 88))
    d.polygon([(_sx(x0, w, .48), _sy(y0, h, .68)),
               (_sx(x0, w, .80), _sy(y0, h, .30)), (x1, _sy(y0, h, .68))],
              fill=(150, 104, 72))
    d.polygon([(_sx(x0, w, .25), _sy(y0, h, .28)),
               (_sx(x0, w, .29), _sy(y0, h, .20)),
               (_sx(x0, w, .33), _sy(y0, h, .28))], fill=(250, 246, 238))
    d.polygon([(x0, _sy(y0, h, .68)), (x1, _sy(y0, h, .68)),
               (_sx(x0, w, .88), y1), (_sx(x0, w, .12), y1)],
              fill=(140, 96, 58))
    d.polygon([(_sx(x0, w, .20), _sy(y0, h, .82)),
               (_sx(x0, w, .80), _sy(y0, h, .82)),
               (_sx(x0, w, .86), y1), (_sx(x0, w, .14), y1)],
              fill=(118, 78, 44))
    d.polygon([(_sx(x0, w, .28), _sy(y0, h, .94)),
               (_sx(x0, w, .72), _sy(y0, h, .94)),
               (_sx(x0, w, .74), y1), (_sx(x0, w, .26), y1)],
              fill=(96, 62, 34))
    d.rectangle([_sx(x0, w, .38), _sy(y0, h, .54), _sx(x0, w, .54),
                 _sy(y0, h, .68)], fill=(232, 170, 30))
    d.rectangle([_sx(x0, w, .54), _sy(y0, h, .58), _sx(x0, w, .60),
                 _sy(y0, h, .68)], fill=(60, 60, 60))
    for fx in (.41, .52):
        cx = _sx(x0, w, fx)
        d.ellipse([cx, _sy(y0, h, .64), cx + max(4, int(w * .04)),
                   _sy(y0, h, .74)], fill=(30, 30, 30))


def scene_gambia(d, x0, y0, x1, y1):
    """The Gambia: coloured ballot drums, a marble dropping in."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(228, 236, 222))
    d.ellipse([_sx(x0, w, .08), _sy(y0, h, .06), _sx(x0, w, .30),
               _sy(y0, h, .22)], fill=(245, 214, 140))
    d.rectangle([x0, _sy(y0, h, .88), x1, y1], fill=(150, 170, 120))
    drums = [(.06, (178, 34, 52)), (.38, (34, 120, 70)), (.70, (40, 80, 160))]
    for fx, col in drums:
        dx = _sx(x0, w, fx)
        dw = int(w * .24)
        d.rectangle([dx + dw // 2 - 3, _sy(y0, h, .34), dx + dw // 2 + 3,
                     _sy(y0, h, .56)], fill=(90, 86, 80))
        d.rectangle([dx, _sy(y0, h, .56), dx + dw, _sy(y0, h, .88)], fill=col)
        d.ellipse([dx, _sy(y0, h, .50), dx + dw, _sy(y0, h, .60)], fill=col)
        d.ellipse([dx + 3, _sy(y0, h, .52), dx + dw - 3,
                   _sy(y0, h, .58)], fill=(250, 246, 238))
    # a marble falling into the middle drum, with motion dashes
    hx = _sx(x0, w, .50)
    for my in (.10, .16, .22):
        d.line([hx - 5, _sy(y0, h, my), hx + 5, _sy(y0, h, my)], fill=GREY,
               width=2)
    d.ellipse([hx - 8, _sy(y0, h, .28), hx + 8, _sy(y0, h, .36)],
              fill=(40, 80, 160))
    bx = _sx(x0, w, .50)
    d.polygon([(bx - 9, _sy(y0, h, .62)), (bx + 9, _sy(y0, h, .62)),
               (bx + 13, _sy(y0, h, .74)), (bx - 13, _sy(y0, h, .74))],
              fill=(232, 190, 60))
    d.text((_sx(x0, w, .78), _sy(y0, h, .30)), "ding", font=SANS_I(13),
           fill=INK)


def scene_ladakh(d, x0, y0, x1, y1):
    """Ladakh: snow peaks, prayer flags, ballot box."""
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(206, 224, 240))
    d.polygon([(x0, _sy(y0, h, .88)), (_sx(x0, w, .44), _sy(y0, h, .10)),
               (_sx(x0, w, .92), _sy(y0, h, .88))], fill=(120, 140, 170))
    d.polygon([(_sx(x0, w, .62), _sy(y0, h, .88)),
               (_sx(x0, w, .88), _sy(y0, h, .04)), (x1, _sy(y0, h, .88))],
              fill=(96, 118, 152))
    d.polygon([(_sx(x0, w, .38), _sy(y0, h, .18)),
               (_sx(x0, w, .44), _sy(y0, h, .10)),
               (_sx(x0, w, .50), _sy(y0, h, .18))], fill=(250, 250, 248))
    d.polygon([(_sx(x0, w, .82), _sy(y0, h, .12)),
               (_sx(x0, w, .88), _sy(y0, h, .04)),
               (_sx(x0, w, .94), _sy(y0, h, .12))], fill=(250, 250, 248))
    d.rectangle([x0, _sy(y0, h, .88), x1, y1], fill=(170, 190, 150))
    flag_cols = [(178, 34, 52), (232, 170, 30), (34, 120, 70),
                 (40, 80, 160), (240, 240, 235)]
    d.line([x0 + 4, _sy(y0, h, .06), x1 - 4, _sy(y0, h, .12)], fill=INK,
           width=2)
    for i, col in enumerate(flag_cols):
        fx = _sx(x0, w, .06 + i * .18)
        fy = _sy(y0, h, .06 + i * .012)
        d.polygon([(fx, fy), (fx + int(w * .13), fy + 3),
                   (fx + int(w * .065), fy + int(h * .10))], fill=col)
    d.rectangle([_sx(x0, w, .34), _sy(y0, h, .58), _sx(x0, w, .66),
                 _sy(y0, h, .88)], fill=(178, 34, 52))
    d.rectangle([_sx(x0, w, .34), _sy(y0, h, .58), _sx(x0, w, .66),
                 _sy(y0, h, .66)], fill=(120, 22, 30))
    d.rectangle([_sx(x0, w, .44), _sy(y0, h, .61), _sx(x0, w, .56),
                 _sy(y0, h, .64)], fill=(24, 24, 22))
    d.rectangle([_sx(x0, w, .45), _sy(y0, h, .46), _sx(x0, w, .55),
                 _sy(y0, h, .60)], fill=(250, 246, 238), outline=INK, width=2)


# ---------------------------------------------------------------- page
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer double border
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([18, 18, W - 19, H - 19], outline=RULE, width=1)

    # ---- masthead
    mast = "THE WORLD"
    f_mast = SERIF_B(64)
    d.text(((W - d.textlength(mast, font=f_mast)) / 2, 26), mast,
           font=f_mast, fill=INK)
    d.line([26, 104, W - 26, 104], fill=INK, width=3)
    d.line([26, 109, W - 26, 109], fill=INK, width=1)
    date_line = "MONDAY, 7 DECEMBER 2026"
    f_date = SANS_B(21)
    d.text(((W - d.textlength(date_line, font=f_date)) / 2, 116), date_line,
           font=f_date, fill=RED)
    sub = "Six stories from around the globe  |  One page, one glance"
    f_sub = SANS(14)
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 142), sub,
           font=f_sub, fill=GREY)

    # ---- lead story: Strait of Hormuz
    lx, lw = 26, 612
    ly = 172
    d.text((lx, ly), "LEAD STORY  —  MIDDLE EAST", font=SANS_B(16), fill=RED)
    y = ly + 26
    y = para(d, lx, y, "FIVE TANKERS ABLAZE IN THE STRAIT OF HORMUZ",
             SERIF_B(30), lw, 36)
    y += 6
    y = para(d, lx, y,
             "Iran's Revolutionary Guard said five tankers were hit by "
             "explosions and caught fire in the eastern Strait of Hormuz on "
             "Saturday, accusing the vessels of illicit crude transfers on "
             "unauthorised routes.",
             SANS(18), lw, 23)
    y += 4
    y = para(d, lx, y,
             "Maritime agencies reported separate attacks off the UAE coast; "
             "the cause of the blasts was not confirmed.",
             SANS(18), lw, 23)
    y += 8
    d.text((lx, y), "Sources: Al Jazeera, Arab News, AP  —  6 Dec 2026",
           font=SANS_I(13), fill=GREY)
    # lead scene, right
    sx0, sy0, sx1, sy1 = 654, 172, 998, 420
    frame(d, [sx0, sy0, sx1, sy1])
    scene_tanker(d, sx0 + 2, sy0 + 2, sx1 - 2, sy1 - 2)
    d.text((sx0 + 8, sy1 - 26), "Burning tankers in the strait",
           font=SANS_I(13), fill=(255, 255, 255))
    d.line([26, 452, W - 26, 452], fill=INK, width=2)

    # ---- row of three
    cards3 = [
        ("UNITED STATES", "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
         "Nidal Hasan, 56, was executed by firing squad at Fort Hood on "
         "Saturday for the 2009 shooting that killed 13 people — the first "
         "US military execution since 1961.",
         "Sources: CNN, Al Jazeera — 5–6 Dec 2026", scene_fort),
        ("MIDDLE EAST", "HAMAS MILITARY CHIEF KILLED IN GAZA STRIKE",
         "An Israeli pre-dawn strike on a Gaza City apartment killed Nafez "
         "Sabih, head of Hamas's military wing, Hamas confirmed on Sunday. "
         "Six people died, including two children.",
         "Sources: Times of Israel, Arab News — 6 Dec 2026", scene_gaza),
        ("ASIA", "MINE SIEGE ENDS: NINE DEAD, 1,000 RESCUED",
         "Gunmen stormed Barrick's Reko Diq mine in Balochistan on Friday "
         "night, taking hostages. Forces ended the siege on Saturday: nine "
         "dead, seven attackers killed, over 1,000 rescued.",
         "Sources: Al Jazeera, Dawn — 5–6 Dec 2026",
         scene_mine),
    ]
    cy = 464
    cw, ch = 315, 248
    for i, (kick, head, body, src, scene) in enumerate(cards3):
        cx = 26 + i * (cw + 14)
        frame(d, [cx, cy, cx + cw, cy + 100])
        scene(d, cx + 2, cy + 2, cx + cw - 2, cy + 98)
        ty = cy + 108
        d.text((cx, ty), kick, font=SANS_B(13), fill=RED)
        ty += 18
        ty = para(d, cx, ty, head, SERIF_B(18), cw, 21)
        ty += 3
        ty = para(d, cx, ty, body, SANS(13), cw, 16)
        d.text((cx, cy + ch - 15), src, font=SANS_I(11), fill=GREY)

    d.line([26, 722, W - 26, 722], fill=INK, width=2)

    # ---- row of two
    cards2 = [
        ("AFRICA", "GAMBIANS VOTE WITH MARBLES",
         "Gambians voted on Saturday in a presidential election, dropping "
         "marbles into colour-coded drums instead of paper ballots. President "
         "Adama Barrow seeks a third term; results were expected on Sunday.",
         "Sources: Al Jazeera, Anadolu — 5–6 Dec 2026",
         scene_gambia),
        ("INDIA", "CONGRESS SWEEPS LADAKH POLLS",
         "Congress won 50 of 96 seats declared so far in Ladakh's first "
         "eight-district hill council polls, taking 19 of 22 in Leh and "
         "ending the BJP's two terms there. The BJP held Zanskar; "
         "independents surged in Kargil.",
         "Sources: The Hindu, NDTV — 6 Dec 2026",
         scene_ladakh),
    ]
    cy = 732
    cw, ch = 479, 228
    for i, (kick, head, body, src, scene) in enumerate(cards2):
        cx = 26 + i * (cw + 14)
        frame(d, [cx, cy, cx + 178, cy + ch])
        scene(d, cx + 2, cy + 2, cx + 176, cy + ch - 2)
        tx = cx + 192
        tw = cw - 192
        ty = cy + 6
        d.text((tx, ty), kick, font=SANS_B(13), fill=RED)
        ty += 20
        ty = para(d, tx, ty, head, SERIF_B(20), tw, 24)
        ty += 4
        ty = para(d, tx, ty, body, SANS(15), tw, 19)
        d.text((tx, cy + ch - 18), src, font=SANS_I(11), fill=GREY)

    # ---- footer
    foot = ("All six stories reported 6–7 December 2026  •  Sources: Al Jazeera, "
            "Arab News, AP, CNN, Times of Israel, Dawn, Nikkei Asia, The Hindu, "
            "NDTV, Times of India")
    f_foot = SANS(12)
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, 974), foot,
           font=f_foot, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    render()
