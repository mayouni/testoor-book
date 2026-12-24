#!/usr/bin/env python3
"""Build the pages as a reader reads them, from the sources and the record of the last run.

    python tools/build_reader.py        # after tools/book_run.py

Writes build/en/<chapter>.md (each page as text, every file shown filled from the chapter's working copy, every run with
its verdict; what a fresh reader is given) and build/en/index.html (the pages as one document, with the contents), and
copies that document to en/index.html, the reader that the AYOUNI house serves at /books/testoor/en/ (tracked).
A `file` block is read from the copy that the chapter's runs left (.cache/run/<chapter>), so a file written by a run is
shown as that run wrote it. Nothing is typed: a block that the record does not hold stops the build.
"""
import html
import json
import pathlib
import re
import sys

import markdown

from book_common import CACHE, FENCE, HARO_PIN, ROOT, blocks, file_lines, load_json, sources, structure
from book_graph import draw, words
from figures import CSS as FIG_CSS, FIGS, VARS_DARK, VARS_LIGHT, figure_html

OUT = ROOT / "build" / "en"
# the reader that the house serves: the same document, kept in the repository (the house reads it at the pinned commit)
PUBLIC = ROOT / "en" / "index.html"
# the house's line in every reader (AYOUNI house, HOUSE-25), and its words for a page's stage (HOUSE-18)
COLOPHON = "Copyright © 2026 Mansour Ayouni. Free to read and share under CC BY-NC-ND 4.0; code under the MIT licence."
STAGE = {"draft": ("Draft", "Written, its commands run and judged by Testoor, read by fresh readers; awaiting the author's review")}


def shown_lines(copy, bl, i):
    """The lines of a shown file as they are where the page shows it: the working copy holds the chapter's last version, so
    a file that a later block saves again is read from the last save before this block, or from the folder as it began."""
    b = bl[i]
    saves = [k for k, c in enumerate(bl) if c["kind"] == "save" and c["path"] == b["path"]]
    if not any(k > i for k in saves):
        return file_lines(copy, b["path"], b["first"], b["last"])
    before = [k for k in saves if k < i]
    if not before:
        return file_lines(CACHE / f"spike-{HARO_PIN[:12]}", b["path"], b["first"], b["last"])
    lines = bl[before[-1]]["text"].rstrip("\n").split("\n")
    first, last = b["first"] or 1, b["last"] or len(lines)
    return first, last, lines[first - 1:last]


def filled(stem, body, record, as_html=False, keep_plates=False):
    """The page's Markdown with every block replaced by what a reader sees. A graph block is a drawing in the HTML page,
    and its words in both."""
    copy = CACHE / "run" / stem
    recs = (record.get("chapters", {}).get(f"en/{stem}") or {}).get("blocks", [])
    bl = blocks(body)
    if len(recs) != len(bl) or any(r["hash"] != b["hash"] for r, b in zip(recs, bl)):
        raise SystemExit(f"{stem}: the record of the last run does not match the page; run tools/book_run.py first")
    run_day = record["run"]["date"]
    out, at = [], 0
    for i, (b, r) in enumerate(zip(bl, recs)):
        out.append(body[at:b["start"]])
        at = b["end"]
        if b["kind"] == "run":
            verdict = "answered as printed" if r["verdict"] == "kept" else "DID NOT answer as printed"
            cmd = b["command"] or ""
            if r["verdict"] != "kept":
                said = verdict
            elif " > " in cmd and not b["expected"]:
                said = "nothing on the screen; what it printed went to the file named after the sign `>`"
            elif b["expected"] and all(l.strip() == "…" for l in b["expected"]):
                said = "what it printed changes from one run to the next, and the page leaves it out"
            elif any("…" in l for l in b["expected"]):
                said = "printed as shown, `…` marking what the page leaves out"
            else:
                said = "printed as shown"
            out.append("```text\n" + b["text"] + "\n```\n\n*Run on " + run_day + ", with Haro's files at commit " + record["run"]["pin"][:7]
                       + ": " + said + ".*")
        elif b["kind"] == "save":
            out.append(f"*Save this as* `{b['path']}`*:*\n\n```text\n" + b["text"] + "\n```")
        elif b["kind"] == "file":
            got = shown_lines(copy, bl, i)
            if not got:
                raise SystemExit(f"{stem}: {b['path']} is not in the chapter's working copy")
            first, last, lines = got
            if b["first"] and first == last:
                label = f"`{b['path']}`, line {first}"
            else:
                label = f"`{b['path']}`" + (f", lines {first} to {last}" if b["first"] else "")
            # each line with its number, as an editor shows it, since the pages speak of lines by number
            width = len(str(last))
            numbered = [f"{str(first + k).rjust(width)}  {ln}" for k, ln in enumerate(lines)]
            out.append(f"*{label}:*\n\n```text\n" + "\n".join(numbered) + "\n```")
        elif b["kind"] == "graph":
            got = file_lines(copy, b["path"])
            if not got:
                raise SystemExit(f"{stem}: {b['path']} is not in the chapter's working copy")
            graph = json.loads("\n".join(got[2]))
            run = None
            if b["run"]:
                got_run = file_lines(copy, b["run"])
                if not got_run:
                    raise SystemExit(f"{stem}: {b['run']} is not in the chapter's working copy")
                run = json.loads("\n".join(got_run[2]))
            source = f"`{b['path']}`" + (f" and `{b['run']}`" if b["run"] else "")
            said = f"*Drawn by this book from {source}.* " + words(graph, run)
            if as_html:
                uid = "g" + str(len(out))
                out.append(f'<figure class="graph">{draw(graph, run, uid)}<figcaption>{conv_inline(said)}</figcaption></figure>')
            else:
                out.append(said)
        elif b["kind"] == "record":
            out.append(record_table(b["path"]))
    out.append(body[at:])
    text = "".join(out)
    # a plate: ::: plate TITLE ... ::: becomes a titled block with its words
    if not keep_plates:
        text = re.sub(r"(?ms)^::: plate (.+?)\n(.*?)^:::[ \t]*$", lambda m: f"**{m.group(1).strip()}**\n\n{m.group(2).strip()}", text)
        # a diagram: ::: figure NAME, its caption, ::: (tools/figures.py draws it; in Markdown, its words)
        number, k = int(stem[:2]), 0

        def figure(m):
            nonlocal k
            k += 1
            name, caption = m.group(1).strip(), " ".join(l.strip() for l in m.group(2).strip().splitlines())
            if name not in FIGS:
                raise SystemExit(f"{stem}: tools/figures.py has no figure named {name}")
            label = f"Figure {number}.{k}"
            if as_html:
                return figure_html(name, label, conv_inline(caption), f"{number}-{k}")
            return f"*{label}: {FIGS[name].alt}* {caption}"
        text = re.sub(r"(?ms)^::: figure (.+?)\n(.*?)^:::[ \t]*$", figure, text)
    return text


def record_table(rel):
    """Testoor's record of its run of the book, as a person reads it: the start of the manifest Testoor was given, then
    the book's table of the record, one row for each chapter with its verdict and its claims, then the whole, with the
    day of the run, Haro's pinned commit and the SHA-256 of the Testoor program that ran it."""
    rec = json.loads((ROOT / rel).read_text(encoding="utf-8"))
    meta = load_json("book-testoor.meta.json", {}) or {}
    manifest = load_json("book.manifest.json", {}) or {}
    titles = {f"src/en/{p.name}": (f"{m.get('number')}. " if m.get("number") not in (None, 0, "0") else "Introduction. ")
              + m.get("title", p.stem) for p, m, _ in sources("en")}
    head = ""
    if manifest.get("tours"):
        start = ('{"run": ' + json.dumps(manifest.get("run", {}), ensure_ascii=False) + ",\n \"tours\": [\n  "
                 + json.dumps(manifest["tours"][0], ensure_ascii=False) + ",\n  …\n]}")
        head = (f"*The start of the manifest that Testoor was given, `data/book.manifest.json`, which lists "
                f"{len(manifest['tours'])} tours:*\n\n```text\n{start}\n```\n\n")
    rows = ["| Chapter | Verdict | Claims true | Time |", "|---|---|---:|---:|"]
    n_claims = n_true = n_kept = 0
    for t in rec["tours"]:
        total = t["kept"] + t["diverged"] + t["unreached"] + t["unjudged"]
        n_claims += total
        n_true += t["kept"]
        n_kept += t["state"] == "kept"
        rows.append(f"| {titles.get(t['file'], t['file'])} | `{t['state'].upper()}` | {t['kept']} of {total} | "
                    f"{t['wall_ms'] / 1000:.1f} s |")
    sums = meta.get("programs", {})
    said = (f"*Testoor's record of its run of this book, `{rel}`, set out as a table: made on "
            f"{meta.get('date', 'the day of the build')} with Haro's files at commit {HARO_PIN[:7]} and the Testoor "
            f"program whose SHA-256 begins {sums.get('testoor', '')[:12]}: {len(rec['tours'])} tours, {n_kept} kept; "
            f"{n_true} of {n_claims} claims true; Testoor's exit code {rec.get('exit')}.*")
    return head + said + "\n\n" + "\n".join(rows)


def conv_inline(text):
    """A caption's Markdown as HTML: its `code` and *emphasis*, nothing else."""
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)


def figure_css():
    """The diagrams' colours, light and dark, and their frame, for this plain page."""
    light = "".join(f"{k}:{v};" for k, v in VARS_LIGHT.items())
    dark = "".join(f"{k}:{v};" for k, v in VARS_DARK.items())
    return (f":root{{{light}}}@media (prefers-color-scheme:dark){{:root:not([data-theme=\"light\"]){{{dark}}}}}"
            f":root[data-theme=\"dark\"]{{{dark}}}" + FIG_CSS
            + "figure.fig-svg figcaption{font:14px/1.5 system-ui,sans-serif;color:var(--soft);margin-top:8px}"
              ".plate-n{font-weight:700;letter-spacing:1px;text-transform:uppercase;margin-right:6px}")


def label_of(meta, short=False):
    """What a page is called: the introduction, the conclusion, or a chapter by its number."""
    if meta["number"] == 0:
        return "Introduction"
    if meta["id"] == "conclusion":
        return "Conclusion"
    return str(meta["number"]) if short else f"Chapter {meta['number']}"


def main():
    record = load_json("book-run.json", {})
    if not record:
        raise SystemExit("no record of a run: run tools/book_run.py first")
    OUT.mkdir(parents=True, exist_ok=True)
    pages = []
    for path, meta, body in sources("en"):
        md = filled(path.stem, body, record)
        head = f"# {meta['title']}\n\n"
        (OUT / f"{path.stem}.md").write_text(head + md, encoding="utf-8", newline="\n")
        pages.append((path.stem, meta, filled(path.stem, body, record, as_html=True)))
    st = structure()
    nav = ['<nav><h2>Contents</h2><ul class="toc">']
    for stem, meta, _ in pages:
        n = meta["number"]
        nav.append(f'<li><a href="#{meta["id"]}">{label_of(meta, short=True)}. {html.escape(meta["title"])}</a></li>')
    nav.append("</ul></nav>")
    conv = markdown.Markdown(extensions=["tables", "fenced_code"])
    parts = []
    for stem, meta, md in pages:
        conv.reset()
        label = label_of(meta)
        says = ""
        word, why = STAGE[meta["status"]]
        banner = f'<div class="status-banner st-{meta["status"]}" title="{html.escape(why, quote=True)}">{word}</div>'
        parts.append(f'<article id="{meta["id"]}">{banner}<p class="kicker">{label}</p><h1>{html.escape(meta["title"])}</h1>{says}'
                     + conv.convert(md) + "</article>")
    page = PAGE.format(colophon=html.escape(COLOPHON), tagline=html.escape(st["tagline"]), title=html.escape(st["title"]), subtitle=html.escape(st["subtitle"]), nav="".join(nav),
                       body="".join(parts), when=html.escape(record["run"]["date"]),
                       runs=sum(c["runs"] for c in record["chapters"].values()),
                       kept=sum(c["kept"] for c in record["chapters"].values()), pin=record["run"]["pin"][:7])
    page = page.replace("</style>", figure_css() + "\n</style>", 1)
    (OUT / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print(f"built {len(pages)} pages into {OUT.relative_to(ROOT)}")


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · draft</title>
<meta name="description" content="{title}: {subtitle}. {tagline}">
<style>
:root{{--bg:#fbfaf7;--ink:#1d1b18;--soft:#6b655c;--line:#e4dfd6;--accent:#1f5fa8;--card:#f3f0ea}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#16150f;--ink:#ece6da;--soft:#a99f90;--line:#38332b;--accent:#7fb2ec;--card:#211f19}}}}
:root[data-theme="dark"]{{--bg:#16150f;--ink:#ece6da;--soft:#a99f90;--line:#38332b;--accent:#7fb2ec;--card:#211f19}}
body{{background:var(--bg);color:var(--ink);font:18px/1.6 Georgia,"Times New Roman",serif;margin:0}}
main{{max-width:760px;margin:0 auto;padding:24px 16px 80px}}
h1{{font-size:34px;line-height:1.2;margin:8px 0 10px;text-wrap:balance}}h2{{font:600 21px/1.3 system-ui,sans-serif;margin:34px 0 8px;text-wrap:balance}}
.kicker{{font:600 13px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--soft);margin:56px 0 0}}
.says{{border-left:3px solid var(--accent);padding:4px 0 4px 14px;color:var(--soft);font-style:italic}}
.banner{{font:14px system-ui,sans-serif;color:var(--soft);border-bottom:1px solid var(--line);padding-bottom:10px}}.banner a{{color:var(--accent)}}
pre{{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px;overflow-x:auto;font:14px/1.45 Consolas,monospace}}
code{{font-family:Consolas,monospace;font-size:.88em}}
table{{border-collapse:collapse;width:100%;font-size:16px;margin:12px 0}}td,th{{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}}
figure.graph{{margin:18px 0;padding:14px;background:var(--card);border:1px solid var(--line);border-radius:6px;text-align:center}}
figure.graph figcaption{{font:15px/1.5 system-ui,sans-serif;color:var(--soft);text-align:left;margin-top:8px}}
.status-banner{{display:inline-block;font:600 12px system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--soft);border:1px solid var(--line);border-radius:4px;padding:2px 8px;margin-top:56px}}
.status-banner+.kicker{{margin-top:10px}}.colophon{{font:14px system-ui,sans-serif;color:var(--soft);border-top:1px solid var(--line);margin-top:56px;padding-top:12px}}
.toc{{list-style:none;padding-left:0}}.toc li{{margin:4px 0}}.toc a{{color:var(--accent);text-decoration:none}}p,li{{text-wrap:pretty}}
</style></head><body><main>
<p class="banner">Draft · {title}: {subtitle}<br>Every command on these pages was run on {when}, in Haro's spike folder at commit {pin}: {kept} of {runs} answered as printed.<br><a href="../book.pdf">The book as a PDF to print, with its covers</a></p>
{nav}{body}<p class="colophon">{colophon}</p></main></body></html>
"""

if __name__ == "__main__":
    sys.exit(main())
