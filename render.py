#!/usr/bin/env python3
"""Render the news-image-20261204 front page.

Draws a newspaper front page, 'THE WORLD TODAY — Friday 4 December 2026',
with Pillow only. Deterministic: fixed palette, fixed fonts, no timestamps,
no randomness. Output: entry.png, 1024x1024, under 1 MiB.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (176, 42, 30)
BLUE = (29, 78, 137)
GOLD = (200, 155, 45)
GREY = (90, 86, 76)
LIGHT = (232, 226, 208)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


def draw_train(draw, x, y, w, h):
    """Simple red armoured train, side view."""
    body_h = int(h * 0.55)
    draw.rounded_rectangle([x, y, x + w, y + body_h], radius=8, fill=RED)
    draw.rectangle([x, y + body_h - 6, x + w, y + body_h + 6], fill=INK)
    # windows
    ww = (w - 40) // 4
    for i in range(4):
        wx = x + 14 + i * (ww + 6)
        draw.rounded_rectangle([wx, y + 12, wx + ww - 8, y + body_h - 14],
                               radius=4, fill=PAPER)
    # wheels
    for i in range(3):
        cx = x + 30 + i * (w // 3)
        draw.ellipse([cx - 12, y + body_h + 2, cx + 12, y + body_h + 26],
                     fill=INK)
        draw.ellipse([cx - 5, y + body_h + 9, cx + 5, y + body_h + 19],
                     fill=GREY)
    # smoke
    for i, r in enumerate((8, 11, 14)):
        draw.ellipse([x + w - 60 - i * 20, y - 52 + i * 6,
                       x + w - 60 - i * 20 + r * 2, y - 52 + i * 6 + r * 2],
                      outline=GREY, width=3)
    # track
    draw.line([(x - 10, y + body_h + 30), (x + w + 10, y + body_h + 30)],
              fill=INK, width=4)


def draw_chart(draw, x, y, w, h):
    """Descending market line with axes."""
    draw.line([(x, y), (x, y + h)], fill=INK, width=3)
    draw.line([(x, y + h), (x + w, y + h)], fill=INK, width=3)
    pts = [(x + 6, y + 8), (x + w * 0.3, y + h * 0.3),
           (x + w * 0.55, y + h * 0.45), (x + w * 0.8, y + h * 0.75),
           (x + w - 6, y + h - 8)]
    draw.line(pts, fill=RED, width=5, joint="curve")
    draw.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6],
                 fill=RED)


def draw_rocket(draw, x, y, w, h):
    """Simple Falcon-style rocket, nose up."""
    cx = x + w // 2
    # flame
    draw.polygon([(cx - 12, y + h - 22), (cx + 12, y + h - 22), (cx, y + h)],
                 fill=(230, 120, 30))
    # body
    draw.rounded_rectangle([cx - 22, y + 18, cx + 22, y + h - 22], radius=10,
                           fill=(240, 240, 238), outline=INK, width=3)
    # nose cone
    draw.polygon([(cx - 22, y + 22), (cx + 22, y + 22), (cx, y)], fill=RED)
    # window
    draw.ellipse([cx - 9, y + 34, cx + 9, y + 52], fill=BLUE, outline=INK,
                 width=2)
    # fins
    draw.polygon([(cx - 22, y + h - 46), (cx - 38, y + h - 18),
                  (cx - 22, y + h - 18)], fill=RED)
    draw.polygon([(cx + 22, y + h - 46), (cx + 38, y + h - 18),
                  (cx + 22, y + h - 18)], fill=RED)
    # stars
    for sx, sy in ((x + 6, y + 6), (x + w - 10, y + 26), (x + 12, y + h - 40)):
        draw.text((sx, sy), "*", font=font(SANS_B, 20), fill=GOLD)


def draw_cricket(draw, x, y, w, h):
    """Cricket bat and red ball."""
    # bat, leaning
    draw.rounded_rectangle([x + 18, y + 8, x + 52, y + h - 26], radius=6,
                           fill=(214, 178, 120), outline=INK, width=3)
    draw.rectangle([x + 28, y - 2, x + 42, y + 12], fill=(120, 80, 40))
    # ball
    draw.ellipse([x + w - 52, y + h - 52, x + w - 12, y + h - 12], fill=RED,
                 outline=INK, width=2)
    draw.arc([x + w - 52, y + h - 52, x + w - 12, y + h - 12],
             start=200, end=340, fill=PAPER, width=2)
    # stumps
    for i in range(3):
        sx = x + w - 90 + i * 12
        draw.line([(sx, y + h - 34), (sx, y + h - 6)], fill=GOLD, width=5)


def draw_helmet(draw, x, y, w, h):
    """Blue peacekeeper helmet, side view."""
    # dome (top half of an ellipse)
    draw.chord([x + 6, y + 6, x + w - 6, y + h - 14], 180, 360, fill=BLUE,
               outline=INK, width=2)
    # brim
    draw.rounded_rectangle([x, y + h - 26, x + w, y + h - 14], radius=4,
                           fill=BLUE, outline=INK, width=2)
    # star
    draw.text((x + w // 2 - 9, y + 12), "*", font=font(SANS_B, 26),
              fill=PAPER)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    # ---- masthead ----
    f_mast = font(SERIF_B, 72)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 34), title, font=f_mast, fill=INK)
    rule(d, 36, 138, W - 36, 3)
    f_date = font(SANS_B, 27)
    d.text((36, 150), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=RED)
    f_tag = font(SANS, 20)
    tag = "ONE DAY  ·  ONE PAGE  ·  THE NEWS THAT MATTERED"
    d.text((W - 36 - d.textlength(tag, font=f_tag), 153), tag, font=f_tag,
           fill=GREY)
    rule(d, 36, 188, W - 36, 2)

    # ---- lead story: Kim returns home ----
    f_kick = font(SANS_B, 20)
    d.text((36, 204), "ASIA  ·  DIPLOMACY", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 37)
    d.text((36, 232), "KIM HEADS HOME AFTER", font=f_head, fill=INK)
    d.text((36, 280), "FIRST STATE VISIT TO CHINA", font=f_head, fill=INK)
    f_body = font(SANS, 21)
    para(d, 36, 340,
         "North Korea's leader crossed back over the border at dawn aboard "
         "his armoured train after summit talks with Xi Jinping in Beijing. "
         "Pyongyang says the visit took ties to a new stage.",
         f_body, 600, 27)
    draw_train(d, 690, 250, 260, 120)
    d.text((690, 392), "Kim's armoured train, Beijing — Tianjin",
           font=font(SANS, 15), fill=GREY)
    rule(d, 36, 448, W - 36, 2)

    # ---- row 2: markets + space ----
    # left: bitcoin
    d.text((36, 466), "MARKETS  ·  CRYPTO", font=f_kick, fill=RED)
    f_h2 = font(SERIF_B, 26)
    d.text((36, 494), "BITCOIN SLIDES", font=f_h2, fill=INK)
    d.text((36, 528), "BELOW $53,000", font=f_h2, fill=INK)
    para(d, 36, 570,
         "Down about 10% to its lowest since August 2024, after the NSA "
         "warning.",
         f_body, 330, 26)
    draw_chart(d, 380, 560, 110, 80)
    # divider
    d.line([(512, 466), (512, 648)], fill=INK, width=2)
    # right: spacex
    d.text((536, 466), "SPACE  ·  CALIFORNIA", font=f_kick, fill=RED)
    d.text((536, 494), "FALCON 9 DUE TO", font=f_h2, fill=INK)
    d.text((536, 528), "LAUNCH TODAY", font=f_h2, fill=INK)
    para(d, 536, 570,
         "SpaceX to loft US spy satellites on mission NROL-132 from "
         "Vandenberg Space Force Base.",
         f_body, 330, 26)
    draw_rocket(d, 880, 540, 90, 100)
    rule(d, 36, 664, W - 36, 2)

    # ---- row 3: sport + society ----
    d.text((36, 682), "SPORT  ·  CRICKET", font=f_kick, fill=RED)
    d.text((36, 710), "SCORCHERS WIN SUPER OVER", font=f_h2, fill=INK)
    d.text((36, 744), "TO REACH WBBL FINAL", font=f_h2, fill=INK)
    para(d, 36, 786,
         "Perth beat Brisbane Heat in a tie-break. Beth Mooney's unbeaten "
         "century set it up.",
         f_body, 330, 26)
    draw_cricket(d, 400, 780, 100, 80)
    d.line([(512, 682), (512, 864)], fill=INK, width=2)
    d.text((536, 682), "MIDDLE EAST  ·  GAZA", font=f_kick, fill=RED)
    d.text((536, 710), "GAZA FORCE TO DEPLOY", font=f_h2, fill=INK)
    d.text((536, 744), "WITHIN 60 DAYS", font=f_h2, fill=INK)
    para(d, 536, 786,
         "500 peacekeepers to enter Gaza within 60 days, after Israel "
         "approved a pilot force.",
         f_body, 330, 26)
    draw_helmet(d, 885, 780, 88, 84)
    rule(d, 36, 880, W - 36, 2)

    # ---- ticker ----
    d.rectangle([36, 896, W - 36, 978], fill=INK)
    f_tick = font(SANS_B, 19)
    d.text((52, 902), "ALSO TODAY", font=f_tick, fill=GOLD)
    f_tick2 = font(SANS, 18)
    d.text((52, 928),
           "Tiger Woods returns to golf after two years out  ·  Sydney braces "
           "for 37°C heat",
           font=f_tick2, fill=PAPER)
    d.text((52, 950),
           "France and UK host Paris talks on Russia's shadow fleet  ·  "
           "Woolworths ruling due",
           font=f_tick2, fill=PAPER)
    f_foot = font(SANS, 14)
    foot = ("Sources: Reuters, ABC News, CoinDesk, SpaceX. "
            "Compiled Friday 4 December 2026.")
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, 986), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
