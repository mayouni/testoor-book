"""Compose the covers of the Testoor book from the author's illustration of Testour and the AYOUNI logo.

The setting is the house's (the Aicha book's and the Zayn book's tools/make_cover.py): one column of type at the left,
the picture large, cut by the right edge; the faces are the book's own (assets/fonts: EB Garamond, Inter). Page
2194 x 2868, twice the logical 1097 x 1434. The words are read from src/structure.yaml and nowhere else.

The picture (assets/cover/source/testour.webp, 1312 x 1199, a watercolour on a ground of 254 254 254, the file the author
supplied on 2026-12-01) is scaled and nothing else: never redrawn, regenerated, recoloured or cut out. A watercolour has
no outline, and the white of the house's walls is the white of its paper: nothing in the file says where a wall ends and
the paper begins. So the picture always stands on white.

Three fronts were drawn for the author to choose from, and he chose the white one (RULINGS.md, TESTOOR-D03):

    white     the whole page is the picture's paper.
    noir      a dark band carries the title; the picture stands on a white field under it.
    colour    the same, the band in the blue of the picture's own awnings.

The back is drawn on the white ground, in the same faces and on the same column. The tagline of the title block opens
it; the description is made of the sentences of the book's contents (src/structure.yaml, back_*), never new prose; then
the author, the imprint, the free reader's address with its QR code (decoded and checked), the shelf and the licence.

A line of type that would touch a painted pixel stops the build; so does a block that would touch another, and a
subtitle or a line of small capitals whose last line is one word alone.

    python tools/make_cover.py            the three fronts, three-fronts.png (the three side by side), the back, and
                                          cover.png and back.png in the ground the author chose (cover_ground)
    python tools/make_cover.py --heights 1040 960 900
                                          the chosen front with the picture at each height given, and
                                          picture-heights.png, side by side: for the author to choose a size from
    python tools/make_cover.py --styles   the chosen front with the subtitle in each of its three settings, and
                                          subtitle-styles.png, side by side: for the author to choose a setting from
    python tools/make_cover.py --try "first line|second line" "..."
                                          the chosen front with each subtitle given, a line break at each bar, and
                                          subtitle-candidates.png, side by side: for the author to choose a subtitle from
    python tools/make_cover.py --short    the covers of the short book, from short/structure.yaml into short/assets/cover
    python tools/make_cover.py --pin      print the SHA-256 of the picture, to set PICTURE_SHA256 when the author changes it
"""
import hashlib
import io
import shutil
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "cover" / "source"
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "cover"
TITLE_BLOCK = ROOT / "src" / "structure.yaml"
PICTURE_SHA256 = "5278e1e598f1ec42475691713211e42a9b09143bc19eeb7f9e638a294a35df54"   # the file the author supplied
K = 2                                   # drawn at twice the logical 1097 x 1434
LW, LH = 1097, 1434
W, H = LW * K, LH * K
PLACES = "TUNIS · NIAMEY · PARIS · 2026"

WHITE = (255, 255, 255)
INK = (20, 20, 20)
QUIET = (110, 110, 106)
BODY = (58, 56, 52)
RULE = (200, 198, 192)
BLUE = (4, 86, 152)                     # the blue of the picture's awnings: the accent of the white ground
# The inks of the fronts are taken from the picture: the blue of its awnings, the orange of its pomegranates.
# `second` is the ink of the subtitle's secondary section: quieter than the accent of its main line.
VARIATIONS = {
    "white": {"band": None, "title": INK, "accent": BLUE, "second": (92, 104, 118), "logo": None},
    "noir": {"band": (24, 26, 34), "title": (247, 241, 225), "accent": (247, 150, 72), "second": (198, 194, 184),
             "logo": (247, 241, 225)},
    "colour": {"band": (6, 70, 132), "title": (250, 243, 226), "accent": (252, 186, 108), "second": (204, 218, 232),
               "logo": (250, 243, 226)},
}

# The subtitle has two levels (the author, 2026-12-01: "Separate between the main line after the title and the
# secondary section"): its main line, and under it a secondary section. Three settings were drawn for him to choose from.
#   a   the main line larger, in the accent; the secondary section smaller, in a quieter ink
#   b   the main line upright, in the title's ink, as a second line of the title; the secondary section in italic accent
#   c   the main line larger, in the accent; the secondary section opens on a line of small capitals
SUBTITLE_STYLES = ("a", "b", "c")

LEFT = 84                               # logical px: the column of type
BAND = 504                              # logical px: the height of the band of the noir and colour variations
# The picture, per layout: its logical height and where its top stands. Its left edge is not chosen: it is the leftmost
# place at which no painted pixel comes within CLEAR of the author's name or of the line under it, and never so far left
# that less than PAST of the picture runs past the right edge of the page.
FOOT = 1370                             # logical px: the foot of the picture on the white front, on the type's foot
PLACE = {
    # white: its foot on the line of the type's foot, cut by the right edge. The author, 2026-12-01: "I feel the image
    # should be a bit smaller", then, of three sizes shown, "Right" (RULINGS.md, TESTOOR-D10 and D11): 890, from 1040.
    "page": {"height": 890, "top": FOOT - 890},
    "field": {"height": 935, "top": BAND - 89},     # under the band, which hides the corner of roof above the awning
}
CLEAR = 22                              # logical px between a line of type and the nearest painted pixel
PAST = 40                               # logical px of the picture, at least, past the right edge

_FACES = {"garamond": "EBGaramond-normal.woff2", "garamond-i": "EBGaramond-italic.woff2", "inter": "Inter-normal.woff2"}
_fonts = {}


def font(name, size):
    key = (name, size)
    if key not in _fonts:
        data = (FONTS / _FACES[name]).read_bytes()
        _fonts[key] = ImageFont.truetype(io.BytesIO(data), round(size * K), layout_engine=ImageFont.Layout.RAQM)
    return _fonts[key]


def _advances(text, fnt):
    """Each letter's advance, with the face's own kerning toward the next letter."""
    return [fnt.getlength(c + text[i + 1]) - fnt.getlength(text[i + 1]) if i + 1 < len(text) else fnt.getlength(c)
            for i, c in enumerate(text)]


def text_width(text, fnt, tracking=0.0):
    if not tracking:
        return fnt.getlength(text)
    return sum(_advances(text, fnt)) + tracking * fnt.size * (len(text) - 1)


def draw_text(d, x, y, text, fnt, fill, tracking=0.0):
    """One line at logical x, y (its top left); returns its box in page pixels."""
    x0 = x * K
    if not tracking:
        d.text((x0, y * K), text, font=fnt, fill=fill)
        return d.textbbox((x0, y * K), text, font=fnt)
    start = x0
    for c, adv in zip(text, _advances(text, fnt)):
        d.text((x0, y * K), c, font=fnt, fill=fill)
        x0 += adv + tracking * fnt.size
    top, bottom = d.textbbox((start, y * K), text, font=fnt)[1::2]
    return (round(start), top, round(x0), bottom)


def picture(height):
    """The author's picture at a logical height, and the mask of its painted pixels."""
    path = SRC / "testour.webp"
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != PICTURE_SHA256:
        raise SystemExit(f"assets/cover/source/testour.webp is not the file the author supplied (sha256 {got})")
    im = Image.open(path).convert("RGB")
    # the paper around the painting (254 254 254 in the file, with the grain of its compression) is made the page's white,
    # from the four edges inward, so that no edge of the file shows on the page; a painted pixel is never touched
    a = np.asarray(im)
    near = Image.fromarray(((a.min(axis=2) >= 246) * 255).astype(np.uint8), "L").copy()   # a copy: fromarray's is read-only
    for x in range(0, im.width, 8):
        for seed in ((x, 0), (x, im.height - 1)):
            if near.getpixel(seed) == 255:
                ImageDraw.floodfill(near, seed, 128)
    for y in range(0, im.height, 8):
        for seed in ((0, y), (im.width - 1, y)):
            if near.getpixel(seed) == 255:
                ImageDraw.floodfill(near, seed, 128)
    paper = np.asarray(near) == 128
    if not paper[0, 0] or paper.mean() < 0.2:
        raise SystemExit("the cover: the paper around the painting was not found from the edges of the file")
    im = Image.fromarray(np.where(paper[..., None], np.uint8(255), a).astype(np.uint8), "RGB")
    h = round(height * K)
    w = round(im.width * h / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    painted = Image.fromarray(((np.asarray(im).min(axis=2) < 236) * 255).astype(np.uint8), "L")
    return im, painted


def logo(width, colour):
    """The AYOUNI logo at a logical width: in its own colours when `colour` is None, else in one ink."""
    im = Image.open(SRC / "ayouni-logo.png").convert("RGBA")
    im = im.crop(im.getbbox())
    im = im.resize((round(width * K), round(im.height * width * K / im.width)), Image.LANCZOS)
    if colour is None:
        return im
    mark = Image.new("RGBA", im.size, colour + (255,))
    mark.putalpha(im.split()[3])
    return mark


def draw_subtitle(d, st, v, style):
    """The subtitle in two levels: its main line, a space, its secondary section. Returns the boxes of its lines."""
    main, second = st["subtitle_main"], st["subtitle_secondary"]
    if len(second[-1].split()) < 2:
        raise SystemExit("the cover: the subtitle's last line is one word alone")
    boxes = []
    if style == "b":
        boxes.append(draw_text(d, LEFT - 1, 346, main, font("garamond", 38), v["title"]))
        y = 346 + 62
        for line in second:
            boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 32), v["accent"]))
            y += 41
    elif style == "c":
        boxes.append(draw_text(d, LEFT, 348, main, font("garamond-i", 39), v["accent"]))
        y = 348 + 66
        boxes.append(draw_text(d, LEFT + 1, y, second[0].rstrip(":").upper(), font("inter", 16), v["second"], tracking=0.2))
        y += 34
        for line in second[1:]:
            boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 31), v["second"]))
            y += 40
    else:
        boxes.append(draw_text(d, LEFT, 348, main, font("garamond-i", 39), v["accent"]))
        y = 348 + 62
        for line in second:
            boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 31), v["second"]))
            y += 40
    return boxes


def make_front(st, name, subtitle=None, out=None, style=None, height=None):
    """One front. `subtitle`, when given, is drawn as plain lines, each a group of sense kept whole; else the title
    block's subtitle is drawn in two levels, in the setting `style` (the title block's subtitle_style when None)."""
    style = style or st.get("subtitle_style", "a")
    v = VARIATIONS[name]
    place = PLACE["field" if v["band"] else "page"]
    if height and not v["band"]:                    # a trial of the picture's size, its foot kept where it is
        place = {"height": height, "top": FOOT - height}
    cover = Image.new("RGBA", (W, H), WHITE + (255,))
    pic, mask = picture(place["height"])
    py = place["top"] * K
    # the two lines at the foot of the page are measured first: the picture stands clear of them
    probe = ImageDraw.Draw(Image.new("L", (W, H)))
    foot = [draw_text(probe, LEFT, 1302, st["author"].upper(), font("inter", 26), 255, tracking=0.26),
            draw_text(probe, LEFT, 1352, PLACES, font("inter", 14), 255, tracking=0.22)]
    m = np.asarray(mask) > 0
    px = LW * K + PAST * K - pic.width
    for b in foot:
        rows = m[max(0, b[1] - CLEAR * K - py):max(0, b[3] + CLEAR * K - py)]
        cols = np.where(rows.any(axis=0))[0]
        if len(cols):
            px = max(px, b[2] + CLEAR * K - int(cols.min()))
    cover.paste(pic, (px, py))
    painted = Image.new("L", (W, H), 0)
    painted.paste(mask, (px, py))
    if v["band"]:
        cover.paste(Image.new("RGBA", (W, BAND * K), v["band"] + (255,)), (0, 0))
        painted.paste(0, (0, 0, W, BAND * K))
    d = ImageDraw.Draw(cover)

    cover.alpha_composite(logo(150, v["logo"]), (LEFT * K, 86 * K))
    boxes = [draw_text(d, LEFT - 4, 196, st["title"], font("garamond", 118), v["title"])]
    if subtitle:
        if len(subtitle[-1].split()) < 2:
            raise SystemExit("the cover: the subtitle's last line is one word alone")
        y = 352
        for line in subtitle:
            boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 37), v["accent"]))
            y += 47
    else:
        boxes += draw_subtitle(d, st, v, style)
    # under the band the author's name stands on the white field, in the page's dark ink
    boxes.append(draw_text(d, LEFT, 1302, st["author"].upper(), font("inter", 26), INK, tracking=0.26))
    boxes.append(draw_text(d, LEFT, 1352, PLACES, font("inter", 14), QUIET, tracking=0.22))

    # no letter stands on the picture, and every line stays inside the page's margin
    margin = 12 * K
    for b in boxes:
        if b[2] > W - 60 * K:
            raise SystemExit(f"the cover {name}: a line of type runs to {round(b[2] / K)} px, past the right margin")
        if v["band"] and b[1] < BAND * K < b[3]:
            raise SystemExit(f"the cover {name}: a line of type crosses the foot of the band")
        region = painted.crop((max(0, b[0] - margin), max(0, b[1] - margin), min(W, b[2] + margin), min(H, b[3] + margin)))
        if region.getbbox():
            raise SystemExit(f"the cover {name}: a line of type at {tuple(round(c / K) for c in b)} px touches the picture")

    out = out or OUT / f"cover-{name}.png"
    cover.convert("RGB").save(out, optimize=True)
    print("wrote", out.name, cover.size, f"the picture {pic.width} x {pic.height} at ({px}, {py});",
          f"{len(boxes)} lines of type, none on the picture")
    return out


BODY_SIZES = (27, 26, 25, 24, 23, 22)   # logical px: the description takes the largest that fits


def spaced_lines(d, x, y, text, fnt, fill, tracking, maxw):
    """Small capitals tracked, wrapped to maxw, no line ending on one word alone; returns the y under the last line."""
    lines, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if text_width(t, fnt, tracking) <= maxw * K or not line:
            line = t
        else:
            lines.append(line)
            line = w
    lines.append(line)
    # a last line of one word takes a word from the line above
    if len(lines) > 1 and len(lines[-1].split()) < 2 and len(lines[-2].split()) > 2:
        head = lines[-2].split()
        lines[-2], lines[-1] = " ".join(head[:-1]), head[-1] + " " + lines[-1]
    if len(lines) > 1 and len(lines[-1].split()) < 2:
        raise SystemExit(f"the back cover: a line of small capitals ends on one word alone ({lines[-1]!r})")
    for ln in lines:
        draw_text(d, x, y, ln, fnt, fill, tracking)
        y += round(fnt.size / K * 1.55)
    return y


def rich(d, x, y, text, size, maxw, fill, bold_fill, lead=1.45, write=True):
    """A paragraph with **bold** runs, wrapped to maxw at logical size; the bold is the face thickened, as the reader does.
    No paragraph ends on one word alone. Returns the y under it."""
    fnt = font("garamond", size)
    runs, bold = [], False
    for part in text.split("**"):
        runs += [(w, bold) for w in part.split()]
        bold = not bold
    space = fnt.getlength(" ")

    def width(w, b):
        return fnt.getlength(w) + (2 if b else 0)

    lines, cur, cw = [], [], 0.0
    for w, b in runs:
        wl = width(w, b)
        if cur and cw + space + wl > maxw * K:
            lines.append(cur)
            cur, cw = [], 0.0
        cw += (space if cur else 0) + wl
        cur.append((w, b))
    lines.append(cur)
    if len(lines) > 1 and len(lines[-1]) < 2 and len(lines[-2]) > 2:      # the last line is never one word
        lines[-1].insert(0, lines[-2].pop())
    for ln in lines:
        x0 = x * K
        for w, b in ln:
            if write:
                d.text((x0, y * K), w, font=fnt, fill=bold_fill if b else fill, stroke_width=1 if b else 0,
                       stroke_fill=bold_fill if b else None)
            x0 += width(w, b) + space
        y += round(size * lead)
    return y


def qr_code(url, size, dark, light):
    """The free reader's address as a QR code, module by module, with its quiet zone, then read back."""
    import cv2
    import segno
    q = segno.make(url, error="m", micro=False)
    m = [list(r) for r in q.matrix]
    n, quiet = len(m), 4
    cell = (size * K) // (n + 2 * quiet)
    im = Image.new("RGB", (cell * (n + 2 * quiet),) * 2, light)
    dq = ImageDraw.Draw(im)
    for r, row in enumerate(m):
        for c, v in enumerate(row):
            if v:
                x0, y0 = (c + quiet) * cell, (r + quiet) * cell
                dq.rectangle((x0, y0, x0 + cell - 1, y0 + cell - 1), fill=dark)
    got, _, _ = cv2.QRCodeDetector().detectAndDecode(np.asarray(im.convert("L")))
    if got != url:
        raise SystemExit(f"the back cover: the QR code reads {got!r}, not {url!r}")
    return im


def portrait(size):
    """The author's portrait (assets/cover/source/author.png, from his own press material) as a disc, never enlarged."""
    ph = Image.open(SRC / "author.png").convert("RGB")
    side = min(ph.size)
    px = round(size * K)
    if px > side:
        raise SystemExit(f"the back cover: the portrait would be enlarged ({side} px to {px} px)")
    ph = ph.crop(((ph.width - side) // 2, (ph.height - side) // 2, (ph.width + side) // 2, (ph.height + side) // 2))
    ph = ph.resize((px, px), Image.LANCZOS)
    big = Image.new("L", (px * 4, px * 4), 0)
    ImageDraw.Draw(big).ellipse((0, 0, px * 4 - 1, px * 4 - 1), fill=255)
    return ph, big.resize((px, px), Image.LANCZOS)


def make_back(st, body, write=True):
    """The back cover on the white ground, its description at `body` px; returns the free space above the author
    (negative: it overflows)."""
    back = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(back)
    right = LW - LEFT
    tw = right - LEFT

    # the title and the subtitle in small capitals, a line for each of the subtitle's groups of sense
    y = 72
    for i, group in enumerate(st["subtitle_sense"]):
        line = (f"{st['title']} · {group}" if i == 0 else group).upper()
        y = spaced_lines(d, LEFT, y, line, font("inter", 14), QUIET, 0.16, tw)
    y += 16
    for sentence in st["tagline"].replace(". ", ".\n").split("\n"):
        box = draw_text(d, LEFT - 3, y, sentence, font("garamond", 60), INK)
        if box[2] > right * K:
            raise SystemExit(f"the back cover: a sentence of the tagline runs past the column ({sentence!r})")
        y += 70
    y += 22
    d.rectangle((LEFT * K, y * K, (LEFT + 64) * K, (y + 4) * K), fill=BLUE)
    y += 34

    for para in st["back_blurb"]:
        if para.startswith("## "):
            y += 6
            draw_text(d, LEFT, y, para[3:].upper(), font("inter", 14), BLUE, tracking=0.16)
            y += 30
        else:
            y = rich(d, LEFT, y, para, body, tw, BODY, INK, write=write) + round(body / 2)
    if write:
        draw_text(d, LEFT, y + 2, st["back_runs"], font("inter", 17), INK)
    end_blurb = y + 30

    band = 1176                                     # the hairline above the imprint
    top = band - 186                                # the author's block
    if not write or end_blurb > top - 24:
        return top - 24 - end_blurb
    ph, mask = portrait(118)
    back.paste(ph, (LEFT * K, top * K), mask)
    tx = LEFT + 118 + 30
    draw_text(d, tx, top + 4, st["author"].upper(), font("inter", 16), INK, tracking=0.2)
    note_end = rich(d, tx, top + 36, st["back_author_note"], 18, right - tx, BODY, INK, lead=1.42)
    if note_end > band - 16:
        raise SystemExit(f"the back cover: the author's note runs into the imprint ({note_end - (band - 16)} px too long)")

    d.rectangle((LEFT * K, band * K, right * K, band * K + 1), fill=RULE)
    lg = logo(150, None)
    back.paste(lg, (LEFT * K, (band + 34) * K), lg)
    draw_text(d, LEFT, band + 34 + round(lg.height / K) + 16, st["series"].upper(), font("inter", 14), QUIET, tracking=0.2)

    qr = qr_code(st["back_url"], 140, INK, WHITE)
    back.paste(qr, (right * K - qr.width, (band + 22) * K))
    rest = st["back_url"].split("://", 1)[1]
    host, path = "/".join(rest.split("/", 2)[0:2]) + "/", rest.split("/", 2)[2]
    qx = right - round(qr.width / K) - 22
    f1, f2 = font("inter", 19), font("inter", 15)
    for i, (s, f, c) in enumerate(((st["back_free"], f1, INK), (host, f2, QUIET), (path, f2, QUIET))):
        draw_text(d, qx - round(f.getlength(s) / K), band + 40 + (0, 36, 60)[i], s, f, c)

    foot = 1378
    fc = font("inter", 14)
    cat = st["back_category"].upper()
    lic = st["back_licence"].upper()
    draw_text(d, LEFT, foot, cat, fc, QUIET, tracking=0.12)
    lw = text_width(lic, fc, 0.12) / K
    draw_text(d, right - round(lw), foot, lic, fc, QUIET, tracking=0.12)
    if LEFT + text_width(cat, fc, 0.12) / K > right - lw - 30:
        raise SystemExit("the back cover: the shelf and the licence touch")

    out = OUT / "back.png"
    back.save(out, optimize=True)
    print("wrote", out.name, back.size, f"body {body} px, {top - 24 - end_blurb} px free above the author")
    return top - 24 - end_blurb


def side_by_side(paths, name):
    """Pages side by side on a grey table, at a third of their size, for a first look."""
    w, h, gap = W // 3, H // 3, 36
    sheet = Image.new("RGB", (len(paths) * (w + gap) + gap, h + 2 * gap), (150, 150, 150))
    for i, p in enumerate(paths):
        sheet.paste(Image.open(p).resize((w, h), Image.LANCZOS), (gap + i * (w + gap), gap))
    out = OUT / name
    sheet.save(out, optimize=True)
    print("wrote", out.name, sheet.size)


def main():
    global OUT, TITLE_BLOCK
    if "--short" in sys.argv:           # the short book: its own title block and folder, the same picture and setting
        OUT, TITLE_BLOCK = ROOT / "short" / "assets" / "cover", ROOT / "short" / "structure.yaml"
        OUT.mkdir(parents=True, exist_ok=True)
    if "--pin" in sys.argv:
        print(hashlib.sha256((SRC / "testour.webp").read_bytes()).hexdigest())
        return
    st = yaml.safe_load(TITLE_BLOCK.read_text(encoding="utf-8"))
    chosen = st.get("cover_ground", "white")
    if chosen not in VARIATIONS:
        raise SystemExit(f"src/structure.yaml: cover_ground is one of {', '.join(VARIATIONS)}")
    if " ".join(st["subtitle_sense"]).lower() != st["subtitle"].lower():
        raise SystemExit("src/structure.yaml: subtitle_sense, joined, is not the subtitle")
    if (st["subtitle_main"] + ", " + " ".join(st["subtitle_secondary"])).lower() != st["subtitle"].lower():
        raise SystemExit("src/structure.yaml: subtitle_main and subtitle_secondary, joined by a comma, are not the subtitle")
    if st.get("subtitle_style", "a") not in SUBTITLE_STYLES:
        raise SystemExit(f"src/structure.yaml: subtitle_style is one of {', '.join(SUBTITLE_STYLES)}")
    if "--heights" in sys.argv:
        hs = [int(x) for x in sys.argv[sys.argv.index("--heights") + 1:]]
        paths = [make_front(st, chosen, None, OUT / f"picture-height-{h}.png", None, h) for h in hs]
        side_by_side(paths, "picture-heights.png")
        return
    if "--styles" in sys.argv:
        paths = [make_front(st, chosen, None, OUT / f"subtitle-style-{x}.png", x) for x in SUBTITLE_STYLES]
        side_by_side(paths, "subtitle-styles.png")
        return
    if "--try" in sys.argv:
        tries = sys.argv[sys.argv.index("--try") + 1:]
        if not tries:
            raise SystemExit('--try wants one subtitle or more, each as "first line|second line"')
        paths = [make_front(st, chosen, [g.strip() for g in t.split("|")], OUT / f"subtitle-{chr(97 + i)}.png")
                 for i, t in enumerate(tries)]
        side_by_side(paths, "subtitle-candidates.png")
        return
    if "--short" in sys.argv:           # the author chose the front for the first book: one is drawn
        make_front(st, chosen)
    else:
        side_by_side([make_front(st, n) for n in VARIATIONS], "three-fronts.png")
    shutil.copyfile(OUT / f"cover-{chosen}.png", OUT / "cover.png")
    if chosen != "white":
        raise SystemExit("the back cover is drawn on the white ground only: the author chose the white front")
    for body in BODY_SIZES:
        if make_back(st, body, write=False) >= 0:
            break
    else:
        raise SystemExit(f"the back cover's description does not fit at {BODY_SIZES[-1]} px: shorten it in src/structure.yaml")
    make_back(st, body)
    side_by_side([OUT / "cover.png", OUT / "back.png"], "front-and-back.png")
    print(f"cover.png and back.png are the {chosen} ground")


if __name__ == "__main__":
    main()
