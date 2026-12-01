"""Compose the front covers of the Testoor book from the author's illustration of Testour and the AYOUNI logo.

The setting is the house's (the Aicha book's and the Zayn book's tools/make_cover.py): one column of type at the left,
the picture large, cut by the right and bottom edges; the faces are the book's own (assets/fonts: EB Garamond, Inter).
Page 2194 x 2868, twice the logical 1097 x 1434. Three variations for the author to choose from: white, noir and colour.

The picture (assets/cover/source/testour.webp, 1312 x 1199, a watercolour on a ground of 254 254 254, the file the author
supplied on 2026-12-01) is scaled and nothing else: never redrawn, regenerated, recoloured or cut out. A watercolour has
no outline, and the white of the house's walls is the white of its paper: nothing in the file says where a wall ends and
the paper begins. So the picture always stands on white.

    white     the whole page is the picture's paper.
    noir      a dark band carries the title; the picture stands on a white field under it.
    colour    the same, the band in the blue of the picture's own awnings.

A line of type that would touch a painted pixel stops the build, and so does a subtitle whose last line is one word.

    python tools/make_cover.py            the three fronts, three-fronts.png (the three side by side), and cover.png in
                                          the ground the author chose (COVER_GROUND)
    python tools/make_cover.py --try "first line|second line" "..."
                                          the chosen front with each subtitle given, a line break at each bar, and
                                          subtitle-candidates.png, side by side: for the author to choose a subtitle from
    python tools/make_cover.py --pin      print the SHA-256 of the picture, to set PICTURE_SHA256 when the author changes it
"""
import hashlib
import io
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "cover" / "source"
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "cover"
PICTURE_SHA256 = "5278e1e598f1ec42475691713211e42a9b09143bc19eeb7f9e638a294a35df54"   # the file the author supplied
K = 2                                   # drawn at twice the logical 1097 x 1434
LW, LH = 1097, 1434
W, H = LW * K, LH * K

# The title block: a proposal until the author rules it (the design's row TESTOOR-BOOK-01 (b)).
TITLE = "Testoor"
SUBTITLE_SENSE = ["Evidence that a program works,", "from the tests it already has"]   # each group whole on its line
AUTHOR = "Mansour Ayouni"
PLACES = "TUNIS · NIAMEY · PARIS · 2026"

WHITE = (255, 255, 255)
INK = (20, 20, 20)
QUIET = (110, 110, 106)
# The inks are taken from the picture: the blue of its awnings, the orange of its pomegranates.
VARIATIONS = {
    "white": {"band": None, "title": INK, "accent": (4, 86, 152), "logo": None},
    "noir": {"band": (24, 26, 34), "title": (247, 241, 225), "accent": (247, 150, 72), "logo": (247, 241, 225)},
    "colour": {"band": (6, 70, 132), "title": (250, 243, 226), "accent": (252, 186, 108), "logo": (250, 243, 226)},
}

COVER_GROUND = "white"                  # the author's choice, 2026-12-01: "Cover white." (RULINGS.md, TESTOOR-D03)

LEFT = 84                               # logical px: the column of type
BAND = 504                              # logical px: the height of the band of the noir and colour variations
# The picture, per layout: its logical height and where its top stands. Its left edge is not chosen: it is the leftmost
# place at which no painted pixel comes within CLEAR of the author's name or of the line under it, and never so far left
# that less than PAST of the picture runs past the right edge of the page.
PLACE = {
    "page": {"height": 1040, "top": 330},           # white: its foot on the line of the type's foot, cut by the right edge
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


def make_front(name, subtitle=None, out=None):
    """One front. `subtitle` is its lines, each a group of sense kept whole (the title block's when None)."""
    subtitle = subtitle or SUBTITLE_SENSE
    v = VARIATIONS[name]
    place = PLACE["field" if v["band"] else "page"]
    cover = Image.new("RGBA", (W, H), WHITE + (255,))
    pic, mask = picture(place["height"])
    py = place["top"] * K
    # the two lines at the foot of the page are measured first: the picture stands clear of them
    probe = ImageDraw.Draw(Image.new("L", (W, H)))
    foot = [draw_text(probe, LEFT, 1302, AUTHOR.upper(), font("inter", 26), 255, tracking=0.26),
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
    boxes = [draw_text(d, LEFT - 4, 196, TITLE, font("garamond", 118), v["title"])]
    if len(subtitle[-1].split()) < 2:
        raise SystemExit("the cover: the subtitle's last line is one word alone")
    y = 352
    for line in subtitle:
        boxes.append(draw_text(d, LEFT, y, line, font("garamond-i", 37), v["accent"]))
        y += 47
    # under the band the author's name stands on the white field, in the page's dark ink
    boxes.append(draw_text(d, LEFT, 1302, AUTHOR.upper(), font("inter", 26), INK, tracking=0.26))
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


def side_by_side(paths, name):
    """Fronts side by side on a grey table, at a third of their size, for a first look."""
    w, h, gap = W // 3, H // 3, 36
    sheet = Image.new("RGB", (len(paths) * (w + gap) + gap, h + 2 * gap), (150, 150, 150))
    for i, p in enumerate(paths):
        sheet.paste(Image.open(p).resize((w, h), Image.LANCZOS), (gap + i * (w + gap), gap))
    out = OUT / name
    sheet.save(out, optimize=True)
    print("wrote", out.name, sheet.size)


def main():
    if "--pin" in sys.argv:
        print(hashlib.sha256((SRC / "testour.webp").read_bytes()).hexdigest())
        return
    if "--try" in sys.argv:
        tries = sys.argv[sys.argv.index("--try") + 1:]
        if not tries:
            raise SystemExit('--try wants one subtitle or more, each as "first line|second line"')
        paths = [make_front(COVER_GROUND, [g.strip() for g in t.split("|")], OUT / f"subtitle-{chr(97 + i)}.png")
                 for i, t in enumerate(tries)]
        side_by_side(paths, "subtitle-candidates.png")
        return
    side_by_side([make_front(n) for n in ("white", "noir", "colour")], "three-fronts.png")
    shutil.copyfile(OUT / f"cover-{COVER_GROUND}.png", OUT / "cover.png")
    print("wrote cover.png, the", COVER_GROUND, "front")


if __name__ == "__main__":
    main()
