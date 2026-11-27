"""Thursday 26 November 2026, in one picture.

A newspaper front page. Six stories, each drawn first and captioned
second: the picture panel of every story carries its key fact as a
big number or banner printed INSIDE the picture, so a viewer who
reads no headline at all can still say what happened:

  1. Kuwait -- a drone over a desert compound, banner: 2 KILLED.
  2. Kyiv -- a night skyline under missile trails, banner: 7 WOUNDED.
  3. Ibiza -- a capsized tanker in the sea, banner: 7,000 TONNES.
  4. Guinea-Bissau -- a ballot box, banner: 2028.
  5. Brussels -- EU flags split down the middle, banner: NO DEAL.
  6. Riyadh -- missiles stopped in the night sky, banner: INTERCEPTED.

Every story is an event of 26 November 2026, checked by event date,
not by the date it was first seen in print. Nothing here is a guess
presented as fact: no next-meeting date is written for the EU summit
(the reports disagree), and no casualty figure beyond what the
sources reported. No body paragraphs anywhere. All geometry is
fixed: no clock, no network, no random numbers, so two runs write
the same bytes. Writes $MAKEFUN_OUTPUT_DIR/entry.png, or /output.
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
EDGE = 24

INK = (16, 22, 32)
PAPER = (247, 242, 232)
CARD = (255, 255, 255)
NAVY = (15, 29, 50)
NIGHT = (18, 36, 64)
DUSK = (232, 126, 52)
SAND = (214, 164, 96)
SEA = (18, 84, 128)
DEEP = (10, 48, 84)
GOLD = (198, 155, 28)
PALE = (233, 197, 92)
WHITE = (255, 255, 255)
GREY = (71, 80, 93)
MIST = (150, 158, 170)
RED = (184, 27, 27)
FLAME = (232, 110, 24)
EMBER = (245, 176, 44)
TEAL = (13, 115, 143)
GREEN = (0, 122, 61)
BLUE = (28, 77, 215)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


class Canvas:
    """A thin wrapper around ImageDraw with centred text and banners."""

    def __init__(self, image):
        self.d = ImageDraw.Draw(image)
        self.img = image

    def box(self, xy, fill, outline=None, width=1, radius=0):
        if radius:
            self.d.rounded_rectangle(xy, radius=radius, fill=fill,
                                     outline=outline, width=width)
        else:
            self.d.rectangle(xy, fill=fill, outline=outline, width=width)

    def line(self, points, fill, width=1):
        self.d.line(points, fill=fill, width=width)

    def ellipse(self, xy, fill):
        self.d.ellipse(xy, fill=fill)

    def polygon(self, points, fill):
        self.d.polygon(points, fill=fill)

    def text(self, xy, s, fnt, fill):
        self.d.text(xy, s, font=fnt, fill=fill)

    def text_w(self, s, fnt):
        return self.d.textlength(s, font=fnt)

    def centred(self, cx, y, s, fnt, fill):
        self.d.text((cx - self.text_w(s, fnt) / 2, y), s, font=fnt, fill=fill)

    def wrap(self, s, fnt, max_w):
        """Greedy word wrap; returns a list of lines that fit max_w."""
        words = s.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if self.text_w(trial, fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def banner(self, xy, label, size, bg, fg=WHITE, pad=10):
        """A filled ribbon with centred bold text; returns its height."""
        x, y, w = xy
        h = size + pad * 2
        self.box((x, y, x + w, y + h), fill=bg)
        f = font(SANS, size)
        self.centred(x + w / 2, y + pad - 2, label, f, fg)
        return h

    def starburst(self, cx, cy, r_out, r_in, points, fill):
        """A many-pointed burst (explosion) centred on cx, cy."""
        import math
        pts = []
        for i in range(points * 2):
            r = r_out if i % 2 == 0 else r_in
            a = math.pi * i / points - math.pi / 2
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.polygon(pts, fill)


def sky_bands(c, box, top, bottom):
    """Horizontal dusk/night bands, top colour to bottom colour."""
    x0, y0, x1, y1 = box
    steps = 24
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        yy0 = y0 + (y1 - y0) * i / steps
        yy1 = y0 + (y1 - y0) * (i + 1) / steps
        c.box((x0, yy0, x1, yy1), fill=col)


# ---------------------------------------------------------------- scenes
# Every scene draws its story in pictures only. The big fact is
# printed inside the scene, never in the headline area below it.


def scene_kyiv(c, box):
    """Night skyline, missile trails, two bursts. Banner: 7 WOUNDED."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky_bands(c, box, (10, 20, 44), (38, 62, 96))
    for sx, sy, r in [(0.12, 0.14, 2), (0.3, 0.08, 2), (0.52, 0.18, 2),
                      (0.7, 0.07, 3), (0.88, 0.16, 2), (0.44, 0.05, 2)]:
        c.ellipse((x0 + w * sx - r, y0 + h * sy - r,
                   x0 + w * sx + r, y0 + h * sy + r), fill=PALE)
    # skyline blocks with lit windows
    base = y1 - h * 0.30
    for bx, bw, bh in [(0.02, 0.16, 0.42), (0.20, 0.12, 0.58), (0.34, 0.18, 0.34),
                       (0.54, 0.13, 0.50), (0.69, 0.14, 0.38), (0.85, 0.13, 0.55)]:
        c.box((x0 + w * bx, base - h * bh, x0 + w * (bx + bw), base),
              fill=(8, 14, 30))
        for wy in range(3):
            for wx in range(2):
                c.box((x0 + w * (bx + 0.03 + wx * 0.05), base - h * bh + 8 + wy * 14,
                       x0 + w * (bx + 0.05 + wx * 0.05), base - h * bh + 16 + wy * 14),
                      fill=PALE)
    c.box((x0, base, x1, y1), fill=(8, 14, 30))
    # missile trails arcing down from the sky
    c.line([(x0 + w * 0.18, y0 + h * 0.06), (x0 + w * 0.42, y0 + h * 0.52)],
           fill=EMBER, width=5)
    c.line([(x0 + w * 0.82, y0 + h * 0.10), (x0 + w * 0.62, y0 + h * 0.48)],
           fill=EMBER, width=5)
    # explosion bursts where the trails land
    c.starburst(x0 + w * 0.42, base - 6, 34, 16, 10, FLAME)
    c.starburst(x0 + w * 0.42, base - 6, 20, 9, 10, EMBER)
    c.starburst(x0 + w * 0.62, base - 2, 26, 12, 10, FLAME)
    c.starburst(x0 + w * 0.62, base - 2, 14, 7, 10, PALE)
    # the fact, inside the picture
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "7 WOUNDED", 34, RED)


def scene_kuwait(c, box):
    """Desert dusk, a compound, a drone, one flash. Banner: 2 KILLED."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky_bands(c, box, (240, 150, 70), (196, 96, 48))
    c.ellipse((x0 + w * 0.78, y0 + h * 0.10, x0 + w * 0.78 + 44,
               y0 + h * 0.10 + 44), fill=PALE)
    # dunes
    c.polygon([(x0, y1), (x0, y1 - h * 0.34), (x0 + w * 0.5, y1 - h * 0.22),
               (x1, y1 - h * 0.38), (x1, y1)], fill=SAND)
    c.polygon([(x0, y1), (x0, y1 - h * 0.16), (x0 + w * 0.6, y1 - h * 0.08),
               (x1, y1 - h * 0.18), (x1, y1)], fill=(190, 138, 74))
    # compound: low buildings with a tower
    c.box((x0 + w * 0.08, y1 - h * 0.42, x0 + w * 0.34, y1 - h * 0.20),
          fill=(120, 82, 52))
    c.box((x0 + w * 0.38, y1 - h * 0.58, x0 + w * 0.48, y1 - h * 0.20),
          fill=(100, 66, 42))
    c.box((x0 + w * 0.40, y1 - h * 0.66, x0 + w * 0.46, y1 - h * 0.58),
          fill=(100, 66, 42))
    # drone: body, arms, four rotors (drawn large, it is the story)
    dx, dy = x0 + w * 0.68, y0 + h * 0.28
    c.box((dx - 22, dy - 9, dx + 22, dy + 9), fill=INK)
    c.line([(dx - 30, dy - 16), (dx + 30, dy + 16)], fill=INK, width=5)
    c.line([(dx - 30, dy + 16), (dx + 30, dy - 16)], fill=INK, width=5)
    for rx, ry in [(dx - 34, dy - 20), (dx + 34, dy - 20),
                   (dx - 34, dy + 20), (dx + 34, dy + 20)]:
        c.ellipse((rx - 11, ry - 4, rx + 11, ry + 4), fill=(60, 66, 76))
    # flash on the tower roof
    c.starburst(x0 + w * 0.43, y1 - h * 0.62, 22, 10, 9, PALE)
    c.starburst(x0 + w * 0.43, y1 - h * 0.62, 12, 6, 9, FLAME)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "2 KILLED", 34, RED)


def scene_tanker(c, box):
    """A capsized tanker in a grey-blue sea. Banner: 7,000 TONNES."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky_bands(c, box, (176, 196, 208), (120, 150, 172))
    horizon = y0 + h * 0.42
    c.box((x0, horizon, x1, y1), fill=SEA)
    for wy in range(4):
        yy = horizon + 14 + wy * 16
        c.line([(x0 + 8, yy), (x1 - 8, yy)], fill=(120, 170, 200), width=2)
    # oil slick
    c.ellipse((x0 + w * 0.42, y1 - h * 0.30, x0 + w * 0.98, y1 - h * 0.10),
              fill=(20, 26, 34))
    # capsized hull: thick, tilted, half under the waterline; the red
    # stripe is the upturned bottom of the ship, showing above water
    hull = [(x0 + w * 0.06, horizon + 30), (x0 + w * 0.62, horizon - 10),
            (x0 + w * 0.66, horizon + 16), (x0 + w * 0.10, horizon + 52)]
    c.polygon(hull, fill=(24, 28, 36))
    c.polygon([(x0 + w * 0.06, horizon + 30), (x0 + w * 0.62, horizon - 10),
               (x0 + w * 0.63, horizon + 0), (x0 + w * 0.07, horizon + 40)],
              fill=(150, 40, 30))
    # funnel on the hull's high end, mast on the low end
    c.box((x0 + w * 0.56, horizon - 44, x0 + w * 0.62, horizon - 12),
          fill=(24, 28, 36))
    c.line([(x0 + w * 0.16, horizon + 10), (x0 + w * 0.16, horizon - 30)],
           fill=(24, 28, 36), width=5)
    # lifeboat with two figures, clear of the banner
    bx, by = x0 + w * 0.70, y1 - h * 0.38
    c.box((bx, by, bx + 52, by + 14), fill=FLAME)
    c.ellipse((bx + 12, by - 14, bx + 24, by - 2), fill=INK)
    c.ellipse((bx + 30, by - 14, bx + 42, by - 2), fill=INK)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "7,000 TONNES", 32, DEEP)


def scene_ballot(c, box):
    """A ballot box and a paper, in green-yellow-red. Banner: 2028."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.box(box, fill=(238, 240, 244))
    # three vertical stripes: green, yellow, red
    for i, col in enumerate([GREEN, (242, 198, 44), RED]):
        c.box((x0 + w * i / 3, y0, x0 + w * (i + 1) / 3, y0 + h * 0.16),
              fill=col)
    # ballot box
    bx0, by0 = x0 + w * 0.22, y0 + h * 0.42
    bx1, by1 = x0 + w * 0.78, y0 + h * 0.82
    c.box((bx0, by0, bx1, by1), fill=NAVY)
    c.box((bx0 - 8, by0 - 14, bx1 + 8, by0 + 4), fill=NAVY)
    c.box((x0 + w * 0.42, by0 - 8, x0 + w * 0.58, by0 - 2), fill=INK)
    # ballot paper sliding in
    c.polygon([(x0 + w * 0.44, by0 - 46), (x0 + w * 0.56, by0 - 46),
               (x0 + w * 0.58, by0 - 8), (x0 + w * 0.42, by0 - 8)],
              fill=WHITE)
    c.line([(x0 + w * 0.46, by0 - 38), (x0 + w * 0.54, by0 - 38)],
           fill=GREY, width=2)
    c.line([(x0 + w * 0.46, by0 - 30), (x0 + w * 0.54, by0 - 30)],
           fill=GREY, width=2)
    # star on the box
    c.starburst(x0 + w * 0.50, y0 + h * 0.62, 20, 9, 5, GOLD)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "2028", 36, NAVY)


def scene_eu(c, box):
    """EU flags on poles, split by a crack. Banner: NO DEAL."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c.box(box, fill=(226, 232, 240))
    # three flags
    for i in range(3):
        fx = x0 + w * (0.12 + i * 0.30)
        c.line([(fx, y0 + h * 0.18), (fx, y1 - h * 0.30)], fill=INK, width=4)
        c.box((fx, y0 + h * 0.18, fx + w * 0.24, y0 + h * 0.44), fill=BLUE)
        for s in range(12):
            import math
            a = 2 * math.pi * s / 12
            sx = fx + w * 0.12 + 14 * math.cos(a)
            sy = y0 + h * 0.31 + 11 * math.sin(a)
            c.ellipse((sx - 2, sy - 2, sx + 2, sy + 2), fill=PALE)
    # the split: a jagged crack down the middle flag
    crack = [(x0 + w * 0.50, y0 + h * 0.14), (x0 + w * 0.46, y0 + h * 0.30),
             (x0 + w * 0.53, y0 + h * 0.46), (x0 + w * 0.47, y0 + h * 0.62),
             (x0 + w * 0.52, y0 + h * 0.78), (x0 + w * 0.48, y1 - h * 0.28)]
    c.line(crack, fill=RED, width=6)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "NO DEAL", 34, RED)


def scene_intercept(c, box):
    """Two missiles stopped by bursts in the night sky. Banner: INTERCEPTED."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sky_bands(c, box, (10, 20, 44), (36, 58, 92))
    for sx, sy, r in [(0.14, 0.12, 2), (0.86, 0.10, 2), (0.5, 0.06, 2),
                      (0.72, 0.22, 2)]:
        c.ellipse((x0 + w * sx - r, y0 + h * sy - r,
                   x0 + w * sx + r, y0 + h * sy + r), fill=PALE)
    # city lights along the bottom
    c.box((x0, y1 - h * 0.22, x1, y1), fill=(8, 14, 30))
    for i in range(9):
        c.box((x0 + w * (0.05 + i * 0.10), y1 - h * 0.20,
               x0 + w * (0.08 + i * 0.10), y1 - h * 0.13), fill=PALE)
    # two incoming trails from above, stopped by bursts
    c.line([(x0 + w * 0.30, y0 + h * 0.04), (x0 + w * 0.38, y0 + h * 0.42)],
           fill=EMBER, width=5)
    c.line([(x0 + w * 0.72, y0 + h * 0.06), (x0 + w * 0.62, y0 + h * 0.40)],
           fill=EMBER, width=5)
    c.starburst(x0 + w * 0.38, y0 + h * 0.46, 30, 14, 10, FLAME)
    c.starburst(x0 + w * 0.38, y0 + h * 0.46, 17, 8, 10, EMBER)
    c.starburst(x0 + w * 0.62, y0 + h * 0.44, 26, 12, 10, FLAME)
    c.starburst(x0 + w * 0.62, y0 + h * 0.44, 14, 7, 10, PALE)
    # a shield tick under the bursts, gold so it reads on the dark sky
    c.line([(x0 + w * 0.44, y0 + h * 0.62), (x0 + w * 0.50, y0 + h * 0.72),
            (x0 + w * 0.60, y0 + h * 0.54)], fill=GOLD, width=9)
    c.banner((x0 + w * 0.06, y1 - 52, w * 0.88), "INTERCEPTED", 28, TEAL)


# ---------------------------------------------------------------- layout

class Panel:
    """One story: a scene on top, a headline and one line below it."""

    def __init__(self, scene, headline, sub, head_size, sub_size):
        self.scene = scene
        self.headline = headline
        self.sub = sub
        self.head_size = head_size
        self.sub_size = sub_size

    def draw(self, c, box):
        x0, y0, x1, y1 = box
        w = x1 - x0
        c.box(box, fill=CARD, outline=MIST, width=1, radius=10)
        # Measure the text block first, then size the scene to fit:
        # nothing may spill past the card's bottom edge.
        hf = font(SERIF, self.head_size)
        sf = font(SANS_R, self.sub_size)
        head_lines = c.wrap(self.headline, hf, w - 28)
        sub_lines = c.wrap(self.sub, sf, w - 28)
        text_h = (len(head_lines) * (self.head_size + 4)
                  + len(sub_lines) * (self.sub_size + 4) + 14)
        scene_h = (y1 - y0) - text_h - 12
        self.scene(c, (x0 + 6, y0 + 6, x1 - 6, y0 + 6 + scene_h))
        ty = y0 + 6 + scene_h + 10
        for i, ln in enumerate(head_lines):
            c.text((x0 + 14, ty + i * (self.head_size + 4)), ln, hf, INK)
        sy = ty + len(head_lines) * (self.head_size + 4) + 2
        for i, ln in enumerate(sub_lines):
            c.text((x0 + 14, sy + i * (self.sub_size + 4)), ln, sf, GREY)


def masthead(c):
    c.box((EDGE, EDGE, PAGE - EDGE, 118), fill=NAVY, radius=10)
    c.centred(PAGE / 2, 34, "THE WORLD TODAY", font(SERIF, 44), WHITE)
    c.line([(EDGE + 30, 92), (PAGE - EDGE - 30, 92)], fill=GOLD, width=3)
    c.centred(PAGE / 2, 96, "26 NOVEMBER 2026  ·  THURSDAY  ·  6 STORIES",
              font(SANS, 17), PALE)


def footer(c):
    c.centred(PAGE / 2, 984, "ALL EVENTS 26 NOVEMBER 2026  ·  SIX STORIES, ONE DAY",
              font(SANS, 14), GREY)


def build():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    c = Canvas(img)
    masthead(c)
    stories = [
        Panel(scene_kyiv, "KYIV HIT BY NIGHT MISSILES",
              "Mall and two buildings struck — seven wounded", 34, 16),
        Panel(scene_kuwait, "TWO KILLED IN KUWAIT",
              "Drone attack; Iran denies it", 26, 15),
        Panel(scene_tanker, "TANKER CAPSIZES OFF IBIZA",
              "7,000 tonnes of diesel; 17 rescued", 26, 15),
        Panel(scene_ballot, "ELECTION PUT OFF TO 2028",
              "Guinea-Bissau vote delayed", 22, 13),
        Panel(scene_eu, "EU SUMMIT SPLITS — NO DEAL",
              "Budget, $49bn loan not agreed", 22, 13),
        Panel(scene_intercept, "MISSILES STOPPED OVER RIYADH",
              "Two missiles intercepted", 22, 13),
    ]
    # hero across the top, two wides, three narrows
    stories[0].draw(c, (EDGE, 132, PAGE - EDGE, 470))
    stories[1].draw(c, (EDGE, 484, 506, 700))
    stories[2].draw(c, (518, 484, PAGE - EDGE, 700))
    stories[3].draw(c, (EDGE, 714, 342, 970))
    stories[4].draw(c, (354, 714, 670, 970))
    stories[5].draw(c, (682, 714, PAGE - EDGE, 970))
    footer(c)
    return img


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    build().save(out / "entry.png", format="PNG")


if __name__ == "__main__":
    main()
