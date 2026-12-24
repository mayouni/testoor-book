#!/usr/bin/env python3
"""The short book (short/): run its commands, then set it as a PDF, with the reference's own page setting.

    python tools/short_book.py            # run, then write build/short/testoor-short.pdf
    python tools/short_book.py --run      # run only

HARO and TESTOOR name the two programs. HARO_PUBLISHED, when set, names the haro.exe that a reader downloads: every command
is then run on it as well, and must answer as printed, because a page that works only on this machine helps no reader.
The commands run in a fresh copy of short/examples for each chapter: a reader needs that folder and the two programs.
"""
import html
import os
import pathlib
import re
import shutil
import subprocess
import sys

import markdown
import yaml
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import book_run
import print_book as P
from book_common import CACHE, ROOT, blocks, day, env_path, file_lines, now, read_source
from build_reader import conv_inline
import figures
from figures import figure_html

figures.GY = 24
figures.W = 500      # narrower than the reference's 640: the same words, a quarter larger in print

SHORT = ROOT / "short"
sys.path.insert(0, str(SHORT))
import importlib.util
_spec = importlib.util.spec_from_file_location("short_figures", SHORT / "figures.py")
_spec.loader.exec_module(importlib.util.module_from_spec(_spec))

pages = sorted(((p, *read_source(p)) for p in (SHORT / "src").glob("*.md")), key=lambda r: r[1]["number"])
exe = {"testoor": env_path("TESTOOR", "the Testoor program"), "python": pathlib.Path(sys.executable)}
haros = {"the book's Haro": env_path("HARO", "the runtime that runs Haro programs")}
if os.environ.get("HARO_PUBLISHED"):
    haros["the Haro that a reader downloads"] = env_path("HARO_PUBLISHED", "the published Haro")
runs = kept = 0
files = {}

def one(job):
    """One chapter on one Haro, in its own copy: the jobs share nothing, so they run side by side."""
    path, body, k, who, haro = job
    said, shown, n, good = [], [], 0, 0      # shown: each file as it is when its page shows it, before a later save changes it
    copy = CACHE / "short" / f"{path.stem}-{k}"
    shutil.rmtree(copy, ignore_errors=True)
    shutil.copytree(SHORT / "examples", copy)
    for b in blocks(body):
        if b["kind"] == "file":
            shown.append(file_lines(copy, b["path"], b["first"], b["last"]))
        r = book_run.act(b, copy, {**exe, "haro": haro})
        ok = r["verdict"] == "kept"
        if b["kind"] == "run":
            n += 1
            good += ok
        if not ok:
            said.append(f"BROKEN {path.stem}, on {who}: {b.get('command') or b.get('path')}\n   {r.get('why', '')}\n{r.get('printed', '')}")
    return path.stem, k, shown, n, good, said


jobs = [(path, body, k, who, haro) for path, meta, body in pages for k, (who, haro) in enumerate(haros.items())]
broken = 0
with ThreadPoolExecutor(3) as pool:
    for stem, k, shown, n, good, said in pool.map(one, jobs):
        runs, kept, broken = runs + n, kept + good, broken + len(said)
        if k == 0:
            files[stem] = shown
        print("\n".join(said), end="\n" if said else "")
print(f"short book: {kept} of {runs} runs answered as printed, on {len(haros)} version(s) of Haro")
if broken or "--run" in sys.argv:
    sys.exit(bool(broken))


def filled(stem, number, body):
    out, at, shown = [], 0, iter(files[stem])
    for b in blocks(body):
        out.append(body[at:b["start"]])
        at = b["end"]
        if b["kind"] == "file":
            first, last, lines = next(shown)
            name = f"*The file* `{b['path']}`" + (f"*, lines {first} to {last}*" if b["first"] else "")
            out.append(name + "\n\n```text\n" + "\n".join(lines) + "\n```")
        elif b["kind"] == "save":
            out.append(f"*Save as* `{b['path']}`\n\n```text\n{b['text']}\n```")
        else:
            out.append("```text\n" + b["text"] + "\n```")
    text = "".join(out) + body[at:]
    k = 0

    def figure(m):
        nonlocal k
        k += 1
        return figure_html(m[1].strip(), f"Figure {number}.{k}", conv_inline(" ".join(m[2].split())), f"s{number}-{k}")
    return re.sub(r"(?ms)^::: figure (.+?)\n(.*?)^:::[ \t]*$", figure, text)


st = yaml.safe_load((SHORT / "structure.yaml").read_text(encoding="utf-8"))
conv = markdown.Markdown(extensions=["tables", "fenced_code"])
part_of = {n: p["number"] for p in st["parts"] for n, _ in p["chapters"]}
made = []
for path, meta, body in pages:
    conv.reset()
    made.append({"id": meta["id"], "number": meta["number"], "title": meta["title"], "status": meta["status"], "part": part_of.get(meta["number"]),
                 "eyebrow": "Introduction" if meta["number"] == 0 else f"Chapter {meta['number']}", "html": conv.convert(filled(path.stem, meta["number"], body))})
version = subprocess.run([str(exe["testoor"]), "version"], capture_output=True, text=True).stdout.split()[1]
info = {"day": day(now()), "runs": runs, "kept": kept, "pin": "", "haro": "", "testoor": version, "book": P.git("rev-parse", "--short", "HEAD")}
P.CSS = P.CSS + ".pch{font-size:10.6pt;line-height:1.56;}.pch pre{font-size:8.6pt;padding-left:0.09in;padding-right:0.05in;break-inside:avoid;}.pch p:has(+ pre){break-after:avoid;}.pch :not(pre)>code.nw{white-space:nowrap;}.pch figure,.pch table{break-inside:avoid;}.pch h2{font-size:12pt;}.pch table{font-size:9.8pt;}.pch th{font-size:8.6pt;}.pch table code{font-size:8.6pt;}.pch figcaption{font-size:8.8pt;}.pch blockquote{margin:0.12in 0;padding-left:0.16in;border-left:2pt solid #1f4e8c;font-style:italic;}"
out = ROOT / "build" / "short"
out.mkdir(parents=True, exist_ok=True)
page, pdf = out / "short.html", out / "testoor-short.pdf"


def compose(pgmap):
    s = P.compose(st, made, None, info, pgmap)
    s = re.sub(r"(?<!<pre>)<code>([^<]{1,30})</code>", r'<code class="nw">\1</code>', s)
    s, n = re.subn(r"<p>Every command in this book was run on [^<]*? printed what its page shows.*?</p>", f"<p>Every command in these pages was run on {html.escape(info['day'])}, with Testoor {version}, and printed what its page shows.</p>", s, flags=re.S)
    if n != 1:
        sys.exit(f"the colophon has {n} lines on the runs: " + str(re.findall(r"<p>Every.{0,80}", s)))
    page.write_text(s, encoding="utf-8")
    P.render(page, pdf)


compose({})
found, total = P.find_pages(pdf, st, made)
compose(found)
again, total = P.find_pages(pdf, st, made)
if again != found:
    sys.exit("the contents' page numbers did not settle")
print(f"{pdf.relative_to(ROOT)}: {total} pages; {found}")
