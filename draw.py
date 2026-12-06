#!/usr/bin/env python3
"""Draw the news-image-20261206 entry: a one-page newspaper front
page summing up Sunday 6 December 2026 world news.

Layout follows the proven Dec 5 v2 exactly (see
~/workspace/makefun/news-image-20261205/draw.py): 1024x1024,
masthead 100px, numbers strip, 6 featured stories (2 rows of 3)
with headline, one-sentence body, status badge and a pictogram
drawn in code, a one-line DATE CHECK naming the other-day stories
left out, and 24 more stories in a world-in-brief grid (3 columns
x 8 rows, 15pt type). 30 stories, 24+ countries, 6 continents.

Difference from Dec 5: the story set lives in stories.json next to this
file instead of being hardcoded, so the follow-up builder (who fills
the 25 still-unverified slots) edits data, not drawing code. The
script REFUSES to render while any slot in stories.json is marked
"todo": true — a partial image must never be mistaken for final.
Run it twice and the PNG bytes are identical (deterministic).

Story rule (same as Dec 5): a story counts as Dec 6 if its first major
reporting is dated 6 December 2026 OR the event itself occurred on
Dec 6. Dec 5 events reported Dec 5 go in the DATE CHECK line, never
in headlines. See dec6-research.md for the verification record.
The follow-up build filled all 25 remaining slots with verified
Dec 6 stories at ~14:15 UTC on Dec 6 (see the follow-up section of
dec6-research.md) and rewrote this file in its own session, adding
the football pictogram for the SEC final. Four timed outcomes had
not yet landed at render time and stay as previews, honestly framed
as today events: Chess Game 10 (result ~19:00 UTC), the CFP bracket
(17:00 UTC), the Eisenkot announcement (Sunday evening), and the
Abu Dhabi GP winner (race ending ~14:35 UTC — updated if it lands
before the render, otherwise the race-today framing stands).

Pure Pillow drawing: every pixel is produced by this script
(rectangles, polygons, ellipses, arcs and DejaVu system fonts).
No external images, no network. Text overflow is a hard error,
not a silent clip: wrap() results are asserted to fit their
allotted lines, and draw_featured() asserts the body ends inside
its card.

Usage: python3 draw.py [output-path]   (default: entry.png next to this file)
"""
import json
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 22)
RED = (178, 34, 34)
GREY = (96, 94, 88)
BLUE = (31, 78, 140)
GOLD = (212, 160, 32)
GREEN = (0, 110, 80)
ORANGE = (200, 110, 0)

BADGE_COLORS = {"GREEN": GREEN, "BLUE": BLUE, "RED": RED, "ORANGE": ORANGE}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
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


def wrap_fit(draw, text, fnt, max_w, max_lines, what):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise SystemExit(
            f"TEXT OVERFLOW in {what}: {len(lines)} lines > {max_lines}: {text!r}")
    return lines


def text_block(draw, x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, color, size=15):
    f = font(SANS_B, size)
    w = int(draw.textlength(label, font=f)) + 16
    draw.rounded_rectangle([x, y, x + w, y + size + 8], radius=4, fill=color)
    draw.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- pictograms
# Every pic function draws ONLY inside [x, x+w] x [y, y+h].
def pic_jet(d, x, y, w, h):
    """F-16 over the sea, rescue boat below (Hormuz)."""
    d.rectangle([x, y, x + w, y + h // 2], fill=(10, 20, 40))
    d.rectangle([x, y + h // 2, x + w, y + h], fill=(20, 60, 110))
    cx, cy = x + w // 2, y + h // 4
    d.polygon([(cx - 34, cy), (cx + 30, cy - 4), (cx + 40, cy),
               (cx + 30, cy + 4)], fill=(200, 200, 200))
    d.polygon([(cx - 6, cy), (cx - 20, cy - 10), (cx - 2, cy - 2)],
              fill=(160, 160, 160))
    d.polygon([(cx - 6, cy), (cx - 20, cy + 10), (cx - 2, cy + 2)],
              fill=(160, 160, 160))
    d.polygon([(cx - 30, cy - 2), (cx - 26, cy - 10), (cx - 22, cy - 2)],
              fill=(160, 160, 160))
    bx, by = x + w - 52, y + h - 16
    d.polygon([(bx, by), (bx + 34, by), (bx + 28, by + 10), (bx + 6, by + 10)],
              fill=(255, 140, 0))
    d.rectangle([bx + 12, by - 8, bx + 16, by], fill=(255, 255, 255))


def pic_mountain(d, x, y, w, h):
    """Rocky ridge over a mine camp (Reko Diq, Balochistan)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    d.polygon([(x, y + h), (x + w // 3, y + 6), (x + 2 * w // 3, y + h)],
              fill=(120, 90, 60))
    d.polygon([(x + w // 3, y + h), (x + 2 * w // 3, y + 2),
               (x + w, y + h)], fill=(90, 70, 50))
    d.polygon([(x + w // 3 - 8, y + 6), (x + w // 3 + 8, y + 6),
               (x + w // 3, y + 16)], fill=(255, 255, 255))
    cx = x + w // 2
    d.rectangle([cx - 26, y + h - 16, cx + 26, y + h - 6], fill=(70, 70, 70))
    d.rectangle([cx - 26, y + h - 22, cx + 26, y + h - 16], fill=(178, 34, 34))


def pic_scales(d, x, y, w, h):
    """Scales of justice (Fort Hood execution)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx = x + w // 2
    d.rectangle([cx - 2, y + 4, cx + 2, y + h - 10], fill=(90, 90, 90))
    d.line([(cx - 30, y + 10), (cx + 30, y + 10)], fill=(90, 90, 90), width=3)
    for sx in (cx - 30, cx + 30):
        d.line([(sx, y + 10), (sx - 12, y + 26)], fill=(90, 90, 90), width=2)
        d.line([(sx, y + 10), (sx + 12, y + 26)], fill=(90, 90, 90), width=2)
        d.pieslice([sx - 13, y + 24, sx + 13, y + 38], 0, 180,
                   fill=(212, 160, 32))
    d.rectangle([cx - 16, y + h - 10, cx + 16, y + h - 4], fill=(90, 90, 90))


def pic_chip(d, x, y, w, h):
    """AI chip with pins (reuse if a chip/AI story becomes featured)."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    cx, cy = x + w // 2, y + h // 2
    for i in range(5):
        px = cx - 28 + i * 14
        d.line([(px, y + 6), (px, cy - 16)], fill=(120, 160, 220), width=2)
        d.line([(px, cy + 16), (px, y + h - 6)], fill=(120, 160, 220), width=2)
    for i in range(3):
        py = cy - 14 + i * 14
        d.line([(x + 6, py), (cx - 16, py)], fill=(120, 160, 220), width=2)
        d.line([(cx + 16, py), (x + w - 6, py)], fill=(120, 160, 220),
               width=2)
    d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(0, 130, 110),
                outline=(255, 255, 255))
    d.text((cx - 11, cy - 11), "AI", font=font(SANS_B, 18),
           fill=(255, 255, 255))


def pic_eye(d, x, y, w, h):
    """Watchful eye (MI6 chief's warning, Doha Forum)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 52, cy - 14, cx + 52, cy + 14],
              outline=(24, 24, 22), width=3)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(31, 78, 140))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(10, 10, 10))
    d.ellipse([cx + 4, cy - 8, cx + 9, cy - 3], fill=(255, 255, 255))


def pic_flame(d, x, y, w, h):
    """Bushfire flame (Australia heatwave)."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 20, 10))
    cx = x + w // 2
    d.polygon([(cx - 22, y + h - 4), (cx - 26, y + 18), (cx - 8, y + 4),
               (cx - 2, y + 14), (cx + 10, y + 2), (cx + 24, y + 20),
               (cx + 20, y + h - 4)], fill=(255, 110, 0))
    d.polygon([(cx - 10, y + h - 4), (cx - 12, y + 24), (cx, y + 14),
               (cx + 10, y + 26), (cx + 10, y + h - 4)],
              fill=(255, 200, 0))


def pic_shield(d, x, y, w, h):
    """Shield with rising sun (Japan defence budget)."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 20, cy - 16), (cx + 20, cy - 16), (cx + 20, cy + 2),
               (cx, cy + 18), (cx - 20, cy + 2)], fill=(255, 255, 255),
              outline=(212, 160, 32))
    d.ellipse([cx - 9, cy - 10, cx + 9, cy + 8], fill=(178, 34, 34))


def pic_clock(d, x, y, w, h):
    """Clock at midnight (Eisenkot's government deadline)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19],
              outline=(24, 24, 22), width=3, fill=(255, 255, 255))
    d.line([(cx, cy), (cx, cy - 13)], fill=(178, 34, 34), width=3)
    d.line([(cx, cy), (cx + 7, cy - 9)], fill=(24, 24, 22), width=3)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(24, 24, 22))


def pic_chess(d, x, y, w, h):
    """Mini chessboard with two kings (Game 10, Geneva)."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    sq = 11
    bx = x + (w - 8 * sq) // 2
    by = y + (h - 4 * sq) // 2
    for r in range(4):
        for c in range(8):
            fill = (240, 217, 181) if (r + c) % 2 == 0 else (181, 136, 99)
            d.rectangle([bx + c * sq, by + r * sq,
                         bx + (c + 1) * sq, by + (r + 1) * sq], fill=fill)
    d.ellipse([bx + 3 * sq + 1, by + 1 * sq + 1, bx + 4 * sq - 1,
               by + 2 * sq - 1], fill=(255, 255, 255),
              outline=(24, 24, 22))
    d.ellipse([bx + 4 * sq + 1, by + 2 * sq + 1, bx + 5 * sq - 1,
               by + 3 * sq - 1], fill=(24, 24, 22),
              outline=(255, 255, 255))


def pic_car(d, x, y, w, h):
    """Formula 1 car side profile (Abu Dhabi GP)."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 225, 235))
    gy = y + h - 8
    d.line([(x + 6, gy), (x + w - 6, gy)], fill=(120, 120, 120), width=2)
    d.polygon([(x + 16, gy - 6), (x + w - 74, gy - 12), (x + w - 34, gy - 12),
               (x + w - 16, gy - 6)], fill=(178, 34, 34))
    d.rectangle([x + w - 34, gy - 24, x + w - 30, gy - 12], fill=(178, 34, 34))
    d.rectangle([x + w - 40, gy - 24, x + w - 30, gy - 21], fill=(178, 34, 34))
    d.ellipse([x + w // 2 - 4, gy - 20, x + w // 2 + 4, gy - 12],
              fill=(255, 255, 255), outline=(24, 24, 22))
    for wx in (x + w // 4, x + 3 * w // 4):
        d.ellipse([wx - 9, gy - 9, wx + 9, gy + 9], fill=(10, 10, 10))
        d.ellipse([wx - 3, gy - 3, wx + 3, gy + 3], fill=(180, 180, 180))


def pic_trophy(d, x, y, w, h):
    """Gold trophy cup (College Football Playoff bracket)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 26, cy - 14, cx - 10, cy + 2], outline=(212, 160, 32),
              width=3)
    d.ellipse([cx + 10, cy - 14, cx + 26, cy + 2], outline=(212, 160, 32),
              width=3)
    d.polygon([(cx - 16, cy - 16), (cx + 16, cy - 16), (cx + 11, cy + 2),
               (cx - 11, cy + 2)], fill=(212, 160, 32))
    d.rectangle([cx - 3, cy + 2, cx + 3, cy + 12], fill=(212, 160, 32))
    d.rectangle([cx - 14, cy + 12, cx + 14, cy + 18], fill=(212, 160, 32))


def pic_badge(d, x, y, w, h):
    """Police shield (DGP conference, Tirupati)."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    cx, cy = x + w // 2, y + h // 2
    d.polygon([(cx - 17, cy - 16), (cx + 17, cy - 16), (cx + 17, cy + 2),
               (cx, cy + 18), (cx - 17, cy + 2)], fill=(255, 255, 255),
              outline=(212, 160, 32))
    d.ellipse([cx - 7, cy - 8, cx + 7, cy + 6], fill=(31, 78, 140))
    d.ellipse([cx - 2, cy - 3, cx + 2, cy + 1], fill=(255, 255, 255))


def pic_ball(d, x, y, w, h):
    """American football with laces (SEC Championship, Atlanta)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 52, cy - 14, cx + 52, cy + 14], fill=(120, 70, 30))
    d.line([(cx - 22, cy), (cx + 22, cy)], fill=(255, 255, 255), width=3)
    for lx in (-16, -8, 0, 8, 16):
        d.line([(cx + lx, cy - 5), (cx + lx, cy + 5)],
               fill=(255, 255, 255), width=2)


# Registry: stories.json names a pic per featured story. F6 (SEC final)
# uses the new pic_ball, added by the follow-up builder in its own
# session; the other pictograms come from the Dec 5 layout.
PICS = {"jet": pic_jet, "mountain": pic_mountain, "scales": pic_scales,
        "chip": pic_chip, "eye": pic_eye, "flame": pic_flame,
        "shield": pic_shield, "clock": pic_clock, "chess": pic_chess,
        "car": pic_car, "trophy": pic_trophy, "badge": pic_badge,
        "ball": pic_ball}


def load_stories():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "stories.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    missing = [s.get("slot", "?") for s in
               data.get("featured", []) + data.get("briefs", [])
               if s.get("todo")]
    if missing:
        raise SystemExit(
            "STORY SET INCOMPLETE — fill these slots in stories.json "
            "with verified Dec 6 stories first: " + ", ".join(missing))
    if len(data["featured"]) != 6 or len(data["briefs"]) != 24:
        raise SystemExit(
            f"STORY SET WRONG SIZE: {len(data['featured'])} featured + "
            f"{len(data['briefs'])} briefs, need 6 + 24")
    for s in data["featured"]:
        if s["pic"] not in PICS:
            raise SystemExit(
                f"NO PICTOGRAM for {s['slot']}: add pic_{s['pic']} to "
                "draw.py and register it in PICS")
        if s["badge"][1] not in BADGE_COLORS:
            raise SystemExit(f"BADGE COLOUR unknown in {s['slot']}: "
                             f"{s['badge'][1]}")
    return data


def draw_featured(d, x, y, w, h, s):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(200, 195, 180), width=1)
    pic_h = 44
    PICS[s["pic"]](d, x + 10, y + 8, w - 20, pic_h)
    d.rectangle([x + 10, y + 8, x + w - 10, y + 8 + pic_h],
                outline=(180, 175, 160))
    color = tuple(s["color"])
    tag_w = tag(d, x + 10, y + pic_h + 16, s["tag"], color, size=14)
    blabel, bcolor = s["badge"]
    bf = font(SANS_B, 12)
    bw = int(d.textlength(blabel, font=bf))
    if tag_w + 8 + bw > w - 20:
        raise SystemExit(
            f"TAG+BADGE OVERFLOW in {s['tag']}: {tag_w + 8 + bw}px > {w - 20}")
    d.text((x + 10 + tag_w + 8, y + pic_h + 19), blabel, font=bf,
           fill=BADGE_COLORS[bcolor])
    hf = font(SANS_B, 20)
    lines = wrap_fit(d, s["head"], hf, w - 20, 2, s["tag"] + " head")
    yy = text_block(d, x + 10, y + pic_h + 44, w - 20, lines, hf, leading=22)
    bf2 = font(SANS, 15)
    max_body = 2 if h > 170 else 1
    blines = wrap_fit(d, s["body"], bf2, w - 20, max_body,
                      s["tag"] + " body")
    end = text_block(d, x + 10, yy + 4, w - 20, blines, bf2,
                     fill=(60, 58, 52), leading=17)
    if end > y + h - 4:
        raise SystemExit(
            f"FEATURED OVERFLOW in {s['tag']}: body ends {end - y}px "
            f"into a {h}px card")


def draw_brief(d, x, y, w, h, item):
    label, color, head = item["label"], tuple(item["color"]), item["head"]
    d.rectangle([x, y, x + 4, y + h - 6], fill=color)
    tf = font(SANS_B, 12)
    d.text((x + 10, y), label, font=tf, fill=color)
    hf = font(SANS, 15)
    lines = wrap_fit(d, head, hf, w - 10, 2, label + " brief")
    text_block(d, x + 10, y + 16, w - 10, lines, hf, leading=19)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    data = load_stories()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (100px; title 40pt, date 28pt)
    d.rectangle([0, 0, W, 100], fill=INK)
    d.text((24, 8), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 40),
           fill=(247, 243, 232))
    d.text((24, 56), "SUNDAY  6  DECEMBER  2026",
           font=font(SANS_B, 28), fill=(255, 196, 0))
    right = data["masthead_count"]
    d.text((W - 24 - int(d.textlength(right, font=font(SANS_B, 18))), 66),
           right, font=font(SANS_B, 18), fill=(200, 198, 190))
    d.rectangle([0, 100, W, 104], fill=RED)

    # numbers strip (104-132)
    d.rectangle([0, 104, W, 132], fill=(233, 220, 180))
    nf = font(SANS_B, 14)
    lw = int(d.textlength(data["numbers_label"], font=nf))
    iw = int(d.textlength(data["numbers_items"], font=nf))
    if 24 + lw + iw > W - 24:
        raise SystemExit(
            f"NUMBERS STRIP OVERFLOW: {24 + lw + iw}px > {W - 24}")
    d.text((24, 112), data["numbers_label"], font=nf, fill=RED)
    d.text((24 + lw, 112), data["numbers_items"], font=nf, fill=INK)

    # featured row 1: 3 cards, h=176
    y1, h1 = 140, 176
    widths1 = [384, 288, 288]
    xx = 24
    for s, w in zip(data["featured"][:3], widths1):
        draw_featured(d, xx, y1, w, h1, s)
        xx += w + 8

    # featured row 2: 3 cards, h=158
    y2, h2 = 324, 158
    xx = 24
    for s in data["featured"][3:]:
        draw_featured(d, xx, y2, 320, h2, s)
        xx += 320 + 8

    # world in brief: 24 stories, 3 columns x 8 rows. Row height 52.
    by = 490
    d.text((24, by), "AROUND THE WORLD  —  24 MORE STORIES",
           font=font(SANS_B, 19), fill=INK)
    d.line([(24, by + 28), (W - 24, by + 28)], fill=(180, 175, 160), width=1)
    # date-check line (524)
    df = font(SANS, 12)
    dbf = font(SANS_B, 12)
    dlw = int(d.textlength(data["datecheck_label"], font=dbf))
    dtw = int(d.textlength(data["datecheck_text"], font=df))
    if 24 + dlw + dtw > W - 24:
        raise SystemExit(
            f"DATE-CHECK OVERFLOW: {24 + dlw + dtw}px > {W - 24}")
    d.text((24, 524), data["datecheck_label"], font=dbf, fill=RED)
    d.text((24 + dlw, 524), data["datecheck_text"], font=df, fill=GREY)
    row_h, col_w = 52, 320
    for i, item in enumerate(data["briefs"]):
        col, row = i % 3, i // 3
        draw_brief(d, 24 + col * (col_w + 8), 546 + row * row_h,
                   col_w, row_h, item)

    # footer (line 964; sources 2 lines at 16px leading; tagline at
    # 1008 so its descenders end ~1021, inside the 1024px page)
    fy = 964
    d.line([(24, fy), (W - 24, fy)], fill=(180, 175, 160), width=1)
    ff = font(SANS, 13)
    slines = wrap_fit(d, data["sources"], ff, W - 48, 2, "footer sources")
    yy = fy + 8
    for line in slines:
        d.text((24, yy), line, font=ff, fill=GREY)
        yy += 16
    d.text((24, yy + 4),
           "THE WORLD IN ONE PAGE  —  drawn in code, no photographs  •  "
           "30 stories, 24+ countries, 6 continents",
           font=font(SANS_B, 13), fill=GREY)

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
