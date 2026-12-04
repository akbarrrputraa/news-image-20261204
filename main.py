"""news-image-20261204 — one image summing up Friday 4 December 2026.

Pure standard library. Draws a 1024x1024 broadsheet front page with the
day's verified world news and writes it to $MAKEFUN_OUTPUT_DIR/entry.png
(or /output/entry.png). Deterministic: the same bytes on every run.

Stories verified 4 Dec 2026 against Reuters, AP, NBC, Jagran Josh,
Daily Jagran and the UbuntuSafa daily briefing. Events are those that
happened, or were first reported, on 4 December 2026 in some time zone.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import Canvas, text_width  # noqa: E402

W, H = 1024, 1024

# Palette: newsprint paper, navy ink, red accent.
PAPER = bytes([247, 243, 234])
INK = bytes([20, 33, 61])
NAVY = bytes([20, 33, 61])
RED = bytes([178, 34, 34])
GREY = bytes([90, 90, 86])
LGREY = bytes([226, 221, 210])
BLUE = bytes([52, 96, 140])
GOLD = bytes([176, 141, 60])
GREEN = bytes([34, 120, 70])
PANEL = bytes([232, 236, 242])
WHITE = bytes([255, 255, 255])
BLACK = bytes([18, 18, 18])


def draw_train(c, x, y, w):
    """Kim's armoured train heading home."""
    c.rect(x + 10, y + 8, w - 20, 40, NAVY)
    c.rect(x + 10, y + 8, w - 20, 8, RED)
    for i in range(4):
        wx = x + 26 + i * 52
        c.rect(wx, y + 20, 34, 16, WHITE)
    c.circle(x + 34, y + 56, 9, INK)
    c.circle(x + w - 34, y + 56, 9, INK)
    c.hline(x, y + 64, w, INK, 3)
    for tx in range(x, x + w, 24):
        c.vline(tx, y + 64, 8, GREY, 3)


def draw_tanker(c, x, y, w):
    """Oil tanker on the Strait of Hormuz."""
    c.rect(x + 16, y + 14, w - 32, 26, NAVY)
    c.rect(x + 30, y - 6, 40, 20, RED)
    c.vline(x + w - 40, y - 14, 28, INK, 3)
    for wy in (y + 50, y + 62):
        for wx in range(x, x + w, 36):
            c.line(wx, wy, wx + 18, wy - 8, BLUE, 3)
            c.line(wx + 18, wy - 8, wx + 36, wy, BLUE, 3)


def draw_seal(c, x, y, w):
    """Pardon document with a seal."""
    c.rect(x + 20, y, w - 80, 50, WHITE)
    c.hline(x + 20, y, w - 80, INK, 2)
    c.hline(x + 20, y + 48, w - 80, INK, 2)
    c.vline(x + 20, y, 50, INK, 2)
    c.vline(x + w - 62, y, 50, INK, 2)
    for ly in (11, 21, 31):
        c.hline(x + 32, y + ly, w - 104, GREY, 2)
    c.circle(x + w - 44, y + 36, 10, RED)
    c.circle(x + w - 44, y + 36, 6, GOLD)


def draw_exit(c, x, y, w):
    """Door with an arrow leaving — a walkout."""
    c.rect(x + 30, y, 60, 52, WHITE)
    c.hline(x + 30, y, 60, INK, 2)
    c.hline(x + 30, y + 50, 60, INK, 2)
    c.vline(x + 30, y, 52, INK, 2)
    c.vline(x + 88, y, 52, INK, 2)
    c.hline(x + 90, y + 26, 60, RED, 4)
    c.triangle(x + 150, y + 26, x + 132, y + 14, x + 132, y + 38, RED)
    c.circle(x + 82, y + 26, 4, INK)


def draw_wheat(c, x, y, w):
    """Wheat stalk above a bowl."""
    cx = x + w // 2
    c.vline(cx, y, 40, GREEN, 3)
    for dy in (4, 14, 24):
        c.line(cx, y + dy, cx - 16, y + dy - 10, GOLD, 3)
        c.line(cx, y + dy, cx + 16, y + dy - 10, GOLD, 3)
    c.triangle(cx - 34, y + 38, cx + 34, y + 38, cx, y + 54, NAVY)
    c.hline(cx - 40, y + 38, 80, NAVY, 3)


def draw_sun_waves(c, x, y, w):
    """Blazing sun over ocean waves — record El Nino."""
    cx = x + w // 2
    c.circle(cx, y + 16, 16, GOLD)
    for dx, dy in ((-26, -8), (26, -8), (-30, 12), (30, 12), (0, -28)):
        c.line(cx, y + 16, cx + dx, y + 16 + dy, GOLD, 3)
    for wy in (y + 44, y + 54):
        for wx in range(x, x + w, 36):
            c.line(wx, wy, wx + 18, wy - 8, BLUE, 3)
            c.line(wx + 18, wy - 8, wx + 36, wy, BLUE, 3)


def draw_quake(c, x, y, w):
    """Cracked ground under a shaking building."""
    c.rect(x + w // 2 - 34, y, 68, 40, NAVY)
    for i in range(3):
        wy = y + 10 + i * 12
        c.rect(x + w // 2 - 24, wy, 48, 5, WHITE)
    c.line(x, y + 48, x + w // 3, y + 56, INK, 3)
    c.line(x + w // 3, y + 56, x + w // 2, y + 46, INK, 3)
    c.line(x + w // 2, y + 46, x + 2 * w // 3, y + 58, INK, 3)
    c.line(x + 2 * w // 3, y + 58, x + w, y + 50, INK, 3)


def story(c, x, y, w, kicker, headline, body, icon=None, hscale=3):
    """One story block. Returns y below the block."""
    c.text(x, y, kicker, 2, RED)
    y += 22
    y = c.para(x, y, headline, hscale, INK, w, leading=7 * hscale + 5)
    y += 4
    y = c.para(x, y, body, 2, BLACK, w, leading=18)
    if icon:
        icon(c, x, y + 6, w)
        y += 78
    return y + 6


def build():
    c = Canvas(W, H, PAPER)

    # ---- masthead ------------------------------------------------------
    c.rect(0, 0, W, 118, NAVY)
    c.rect(0, 118, W, 6, RED)
    c.text(28, 22, "THE WORLD", 9, WHITE)
    c.text_right(W - 28, 30, "IN ONE PAGE", 4, GOLD)
    c.text(28, 84, "FRIDAY, 4 DECEMBER 2026", 3, WHITE)
    c.text_right(W - 28, 86, "THE DAY IN NEWS - ONE IMAGE", 2, WHITE)

    # ---- lead story: Kim returns home ----------------------------------
    y = 138
    c.text(28, y, "PYONGYANG  •  DIPLOMACY", 2, RED)
    y += 24
    y = c.para(28, y, "KIM GOES HOME", 5, INK, 620, leading=40)
    y = c.para(28, y, "AFTER 44 YEARS", 5, INK, 620, leading=40)
    y += 2
    y = c.para(28, y,
               "Kim Jong Un crossed back into North Korea at dawn on "
               "Friday aboard his private train, ending his first state "
               "visit to China in 44 years and saying it took ties to a "
               "new higher stage.",
               2, BLACK, 620, leading=18)
    # lead illustration panel
    px, py, pw, ph = 692, 138, 304, 266
    c.rect(px, py, pw, ph, PANEL)
    c.rect(px, py, pw, 4, RED)
    draw_train(c, px + 32, py + 40, pw - 64)
    c.text_center(px + pw // 2, py + 150, "FIRST STATE VISIT", 2, INK)
    c.text_center(px + pw // 2, py + 174, "IN 44 YEARS", 3, RED)
    c.text_center(px + pw // 2, py + 216, "XI PLEDGES CLOSER TIES", 2, INK)
    c.text_center(px + pw // 2, py + 240, "AND MORE TRADE", 2, INK)

    # ---- row 2: three stories ------------------------------------------
    y0 = 420
    c.hline(28, y0, W - 56, INK, 3)
    colw = 304
    xs = [28, 360, 692]
    # A: Hormuz standoff
    y = y0 + 14
    c.text(xs[0], y, "HORMUZ  •  ENERGY", 2, RED)
    y += 22
    y = c.para(xs[0], y, "IRAN VOWS TO", 3, INK, colw, leading=26)
    y = c.para(xs[0], y, "BREAK BLOCKADE", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[0], y,
               "Tehran vowed to break the US naval blockade on its oil "
               "exports in the Strait of Hormuz.",
               2, BLACK, colw, leading=18)
    draw_tanker(c, xs[0] + 8, y + 8, colw - 40)
    # B: Trump pardons
    y = y0 + 14
    c.text(xs[1], y, "WASHINGTON  •  POLITICS", 2, RED)
    y += 22
    y = c.para(xs[1], y, "TRUMP ISSUES", 3, INK, colw, leading=26)
    y = c.para(xs[1], y, "63 PARDONS", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[1], y,
               "The president issued 63 pardons and commutations in a "
               "single batch.",
               2, BLACK, colw, leading=18)
    draw_seal(c, xs[1] + 8, y + 8, colw - 40)
    # C: UAE quits Sudan Quad
    y = y0 + 14
    c.text(xs[2], y, "ABU DHABI  •  SUDAN", 2, RED)
    y += 22
    y = c.para(xs[2], y, "UAE WALKS OUT", 3, INK, colw, leading=26)
    y = c.para(xs[2], y, "ON SUDAN", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[2], y,
               "The UAE quit the international Quad on Sudan, citing "
               "differences over the path to peace.",
               2, BLACK, colw, leading=18)
    draw_exit(c, xs[2] + 8, y + 8, colw - 40)

    # ---- row 3: three stories ------------------------------------------
    y0 = 660
    c.hline(28, y0, W - 56, INK, 3)
    # D: UN hunger appeal
    y = y0 + 14
    c.text(xs[0], y, "UNITED NATIONS  •  AID", 2, RED)
    y += 22
    y = c.para(xs[0], y, "UN SEEKS $2.8BN", 3, INK, colw, leading=26)
    y = c.para(xs[0], y, "TO FIGHT HUNGER", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[0], y,
               "Guterres appealed for $2.8bn to tackle famine risk in "
               "the Horn of Africa.",
               2, BLACK, colw, leading=18)
    draw_wheat(c, xs[0] + 8, y + 8, colw - 40)
    # E: Record El Nino
    y = y0 + 14
    c.text(xs[1], y, "CLIMATE  •  WEATHER", 2, RED)
    y += 22
    y = c.para(xs[1], y, "STRONGEST EL", 3, INK, colw, leading=26)
    y = c.para(xs[1], y, "NINO ON RECORD", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[1], y,
               "The strongest El Nino ever recorded is set to peak in "
               "December-January, the UN said.",
               2, BLACK, colw, leading=18)
    draw_sun_waves(c, xs[1] + 8, y + 8, colw - 40)
    # F: Turkey quake
    y = y0 + 14
    c.text(xs[2], y, "TURKEY  •  DISASTER", 2, RED)
    y += 22
    y = c.para(xs[2], y, "QUAKE HITS", 3, INK, colw, leading=26)
    y = c.para(xs[2], y, "CENTRAL TURKEY", 3, INK, colw, leading=26)
    y += 4
    y = c.para(xs[2], y,
               "A magnitude 5.5 earthquake struck Corum province, "
               "Turkey's disaster agency said.",
               2, BLACK, colw, leading=18)
    draw_quake(c, xs[2] + 8, y + 8, colw - 40)

    # ---- briefs ---------------------------------------------------------
    y0 = 872
    c.rect(0, y0, W, 4, RED)
    c.text(28, y0 + 12, "ALSO TODAY", 2, RED)
    briefs = ("Maria Ressa testifies at Duterte's ICC trial  •  "
              "Estonia closes its Russia border  •  "
              "Trump and Xi to meet at the G20 on 14-15 Dec  •  "
              "Israel coalition turmoil  •  "
              "Nepal flood toll jumps to 5,366")
    c.para(28, y0 + 32, briefs, 2, BLACK, W - 56, leading=16)

    # ---- markets strip ---------------------------------------------------
    y0 = 956
    c.rect(0, y0, W, 36, NAVY)
    c.text(28, y0 + 11, "MARKETS", 2, GOLD)
    c.text(150, y0 + 11,
           "Rupee ~92.74 per $  •  RBI policy decision due today",
           2, WHITE)

    # ---- footer ----------------------------------------------------------
    c.text(28, 1000, "All stories reported 4 Dec 2026.", 2, GREY)
    c.text_right(W - 28, 1000,
                 "Sources: Reuters, AP, NBC, Jagran Josh", 2, GREY)
    return c


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = build().png_bytes()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (path, len(data)))


if __name__ == "__main__":
    main()
