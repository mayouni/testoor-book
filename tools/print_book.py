#!/usr/bin/env python3
"""The press edition of the Testoor book: one PDF to print, with its covers.

    python tools/print_book.py            # after tools/book_run.py: print/testoor-en.pdf and print/release.json
    python tools/print_book.py --html     # compose print/en.html only, no PDF

Every page says what the reader says: each chapter is filled from the record of the last run by the reader's own
function (build_reader.filled), so the verdict under each command and the file under each `file` block are the reader's.
Nothing is run here and nothing is composed from memory.

The setting is the press's (the Softanza book's tools/print_book.py, COVER-05). Trim 6.5 x 8.5 in, the cover's own
proportion (2194 x 2868 px), so both covers print full bleed at 337 dpi. Page 1 is the front cover; then a blank inside
cover, the half title on a recto (page 3), its blank verso, the title page (5), the colophon on its verso (6), the contents
on a recto (7). Each part opens on a page of its own, with the sentence that the part says; each chapter opens on a new page.
At the end, a blank inside back cover on a recto and the back cover on the last, even page. The contents carry real page
numbers: the book is laid out once, the first page of every chapter is found in that PDF's text, and it is laid out again.
Chrome (headless) lays out the pages with its own @page rules; there is no network. The PDF carries its bookmarks and its
metadata, and opens with the bookmarks shown.
"""
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter

from book_common import ROOT, load_json, sources, structure
from build_reader import COLOPHON, filled, label_of
from figures import CSS as FIG_CSS, VARS_LIGHT

CHROME = Path(os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe"))
OUT = ROOT / "print"
PDF = OUT / "testoor-en.pdf"
READER = "https://mayouni.github.io/ayouni/books/testoor/en/"
SOURCE = "https://github.com/mayouni/testoor-book"
PAGE_W, PAGE_H = "6.5in", "8.5in"
FRONT = 6          # pages before the contents: cover, inside cover, half title, its verso, title page, colophon
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII"}

CSS = """
@page { size: %(w)s %(h)s; margin: 0.72in 0.6in 0.8in 0.6in;
  @bottom-center { content: counter(page); font: 8pt Arial, Helvetica, sans-serif; color: #1a1612; } }
@page :left  { margin-left: 0.5in;  margin-right: 0.7in; }
@page :right { margin-left: 0.7in;  margin-right: 0.5in; }
@page cover { size: %(w)s %(h)s; margin: 0; @bottom-center { content: none; } }
@page front { @bottom-center { content: none; } }
html { font-size: 9.6pt; background: #fff; }
body { background: #fff; color: #1a1612; font-family: Georgia, 'Times New Roman', serif; line-height: 1.46; margin: 0; }
a { color: inherit; text-decoration: none; }
p { margin: 0 0 0.62em; orphans: 3; widows: 3; hyphens: auto; }
.pcover, .pback, .pblank { page: cover; break-after: page; margin: 0; padding: 0; width: %(w)s; height: %(h)s; overflow: hidden; }
.pblank { break-before: page; }
.pcover img, .pback img { display: block; width: %(w)s; height: %(h)s; }
.pfront { page: front; break-before: page; }
.halftitle { padding-top: 2.7in; text-align: center; font: 800 20pt Georgia, serif; letter-spacing: 0.5px; }
.titlepage { padding-top: 1.4in; text-align: center; }
.titlepage .t { font: 400 34pt/1.1 Georgia, serif; }
.titlepage .s { font-style: italic; font-size: 13pt; margin-top: 0.25in; color: #1f4e8c; }
.titlepage .s2 { font-style: italic; font-size: 11pt; margin-top: 0.1in; color: #4a4336; line-height: 1.45; }
.titlepage .a { font: 600 11pt Arial, sans-serif; letter-spacing: 3px; margin-top: 0.9in; }
.titlepage .se { font: 8.5pt Arial, sans-serif; letter-spacing: 2px; color: #6b6358; margin-top: 0.12in; text-transform: uppercase; }
.titlepage img { width: 1.3in; margin-top: 0.7in; }
.colophon { padding-top: 3.1in; font-size: 8.3pt; line-height: 1.5; color: #3a3326; }
.colophon p { margin: 0 0 0.75em; hyphens: none; }
.contents h1 { font: 700 16pt Arial, sans-serif; margin: 0 0 0.2in; }
.toc .tr { display: flex; align-items: baseline; gap: 0.07in; font-size: 9pt; line-height: 1.5; }
.toc .tr .n { flex: 0 1 auto; }
.toc .tr .d { flex: 1 1 auto; border-bottom: 1px dotted #9a9284; transform: translateY(-0.25em); }
.toc .tr .p { flex: 0 0 auto; font-variant-numeric: tabular-nums; }
.toc .part { font-weight: 700; margin-top: 0.12in; }
.toc .ch { padding-left: 0.18in; }
.ppart { break-before: page; padding-top: 2.1in; }
.ppart .kicker { font: 600 9pt Arial, sans-serif; letter-spacing: 2px; text-transform: uppercase; color: #6b6358; }
.ppart h1 { font: 400 22pt/1.2 Georgia, serif; margin: 0.12in 0 0.3in; }
.ppart .says { font-style: italic; font-size: 11pt; line-height: 1.5; color: #3a3326; border-left: 3px solid #1f4e8c; padding-left: 0.16in; }
.pch { break-before: page; }
.pch .kicker { font: 600 8.5pt Arial, sans-serif; letter-spacing: 2px; text-transform: uppercase; color: #6b6358; margin: 0; }
.pch .stage { display: inline-block; font: 600 6.8pt Arial, sans-serif; letter-spacing: 1.2px; text-transform: uppercase; color: #6b6358;
  border: 0.6pt solid #b7af9f; border-radius: 2pt; padding: 0.5pt 4pt; margin-top: 0.06in; }
.pch h1 { font: 400 19pt/1.2 Georgia, serif; margin: 0.08in 0 0.22in; }
.pch h2 { font: 700 11pt/1.3 Arial, sans-serif; margin: 0.24in 0 0.08in; break-after: avoid; }
.pch pre { white-space: pre-wrap; overflow-wrap: anywhere; font: 7.2pt/1.38 Consolas, 'Courier New', monospace; background: #f4f1e8;
  border: 0.6pt solid #d9d3c2; border-radius: 3pt; padding: 0.07in 0.1in; margin: 0.06in 0 0.1in; break-inside: auto; }
.pch code { font-family: Consolas, 'Courier New', monospace; font-size: 0.86em; }
.pch pre code { font-size: 1em; }
.pch table { border-collapse: collapse; width: 100%%; font-size: 8pt; line-height: 1.38; margin: 0.08in 0 0.14in; }
.pch td, .pch th { border-bottom: 0.5pt solid #d9d3c2; padding: 3pt 4pt; text-align: left; vertical-align: top; }
.pch th { font-family: Arial, sans-serif; font-size: 7.6pt; }
.pch tr { break-inside: avoid; }
.pch ul, .pch ol { margin: 0 0 0.6em; padding-left: 0.22in; }
.pch li { margin: 0 0 0.2em; }
.pch em { color: #3a3326; }
.pch figure.graph { margin: 0.1in 0; padding: 0.08in; background: #f4f1e8; border: 0.6pt solid #d9d3c2; border-radius: 3pt; text-align: center; break-inside: avoid; }
.pch figure.graph svg { max-width: 100%%; height: auto; }
.pch figure.graph figcaption { font: 7.6pt/1.45 Arial, sans-serif; color: #6b6358; text-align: left; margin-top: 4pt; }
"""


def esc(s):
    return html.escape(s, quote=True)


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return r.stdout.strip()


def testoor_version():
    """The version of Testoor that chapter 9 tells the reader to download: the book's own statement."""
    ch9 = next(b for p, m, b in sources("en") if m["number"] == 9)
    m = re.search(r"testoor-(\d+\.\d+\.\d+)-x86_64-windows\.zip", ch9)
    if not m:
        raise SystemExit("chapter 9 names no version of Testoor")
    return m.group(1)


def haro_version():
    """The version of Haro that the book runs on: the last PIN row of DECISIONS.md that names one."""
    rows = [l for l in (ROOT / "DECISIONS.md").read_text(encoding="utf-8").splitlines() if l.startswith("| PIN-")]
    for l in reversed(rows):
        m = re.search(r"Haro (v\d+\.\d+)", l)
        if m:
            return m.group(1)
    raise SystemExit("DECISIONS.md names no version of Haro in a PIN row")


def pages_of(st, record):
    """Every page of the book, in its order, each with what the reader shows of it as HTML."""
    part_of = {n: p["number"] for p in st["parts"] for n, _ in p["chapters"]}
    conv = markdown.Markdown(extensions=["tables", "fenced_code"])
    out = []
    for path, meta, body in sources("en"):
        if meta["number"] != 0 and meta["id"] != "conclusion" and meta["number"] not in part_of:
            raise SystemExit(f"chapter {meta['number']} is in no part of src/structure.yaml")
        conv.reset()
        out.append({"id": meta["id"], "number": meta["number"], "title": meta["title"], "status": meta["status"],
                    "eyebrow": label_of(meta), "part": part_of.get(meta["number"]),
                    "html": conv.convert(filled(path.stem, body, record, as_html=True))})
    return out


def compose(st, pages, record, info, pgmap, pad_end=False):
    css = CSS % {"w": PAGE_W, "h": PAGE_H}
    # the diagrams (tools/figures.py), in the light colours, each kept whole on its page
    css += (":root{" + "".join(f"{k}:{v};" for k, v in VARS_LIGHT.items()) + "}" + FIG_CSS
            + ".pch figure.fig-svg{margin:0.12in 0 0.14in;break-inside:avoid;}"
              ".pch figure.fig-svg figcaption{font:7.6pt/1.45 Arial,sans-serif;color:#3a3326;margin-top:5pt;}"
              ".pch figure.fig-svg .plate-n{font-weight:700;letter-spacing:0.8pt;text-transform:uppercase;color:#b3480a;margin-right:5pt;}")
    cover = (ROOT / "assets" / "cover" / "cover.png").as_uri()
    back = (ROOT / "assets" / "cover" / "back.png").as_uri()
    logo = (ROOT / "assets" / "cover" / "source" / "ayouni-logo.png").as_uri()
    out = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(st["title"])}</title><style>{css}</style></head><body>']
    out.append(f'<div class="pcover"><img src="{cover}" alt=""></div><div class="pblank"></div>')
    out.append(f'<div class="pfront halftitle">{esc(st["title"])}</div><div class="pblank"></div>')
    sub2 = "<br>".join(esc(x) for x in st["subtitle_secondary"])
    out.append(f'<div class="pfront titlepage"><div class="t">{esc(st["title"])}</div><div class="s">{esc(st["subtitle_main"])}</div>'
               f'<div class="s2">{sub2}</div><div class="a">{esc(st["author"].upper())}</div><div class="se">{esc(st["series"])}</div>'
               f'<img src="{logo}" alt="AYOUNI"></div>')
    out.append('<div class="pfront colophon">'
               f'<p><em>{esc(st["title"])}: {esc(st["subtitle"])}</em>. By {esc(st["author"])}. {esc(st["series"])}, AYOUNI Press.</p>'
               f'<p>{esc(COLOPHON)}</p>'
               f'<p>Proof copy of {esc(info["day"])}. Every page is a draft until its author has read it.</p>'
               f'<p>Every command in this book was run on {esc(info["day"])}: {info["kept"]} of {info["runs"]} printed what its page shows, '
               f'on Haro {esc(info["haro"])}, with Haro\'s files at commit {esc(info["pin"])}, and with Testoor '
               f'{esc(info["testoor"])}. This copy was made from the book at commit {esc(info["book"])}.</p>'
               f'<p>Read it online: {esc(READER)}<br>Its sources, examples and tools: {esc(SOURCE)}</p></div>')
    # the contents
    rows = []

    def row(label, page, cls):
        p = str(pgmap.get(page, "")) if page else ""
        rows.append(f'<div class="tr {cls}"><span class="n">{label}</span><span class="d"></span><span class="p">{p}</span></div>')

    by_number = {p["number"]: p for p in pages}
    if 0 in by_number:
        row(esc(by_number[0]["title"]), by_number[0]["id"], "intro")
    for part in st["parts"]:
        members = [by_number[n] for n, _ in part["chapters"] if n in by_number]
        if not members:
            continue
        row(f'Part {ROMAN[part["number"]]}. {esc(part["title"])}', "part-" + str(part["number"]), "part")
        for q in members:
            row(f'{q["number"]}. {esc(q["title"])}', q["id"], "ch")
    for q in pages:
        if q["part"] is None and q["number"] != 0:      # after the parts: the conclusion, and in the short book its last chapter and its words
            lead = "Conclusion. " if q["id"] == "conclusion" else f'{q["number"]}. ' if q["eyebrow"].startswith("Chapter") else ""
            row(f'{lead}{esc(q["title"])}', q["id"], "part")
    out.append('<div class="pfront contents"><h1>Contents</h1><div class="toc">' + "".join(rows) + "</div></div>")
    # the pages
    first_of_part = {}
    for part in st["parts"]:
        if part["chapters"]:
            first_of_part[part["chapters"][0][0]] = part
    for q in pages:
        part = first_of_part.get(q["number"])
        if part:
            out.append(f'<section class="ppart"><p class="kicker">Part {ROMAN[part["number"]]}</p><h1>{esc(part["title"])}</h1>'
                       f'<p class="says">{esc(part["says"])}</p></section>')
        stage = {"draft": "Draft", "review": "In review", "published": "Published"}[q["status"]]
        out.append(f'<section class="pch"><p class="kicker">{esc(q["eyebrow"])}</p><h1>{esc(q["title"])}</h1>'
                   f'<span class="stage">{stage}</span>{q["html"]}</section>')
    if pad_end:
        out.append('<div class="pblank"></div>')
    out.append(f'<div class="pblank"></div><div class="pback"><img src="{back}" alt=""></div></body></html>')
    return "".join(out)


def render(html_path, pdf_path):
    prof = tempfile.mkdtemp(prefix="testoor-book-chrome-")
    cmd = [str(CHROME), "--headless=new", "--disable-gpu", f"--user-data-dir={prof}", "--no-pdf-header-footer",
           "--no-first-run", "--disable-extensions", "--allow-file-access-from-files", f"--print-to-pdf={pdf_path}",
           html_path.as_uri()]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if not pdf_path.exists() or pdf_path.stat().st_size < 10_000:
        raise SystemExit(f"Chrome did not write {pdf_path}: {r.stderr[-600:]}")


def find_pages(pdf_path, st, pages):
    """The page (1-based) on which each chapter begins, and each part's page: the first page after the contents whose text
    holds the chapter's label followed by its title (a part: 'Part N' followed by the part's title)."""
    rd = PdfReader(str(pdf_path))
    texts = [norm(pg.extract_text() or "") for pg in rd.pages]
    found, start = {}, FRONT + 1
    first_of_part = {p["chapters"][0][0]: p for p in st["parts"] if p["chapters"]}
    for q in pages:
        part = first_of_part.get(q["number"])
        wants = []
        if part:
            wants.append(("part-" + str(part["number"]), norm(f'Part {ROMAN[part["number"]]} {part["title"]}')))
        wants.append((q["id"], norm(f'{q["eyebrow"]} {q["title"]}')))
        for key, needle in wants:
            for i in range(start, len(texts)):
                if texts[i].startswith(needle) or texts[i][:len(needle) + 8].endswith(needle) or needle in texts[i][:len(needle) + 12]:
                    found[key] = i + 1
                    start = i + 1
                    break
    return found, len(rd.pages)


def finish(pdf_path, st, pages, first):
    """Check that the covers sit where a bound book has them, then write the bookmarks and the metadata."""
    rd = PdfReader(str(pdf_path))
    n = len(rd.pages)
    text = lambda i: (rd.pages[i].extract_text() or "").strip()
    bad = []
    if n % 2:
        bad.append(f"{n} pages: the back cover must fall on an even page")
    for i, what in ((1, "the inside front cover"), (3, "the half title's verso"), (n - 2, "the inside back cover")):
        if text(i):
            bad.append(f"page {i + 1}, {what}, is not blank")
    if text(0) or text(n - 1):
        bad.append("a cover page carries text: it must be the cover image alone")
    if norm(st["title"]) not in norm(text(2)):
        bad.append("page 3 is not the half title")
    if bad:
        raise SystemExit("the covers are not set as a book's: " + "; ".join(bad))
    w = PdfWriter(clone_from=rd)
    w.add_outline_item("Front cover", 0)
    w.add_outline_item("Contents", FRONT)
    by_number = {q["number"]: q for q in pages}
    if 0 in by_number:
        w.add_outline_item(by_number[0]["title"], first[by_number[0]["id"]] - 1)
    for part in st["parts"]:
        members = [by_number[k] for k, _ in part["chapters"] if k in by_number]
        if not members:
            continue
        parent = w.add_outline_item(f'Part {ROMAN[part["number"]]}. {part["title"]}', first["part-" + str(part["number"])] - 1)
        for q in members:
            w.add_outline_item(f'{q["number"]}. {q["title"]}', first[q["id"]] - 1, parent=parent)
    for q in pages:
        if q["id"] == "conclusion":
            w.add_outline_item(f'Conclusion. {q["title"]}', first[q["id"]] - 1)
    w.add_outline_item("Back cover", n - 1)
    w.page_mode = "/UseOutlines"
    w.add_metadata({"/Title": f'{st["title"]}: {st["subtitle"]}', "/Author": st["author"], "/Subject": st["tagline"],
                    "/Keywords": "Testoor, Softanza, Haro, software testing, Refinement-Oriented Programming, AI agents",
                    "/Creator": "AYOUNI Press"})
    tmp = pdf_path.with_suffix(".tmp.pdf")
    with open(tmp, "wb") as fh:
        w.write(fh)
    tmp.replace(pdf_path)


def main():
    st = structure()
    record = load_json("book-run.json", {})
    if not record:
        raise SystemExit("no record of a run: run tools/book_run.py first")
    chapters = record["chapters"].values()
    dirty = bool(git("status", "--porcelain", "--", "src", "examples", "tools", "assets"))
    info = {"day": record["run"]["date"], "runs": sum(c["runs"] for c in chapters), "kept": sum(c["kept"] for c in chapters),
            "pin": record["run"]["pin"][:7], "haro": haro_version(), "testoor": testoor_version(),
            "book": git("rev-parse", "--short", "HEAD") + (", with changes not committed" if dirty else "")}
    pages = pages_of(st, record)
    OUT.mkdir(exist_ok=True)
    html_path = OUT / "en.html"
    pgmap = {}
    html_path.write_text(compose(st, pages, record, info, pgmap), encoding="utf-8")
    if "--html" in sys.argv:
        print(f"wrote {html_path.relative_to(ROOT)}")
        return 0
    render(html_path, PDF)
    for _ in range(3):
        found, total = find_pages(PDF, st, pages)
        if found == pgmap:
            break
        pgmap = dict(found)
        html_path.write_text(compose(st, pages, record, info, pgmap), encoding="utf-8")
        render(html_path, PDF)
    found, total = find_pages(PDF, st, pages)
    want = [q["id"] for q in pages] + ["part-" + str(p["number"]) for p in st["parts"] if p["chapters"]]
    missing = [k for k in want if k not in found]
    if missing:
        raise SystemExit(f"the first page of {missing} was not found in the PDF")
    if found != pgmap:
        raise SystemExit("the contents' page numbers did not settle")
    if total % 2:
        html_path.write_text(compose(st, pages, record, info, pgmap, pad_end=True), encoding="utf-8")
        render(html_path, PDF)
        if find_pages(PDF, st, pages)[0] != pgmap:
            raise SystemExit("padding the end moved a chapter")
    finish(PDF, st, pages, pgmap)
    data = PDF.read_bytes()
    n = len(PdfReader(str(PDF)).pages)
    rel = {"made": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M UTC%z"), "kind": "proof copy", "pages": n,
           "chapters": len(pages), "runs": info["runs"], "runs_as_printed": info["kept"], "haro_pin": record["run"]["pin"],
           "testoor_version": info["testoor"], "book_commit": git("rev-parse", "HEAD"), "book_tree_has_uncommitted_changes": dirty,
           "files": {PDF.name: {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}}}
    (OUT / "release.json").write_text(json.dumps(rel, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{PDF.relative_to(ROOT)}: {n} pages, {len(data) >> 10} KB, {len(pages)} pages of text, contents numbered")
    return 0


if __name__ == "__main__":
    sys.exit(main())
