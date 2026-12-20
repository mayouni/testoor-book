"""What the book's tools share: the sources, their blocks, and the folder the runs are made in.

Lineage: adapted from the Aicha book's tools/book_common.py (ayouni/books/aicha-book 44234e8), which adapted the Zayn
book's. Kept as they were: ROOT, SRC, DATA, CACHE, FENCE, now, stamp, day, read_source, sources, structure, block_hash,
load_json, save_json, env_path. Changed: the snapshot is Haro's `spike` folder at the pin, with this book's `examples/`
laid over it, and a chapter's blocks are of three kinds: a run, a file saved, and a file shown.

The runs are made in one working folder, as a reader works: Haro's `spike` folder, where Haro keeps its languages, their
courts and their cases, with the book's own examples copied into it. Haro's tree is never touched: the folder is exported
at the pin (git archive, which reads the repository's history and writes nothing in it) into .cache/, and each chapter runs
in a fresh copy. Three things of the machine are named by environment variables and never written in a file of this
repository: HARO_REPO, the folder of the Haro repository; HARO, the runtime that runs Haro programs; and TESTOOR, the
Testoor program.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import tarfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DATA = ROOT / "data"
CACHE = ROOT / ".cache"
EXAMPLES = ROOT / "examples"
# THE PIN: the commit of the Haro repository whose `spike` folder the runs use. A commit, never a branch. Moving the pin
# is a decision with a row in DECISIONS.md, followed by a full run.
HARO_PIN = "854f02b25790fce771cbc65bf1da2a80b91c16c3"

FENCE = re.compile(r"(?ms)^```([^\n]*)\n(.*?)^```[ \t]*$")
# `python` since Part XI: the pages of a program in another language type two commands of it (DECISIONS RUN-07)
PROGRAMS = ("haro", "testoor", "python")


def now():
    """One reading of the clock, never composed."""
    return datetime.datetime.now().astimezone()


def stamp(t):
    """A clock reading as the book prints it: date, minute and the offset from UTC."""
    z = t.strftime("%z")
    return t.strftime("%Y-%m-%d %H:%M ") + "UTC" + (z[:3] + ":" + z[3:] if z else "")


def day(t):
    """A date written in full, as the house writes dates."""
    return f"{t.day} {t.strftime('%B %Y')}"


def read_source(path):
    """Front matter (a dict) and body (Markdown) of one chapter file."""
    text = path.read_text(encoding="utf-8").replace("\r", "")
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: no front matter")
    _, fm, body = text.split("---\n", 2)
    meta = yaml.safe_load(fm) or {}
    for key in ("id", "number", "title", "status"):
        if key not in meta:
            raise SystemExit(f"{path}: front matter has no '{key}'")
    return meta, body.lstrip("\n")


def sources(lang="en"):
    """The chapter files of one language, in book order."""
    d = SRC / lang
    if not d.exists():
        return []
    return sorted([(p, *read_source(p)) for p in sorted(d.glob("*.md"))], key=lambda r: r[1]["number"])


def structure():
    return yaml.safe_load((SRC / "structure.yaml").read_text(encoding="utf-8"))


def block_hash(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def load_json(name, default=None):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def save_json(name, data):
    DATA.mkdir(exist_ok=True)
    (DATA / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- the blocks a chapter holds

def blocks(body):
    """Every block of a chapter that the build acts on, in order, as dicts with a `kind`:

    ```run          a command and what it must print. Its first line is the command as a person types it, `> haro ...` or
                    `> testoor ...`. Every other line is a line the program must print, in that order: `…` inside a line
                    stands for any run of characters, a line that is only `…` for some lines left out, and a last line
                    `exit: N` for the exit code. The info string may say `err` when the lines are read from what the
                    program prints on its error stream as well.
    ```save PATH    a file the reader saves in the working folder, whole; it is written there before the next run.
    ```file PATH [A-B]  a file of the working folder, shown as it is, lines A to B; the build reads it, never the page.
    ```graph PATH [RUN]  a graph record of the working folder, drawn as dots and lines (tools/book_graph.py); RUN, a walk's
                    record judged against it, fills each dot that a tour ran. Read, like a file, after the chapter's runs.
    ```record PATH  Testoor's record of its run of this book, a file of the book's own (data/book-testoor.json, written by
                    tools/book_testoor.py), printed as a table of the chapters with their verdicts and claims.
    """
    out = []
    for m in FENCE.finditer(body):
        info = m.group(1).strip().split()
        if not info:
            continue
        kind = info[0].lower()
        text = m.group(2).rstrip("\n")
        base = {"start": m.start(), "end": m.end(), "text": text}
        if kind == "run":
            lines = text.split("\n")
            command, expected, code = None, [], None
            for k, line in enumerate(lines):
                s = line.rstrip()
                if k == 0:
                    command = s[2:].strip() if s.startswith("> ") else None
                elif re.match(r"^exit:\s*\d+$", s.strip()):
                    code = int(re.findall(r"\d+", s)[0])
                elif s.strip():
                    expected.append(s)
            err = "err" in [w.lower() for w in info[1:]]
            out.append({**base, "kind": "run", "command": command, "expected": expected, "exit": code, "err": err,
                        "hash": block_hash("run\n" + ("err\n" if err else "") + text)})
        elif kind == "save" and len(info) >= 2:
            out.append({**base, "kind": "save", "path": info[1], "hash": block_hash("save\n" + info[1] + "\n" + text)})
        elif kind == "file" and len(info) >= 2:
            first = last = None
            if len(info) >= 3 and re.match(r"^\d+-\d+$", info[2]):
                first, last = (int(x) for x in info[2].split("-"))
            out.append({**base, "kind": "file", "path": info[1], "first": first, "last": last,
                        "hash": block_hash(f"file\n{info[1]}\n{first}-{last}")})
        elif kind == "graph" and len(info) >= 2:
            run = info[2] if len(info) >= 3 else None
            out.append({**base, "kind": "graph", "path": info[1], "run": run,
                        "hash": block_hash(f"graph\n{info[1]}\n{run or ''}")})
        elif kind == "record" and len(info) >= 2:
            out.append({**base, "kind": "record", "path": info[1], "hash": block_hash(f"record\n{info[1]}")})
    return out


# --------------------------------------------------------------------------- the working folder, pinned

def env_path(name, what):
    v = os.environ.get(name, "").strip()
    if not v:
        raise SystemExit(f"the environment variable {name} is not set: it names {what}")
    p = pathlib.Path(v)
    if not p.exists():
        raise SystemExit(f"the environment variable {name} names a place that is not there")
    return p


def snapshot():
    """Haro's `spike` folder at the pin, with the book's examples laid over it: exported once into .cache/."""
    snap = CACHE / f"spike-{HARO_PIN[:12]}"
    stamp_file = snap / ".examples-hash"
    want = examples_hash()
    if (snap / "forge.haro").exists() and stamp_file.exists() and stamp_file.read_text() == want:
        return snap
    repo = env_path("HARO_REPO", "the folder of the Haro repository")
    CACHE.mkdir(exist_ok=True)
    tar = CACHE / f"spike-{HARO_PIN[:12]}.tar"
    done = subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", "-o", str(tar), HARO_PIN, "spike"],
                          capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"the pin {HARO_PIN[:12]} could not be exported from the Haro repository: {done.stderr.strip()}")
    tmp = CACHE / "spike-tmp"
    if tmp.exists():
        shutil.rmtree(tmp)
    with tarfile.open(tar) as t:
        t.extractall(tmp, filter="data")
    tar.unlink()
    if snap.exists():
        shutil.rmtree(snap)
    (tmp / "spike").rename(snap)
    shutil.rmtree(tmp)
    if EXAMPLES.exists():
        shutil.copytree(EXAMPLES, snap, dirs_exist_ok=True)
    stamp_file.write_text(want)
    return snap


def examples_hash():
    h = hashlib.sha1()
    if EXAMPLES.exists():
        for p in sorted(EXAMPLES.rglob("*")):
            if p.is_file():
                h.update(str(p.relative_to(EXAMPLES)).replace("\\", "/").encode())
                h.update(p.read_bytes())
    return h.hexdigest()[:12]


def fresh_copy(snap, name):
    """A copy of the working folder for one chapter's runs: what the programs write there stays there. Beside the copies
    stands Haro's checked build where a reader's clone of Haro has it, `../vm/zig-out-safe/bin/` from `spike`, taken from
    the Haro folder that HARO_REPO names, so a page can name it as a reader types it (chapter 40)."""
    copy = CACHE / "run" / name
    if copy.exists():
        shutil.rmtree(copy)
    shutil.copytree(snap, copy)
    checked_build()
    return copy


CHECKED = ("vm", "zig-out-safe", "bin")


def checked_build():
    """Haro's checked build, laid where `../vm/zig-out-safe/bin/` from a chapter's copy finds it; None when the Haro
    folder holds none. The book names it as `haro.exe`, the build of the machine that makes the book."""
    src_dir = env_path("HARO_REPO", "the folder of the Haro repository").joinpath(*CHECKED)
    src = next((p for p in (src_dir / "haro.exe", src_dir / "haro") if p.is_file()), None)
    if src is None:
        return None
    dst = (CACHE / "run").joinpath(*CHECKED) / src.name
    if not dst.is_file() or dst.read_bytes() != src.read_bytes():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
    return dst


def file_lines(folder, rel, first=None, last=None):
    """Lines of a file of the working folder, as written; None when the file or the lines are not there."""
    p = (folder / rel).resolve()
    if not p.is_file() or folder.resolve() not in p.parents:
        return None
    lines = p.read_text(encoding="utf-8").replace("\r", "").rstrip("\n").split("\n")
    if first is None:
        return 1, len(lines), lines
    if first < 1 or last > len(lines) or first > last:
        return None
    return first, last, lines[first - 1:last]
