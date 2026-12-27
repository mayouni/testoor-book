#!/usr/bin/env python3
"""The short book (short/): run its commands, then set it as a PDF, with the reference's own page setting.

    python tools/short_book.py            # run, then write build/short/testoor-short.pdf and short/en/index.html, the web reader
    python tools/short_book.py --run      # run only
    python tools/short_book.py --run 14   # run chapter 14 only

HARO and TESTOOR name the two programs. HARO_PUBLISHED, when set, names the haro.exe that a reader downloads: every command
is then run on it as well, and must answer as printed, because a page that works only on this machine helps no reader.
The commands run in a fresh copy of short/examples for each chapter: a reader needs that folder and the two programs.
Part IV also types git, cargo and Python with pytest: BOOK_PYTHON names a Python that has pytest and pytest-testoor, and cargo
with cargo-testoor is taken from the PATH. `> cd FOLDER` changes the folder of the chapter's commands that follow it.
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

import build_book as B

figures.GY = 24
figures.W = 500      # narrower than the reference's 640: the same words, a quarter larger in print

SHORT = ROOT / "short"
sys.path.insert(0, str(SHORT))
import importlib.util
_spec = importlib.util.spec_from_file_location("short_figures", SHORT / "figures.py")
_spec.loader.exec_module(importlib.util.module_from_spec(_spec))

pages = sorted(((p, *read_source(p)) for p in (SHORT / "src").glob("*.md")), key=lambda r: r[1]["number"])
book_run.PROGRAMS = (*book_run.PROGRAMS, "git", "cargo")
exe = {"testoor": env_path("TESTOOR", "the Testoor program"),
       "python": env_path("BOOK_PYTHON", "a Python that has pytest and pytest-testoor"),
       "git": pathlib.Path(shutil.which("git") or sys.exit("git is not on the PATH")),
       "cargo": pathlib.Path(shutil.which("cargo") or sys.exit("cargo is not on the PATH"))}
# a reader's computer: `testoor` is on the PATH, Git knows who types, and no setting of this machine speaks in the pages
os.environ.update({"PATH": str(exe["testoor"].parent) + os.pathsep + os.environ["PATH"], "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
                   "GIT_AUTHOR_NAME": "reader", "GIT_AUTHOR_EMAIL": "reader@example.com", "GIT_COMMITTER_NAME": "reader",
                   "GIT_COMMITTER_EMAIL": "reader@example.com", "PYTHONDONTWRITEBYTECODE": "1", "CARGO_BUILD_JOBS": "2", "CARGO_TERM_COLOR": "never"})
haros = {"the book's Haro": env_path("HARO", "the runtime that runs Haro programs")}
if os.environ.get("HARO_PUBLISHED"):
    haros["the Haro that a reader downloads"] = env_path("HARO_PUBLISHED", "the published Haro")
runs = kept = 0
files, count = {}, {}

def writable(remove, name, error):
    """Git marks its files read-only, and Windows then refuses to delete them. A folder that is not there is no error."""
    if not isinstance(error, FileNotFoundError):
        os.chmod(name, 0o700)
        remove(name)


def one(job):
    """One chapter on one Haro, in its own copy: the jobs share nothing, so they run side by side."""
    path, body, k, who, haro = job
    said, shown, n, good = [], [], 0, 0      # shown: each file as it is when its page shows it, before a later save changes it
    copy = here = CACHE / "short" / f"{path.stem}-{k}"
    shutil.rmtree(copy, onexc=writable)
    shutil.copytree(SHORT / "examples", copy)
    for b in blocks(body):
        if b["kind"] == "file":
            shown.append(file_lines(copy, b["path"], b["first"], b["last"]))
        if b["kind"] == "run" and (b["command"] or "").startswith("cd "):
            here = here / b["command"][3:].strip()
            r = {"verdict": "kept"} if here.is_dir() else {"verdict": "differs", "why": "no such folder"}
        else:
            r = book_run.act(b, here if b["kind"] == "run" else copy, {**exe, "haro": haro})
        ok = r["verdict"] == "kept"
        if b["kind"] == "run":
            n += 1
            good += ok
        if not ok:
            said.append(f"BROKEN {path.stem}, on {who}: {b.get('command') or b.get('path')}\n   {r.get('why', '')}\n{r.get('printed', '')}")
    return path.stem, k, shown, n, good, said


def starts_haro(body):
    """False for a chapter whose commands never start Haro: a second Haro would repeat the same run, so it runs once."""
    said = [b["command"] or "" for b in blocks(body) if b["kind"] == "run"]
    return any(c.startswith("haro ") or c.startswith("testoor ") and ".haro" in c or c.split()[:2] in
               [["testoor", w] for w in ("walk", "probe", "property", "mutate", "varies")] for c in said) or not any(c.startswith("cd ") for c in said)


only = [int(a) for a in sys.argv[1:] if a.isdigit()]      # `--run 14 15` runs these chapters, and says so
if only:
    print("only the chapters", *only, "are run; no page is made")
jobs = [(path, body, k, who, haro) for path, meta, body in pages for k, (who, haro) in enumerate(haros.items())
        if (k == 0 or starts_haro(body)) and (not only or meta["number"] in only)]
broken = 0
with ThreadPoolExecutor(3) as pool:
    for stem, k, shown, n, good, said in pool.map(one, jobs):
        runs, kept, broken = runs + n, kept + good, broken + len(said)
        if k == 0:
            files[stem], count[stem] = shown, (n, good)
        print("\n".join(said), end="\n" if said else "")
print(f"short book: {kept} of {runs} runs answered as printed, on {len(haros)} version(s) of Haro")
if broken or only or "--run" in sys.argv:
    sys.exit(bool(broken))


def filled(stem, number, body):
    out, at, shown = [], 0, iter(files[stem])
    for b in blocks(body):
        out.append(body[at:b["start"]])
        at = b["end"]
        if b["kind"] == "file":
            first, last, lines = next(shown)
            if b["path"].endswith(".md"):       # a page made for a person is shown as a person sees it, not as its source
                out.append('<div class="sheet">' + markdown.markdown("\n".join(lines), extensions=["tables"]).replace("\n", " ") + "</div>")
                continue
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
                 "eyebrow": meta.get("eyebrow") or {"introduction": "Introduction", "conclusion": "Conclusion"}.get(meta["id"], f"Chapter {meta['number']}"), "html": conv.convert(filled(path.stem, meta["number"], body))})
version = subprocess.run([str(exe["testoor"]), "version"], capture_output=True, text=True).stdout.split()[1]
info = {"day": day(now()), "runs": runs, "kept": kept, "pin": "", "haro": "", "testoor": version, "book": P.git("rev-parse", "--short", "HEAD")}
P.CSS = P.CSS + ".pch{font-size:10.6pt;line-height:1.56;}.pch pre{font-size:8.6pt;padding-left:0.09in;padding-right:0.05in;break-inside:avoid;}.pch p:has(+ pre){break-after:avoid;}.pch :not(pre)>code.nw{white-space:nowrap;}.pch figure,.pch table,.pch .sheet{break-inside:avoid;}.pch .sheet{border:.6pt solid #b9b4a6;box-shadow:1.5pt 1.5pt 0 #e8e4d8;padding:0.06in 0.16in;margin:0.12in 0;font-family:Arial,sans-serif;font-size:8.8pt;}.pch .sheet table{font-size:8.2pt;}.pch .sheet th{font-size:7.8pt;}.pch .sheet h2{font-size:10.5pt;margin:0.06in 0;}.pch .sheet p,.pch .sheet li{font-size:8.8pt;line-height:1.45;}.pch h2{font-size:12pt;}.pch table{font-size:9.8pt;}.pch th{font-size:8.6pt;}.pch table code{font-size:8.6pt;}.pch figcaption{font-size:8.8pt;}.pch blockquote{margin:0.12in 0;padding-left:0.16in;border-left:2pt solid #1f4e8c;font-style:italic;}"
out = ROOT / "build" / "short"
out.mkdir(parents=True, exist_ok=True)
page, pdf = out / "short.html", out / "testoor-short.pdf"


def compose(pgmap, pad_end=False):
    s = P.compose(st, made, None, info, pgmap, pad_end)
    for face in ("cover", "back"):       # the short book's own covers and address
        s = s.replace((ROOT / "assets" / "cover" / f"{face}.png").as_uri(), (SHORT / "assets" / "cover" / f"{face}.png").as_uri())
    s = s.replace(P.READER, st["back_url"])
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
if total % 2:           # a bound book has its back cover on an even page
    compose(found, pad_end=True)
    again, total = P.find_pages(pdf, st, made)
    if again != found or total % 2:
        sys.exit("the blank page before the back cover did not settle")
print(f"{pdf.relative_to(ROOT)}: {total} pages; {found}")


# ---- the web reader, on the house's shell, with the full book's builder: short/en/index.html
def cells(stem, body):
    """The page with every block set in the house's cells; its figures stay for the builder to draw."""
    out, at, shown = [], 0, iter(files[stem])
    for b in blocks(body):
        out.append(body[at:b["start"]])
        at = b["end"]
        if b["kind"] == "file":
            first, last, lines = next(shown)
            if b["path"].endswith(".md"):
                out.append(B.stash('<div class="sheet">' + markdown.markdown("\n".join(lines), extensions=["tables"]) + "</div>"))
                continue
            name = f"`{b['path']}`" + (f", lines {first} to {last}" if b["first"] else "")
            out.append(B.stash(B.cell(ui, ui["file_label"], "\n".join(lines), file=name)))
        elif b["kind"] == "save":
            out.append(B.stash(B.cell(ui, ui["save_label"], b["text"].rstrip("\n"), file=f"`{b['path']}`")))
        else:
            out.append(B.stash(B.cell(ui, ui["run_label"], b["text"].rstrip("\n"), shell=True)))
    return "".join(out) + body[at:]


ui = B.UI["en"]
B.title_words(st)
ui.update({"name": "Testoor, the short book", "store": "testoor-short", "proof_none": "", "pdf_local": "../../build/short/testoor-short.pdf",
           "proof": "Run on {d}, with Testoor " + version + ": {k} of {n} commands printed what this page shows.",
           "proof_how": "The commands of this page were typed one after the other in a fresh copy of the book's examples. The sign … marks what the page leaves out."})
B.COVER_PNG, B.BACK_PNG = SHORT / "assets" / "cover" / "cover.png", SHORT / "assets" / "cover" / "back.png"
B.BOOK_CSS += ("\n.chapter-page p code, .chapter-page li code { overflow-wrap: anywhere; } @media (max-width: 640px) { .chapter-page p .nb { white-space: normal; } }"
               "\n.sheet { border: 1px solid var(--rule); background: var(--paper); padding: 0.4em 1.2em; margin: 1.2em 0; overflow-x: auto; }"
               "\n.sheet table { border-collapse: collapse; width: 100%; } .sheet th, .sheet td { border-bottom: 1px solid var(--rule); padding: 0.3em 0.6em; text-align: left; }\n")
errors, web = B.check_type_scale() or [], []
for path, meta, body in pages:
    number, part = meta["number"], B.chapter_part(st, meta["number"])
    own = next(p["eyebrow"] for p in made if p["id"] == meta["id"])
    B.CELLS.clear()
    md = B.as_cells(cells(path.stem, body), ui, clear=False)
    n, good = count[path.stem]
    web.append(dict(key=path.stem, slug=f"ch{number}-{meta['id']}" if own.startswith("Chapter") else meta["id"], meta=meta, number=number,
                    title=meta["title"], eyebrow=(f"Part {B.ROMAN[part['number']]} · " if part else "") + own, spine=False, says=meta["says"],
                    body_html=B.convert_body(md, meta, ui, None, None, errors, path.stem), run={"runs": n, "kept": good, "ran": info["day"]},
                    words=B.words_of(body), preview=B.preview_of(re.sub(r"(?ms)^::: figure.*?^:::$|^@@CELL \d+@@$", "", md)), appendix=None))
for k, p in enumerate(web):
    p["prev"] = web[k - 1]["slug"] if k else ""
    p["next"] = web[k + 1]["slug"] if k + 1 < len(web) else ""
text = B.render_reader(st, web, {}, set())
left = B.check_colours(text)
if left or errors:
    sys.exit(f"the web reader: {errors} {left}")
(SHORT / "en").mkdir(exist_ok=True)
(SHORT / "en" / "index.html").write_text(text, encoding="utf-8", newline="\n")
print(f"short/en/index.html: {len(web)} pages, {len(text):,} characters")
