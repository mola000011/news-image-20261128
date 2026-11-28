# SPDX-License-Identifier: MIT
"""Render the entry image for make.fun news-image-20261128.

Draws a one-page newspaper front page that sums up the world news of
Saturday, November 28, 2026 in a single 1024x1024 PNG. Every headline
was cross-checked against at least two independent news roundups of
that day (AP / Reuters wire summaries and daily world-news digests).
The program entrypoint (main.py) copies the rendered entry.png to the
output directory; this script is the build tool that produces it.

Layout is measured, not fixed: each story row is as tall as the
tallest card in it, so wrapped headlines can never overlap the next
row (the failure mode of the first draft).
"""

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (247, 243, 234)
INK = (20, 24, 29)
MUTED = (90, 100, 114)
RED = (179, 35, 42)
BLUE = (29, 78, 137)
RULE = (196, 188, 168)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = FONT_DIR + "/DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width with the given font."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def line_height(fnt, gap):
    ascent, descent = fnt.getmetrics()
    return ascent + descent + gap


def draw_wrapped(draw, xy, text, fnt, fill, max_width, line_gap=4):
    x, y = xy
    step = line_height(fnt, line_gap)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def wrapped_height(draw, text, fnt, max_width, line_gap=4):
    return len(wrap(draw, text, fnt, max_width)) * line_height(fnt, line_gap)


# ---------------------------------------------------------------- stories
# (region tag, headline, one-line detail) — all reported on 28 Nov 2026.
LEAD_TAG = "AFGHANISTAN · ASADABAD, KUNAR"
LEAD_HEAD = "Blast beside Afghan school kills 7 students"
LEAD_DETAIL = (
    "An explosion at a mining-explosives depot beside a middle school "
    "in Asadabad tore through classrooms on Saturday morning: 7 "
    "students killed, nearly 100 injured."
)

STORIES = [
    ("UKRAINE",
     "Russia claims record 1,246 drones downed overnight",
     "Kyiv says Russia launched 162 drones, and proposes a Black Sea "
     "ceasefire so food exports can flow."),
    ("SAUDI ARABIA",
     "Houthi cruise missile aimed at Riyadh intercepted",
     "Saudi air defences destroyed it over the capital — the third "
     "weapon type fired at the kingdom in 72 hours."),
    ("GAZA",
     "Israeli strike kills two Doctors Without Borders staff",
     "MSF says they died outside a Gaza City clinic late Friday; its "
     "staff killed in Gaza now total 17."),
    ("TAIWAN",
     "Taiwan votes as China sends 33 warplanes nearby",
     "Local elections in 22 cities and counties, plus a referendum on "
     "the nuclear-free energy policy."),
    ("AUSTRALIA",
     "Labor loses Victoria after 12 years in power",
     "A conservative landslide ends Labor's run; Jess Wilson is set "
     "to become premier."),
    ("SPAIN",
     "Spain votes Sunday in a snap general election",
     "Final polls put the People's Party ahead of Sánchez's "
     "Socialists, with Vox third."),
    ("KENYA",
     "Cult leader guilty over 123 followers' deaths",
     "A Mombasa court convicted Paul Mackenzie over the Shakahola "
     "starvation deaths."),
    ("PERU",
     "Military helicopter crash in VRAEM kills eight",
     "The Air Force helicopter went down on a rescue mission; the "
     "pilot was the sole survivor."),
]

BRIEFS = (
    "IN BRIEF · US disables a ship it says breached the Iran blockade "
    "in the Gulf of Oman · Germany passes a record €556bn budget for "
    "2027 · Uganda begins Africa's first mRNA Ebola vaccine trial · "
    "Argentina bars its central bank from printing money for the "
    "government · Myanmar wedding airstrike kills around 20"
)

MARKETS = (
    "MARKETS · S&P 500 7,297 +1.6% · Nasdaq +2.3% · Gold $3,669 +3.8% "
    "· Brent crude $90.84 −4.0%"
)

FOOTER_H = 56


def card_height(draw, head, detail, head_f, body_f, col_w):
    h = 22  # tag line
    h += wrapped_height(draw, head, head_f, col_w, line_gap=3)
    h += 2
    h += wrapped_height(draw, detail, body_f, col_w, line_gap=3)
    return h


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 40
    right = W - margin

    # Masthead ------------------------------------------------------------
    d.rectangle([0, 0, W, 100], fill=INK)
    masthead = font(SERIF_BOLD, 50)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=masthead)
    d.text(((W - tw) / 2, 22), title, font=masthead, fill=WHITE)

    # Date band -----------------------------------------------------------
    d.rectangle([0, 100, W, 150], fill=RED)
    date_f = font(SANS_BOLD, 32)
    date_text = "SATURDAY · NOVEMBER 28, 2026"
    tw = d.textlength(date_text, font=date_f)
    d.text(((W - tw) / 2, 107), date_text, font=date_f, fill=WHITE)

    y = 168

    # Lead story ----------------------------------------------------------
    d.text((margin, y), LEAD_TAG, font=font(SANS_BOLD, 19), fill=RED)
    y += 28
    y = draw_wrapped(d, (margin, y), LEAD_HEAD, font(SERIF_BOLD, 40),
                     INK, right - margin, line_gap=5)
    y += 2
    y = draw_wrapped(d, (margin, y), LEAD_DETAIL, font(SANS, 18),
                     INK, right - margin, line_gap=4)
    y += 12
    d.line([margin, y, right, y], fill=INK, width=3)
    y += 12

    # Story grid: two columns, measured row heights -----------------------
    col_w = (right - margin - 28) // 2
    col_x = [margin, margin + col_w + 28]
    tag_f = font(SANS_BOLD, 15)
    head_f = font(SANS_BOLD, 19)
    body_f = font(SANS, 14)
    for row in range(0, len(STORIES), 2):
        pair = STORIES[row:row + 2]
        heights = [card_height(d, head, detail, head_f, body_f, col_w)
                   for (_tag, head, detail) in pair]
        for i, (tag, head, detail) in enumerate(pair):
            cx = col_x[i]
            d.text((cx, y), tag, font=tag_f, fill=BLUE)
            hy = draw_wrapped(d, (cx, y + 22), head, head_f, INK,
                              col_w, line_gap=3)
            draw_wrapped(d, (cx, hy + 2), detail, body_f, MUTED,
                         col_w, line_gap=3)
        y += max(heights) + 8
    y += 2
    d.line([margin, y, right, y], fill=RULE, width=2)
    y += 12

    # Briefs ---------------------------------------------------------------
    y = draw_wrapped(d, (margin, y), BRIEFS, font(SANS, 15), INK,
                     right - margin, line_gap=3)
    assert y < H - FOOTER_H - 8, f"content overflows: y={y}"

    # Footer ----------------------------------------------------------------
    d.rectangle([0, H - FOOTER_H, W, H], fill=INK)
    foot_f = font(SANS_BOLD, 18)
    tw = d.textlength(MARKETS, font=foot_f)
    d.text(((W - tw) / 2, H - 38), MARKETS, font=foot_f, fill=WHITE)

    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    render("entry.png")
    print("wrote entry.png")
