#!/usr/bin/env python3
"""Run the book: every command a chapter prints is given to the program it names, and what the program prints is set
against what the chapter prints under the command.

    python tools/book_run.py            # run the chapters whose blocks changed or never ran; keep the others' records
    python tools/book_run.py --all      # run every chapter again

Lineage: the Aicha book's tools/book_run.py (ayouni/books/aicha-book 44234e8): one record per block, a verdict per block,
exit status 1 on a broken promise. Changed: a chapter's blocks are runs of `haro` or `testoor`, files saved and files
shown, all in the working folder of book_common.snapshot().

A chapter's blocks are acted on in order, in a fresh copy of the working folder, so that what one run writes is there for
the next run of the same chapter, and in no other chapter. The runs are given HARO_EXE and a PATH on which `haro` is the
pinned runtime, as a reader's machine gives them, and nothing else of the machine's own.
Writes data/book-run.json. Exit status: 0 when every promise is kept, 1 when one is broken.
"""
import hashlib
import pathlib
import json
import os
import re
import shlex
import subprocess
import sys

from book_common import (HARO_PIN, PROGRAMS, ROOT, blocks, checked_build, day, env_path, file_lines, fresh_copy,
                         load_json, now, save_json, snapshot, sources, stamp)


def matches(expected, got):
    """True when the printed line is the expected one; `…` in the expected line stands for any run of characters."""
    if "…" not in expected:
        return expected == got
    return re.fullmatch(".*".join(re.escape(part) for part in expected.split("…")), got) is not None


def judge(block, output, code):
    """The promise of a block against what the program printed: its lines in order, and its exit code when it states one."""
    got = [l.rstrip() for l in output.replace("\r", "").split("\n")]
    at = 0
    for line in block["expected"]:
        want = line.rstrip()
        if want.strip() == "…":
            continue
        while at < len(got) and not matches(want, got[at]):
            at += 1
        if at == len(got):
            return "differs", f"the program did not print, in its place: {want}"
        at += 1
    if block["exit"] is not None and block["exit"] != code:
        return "differs", f"the exit code was {code}, the page states {block['exit']}"
    return "kept", ""


def run_one(block, copy, exe):
    if not block["command"]:
        return {"verdict": "differs", "why": "a run opens with a line '> haro ...', '> testoor ...' or '> python ...'", "exit": None}
    args = shlex.split(block["command"], posix=True)
    # `> FILE` at the end of a command saves what the program prints to that file, as a command window does
    into = None
    if len(args) >= 3 and args[-2] == ">":
        into = (copy / args[-1]).resolve()
        if copy.resolve() not in into.parents:
            return {"verdict": "differs", "why": f"{args[-1]} is outside the working folder", "exit": None}
        args = args[:-2]
    if not args or args[0] not in PROGRAMS:
        return {"verdict": "differs", "why": f"'{args[0] if args else ''}' is not one of {', '.join(PROGRAMS)}", "exit": None}
    env = {k: v for k, v in os.environ.items() if k not in ("HARO_EXE", "HARO_NOCACHE")}
    env["HARO_EXE"] = str(exe["haro"])
    env["PATH"] = str(exe["haro"].parent) + os.pathsep + env.get("PATH", "")
    done = subprocess.run([str(exe[args[0]]), *args[1:]], cwd=copy, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", env=env, timeout=600)
    printed = done.stdout + (("\n" + done.stderr) if block["err"] else "")
    if into is not None:
        into.parent.mkdir(parents=True, exist_ok=True)
        into.write_text(done.stdout, encoding="utf-8", newline="\n")
        printed = done.stderr if block["err"] else ""
    verdict, why = judge(block, printed, done.returncode)
    rec = {"verdict": verdict, "exit": done.returncode}
    if verdict != "kept":
        rec["why"] = why
        rec["printed"] = printed.replace("\r", "")[-4000:]
    return rec


def act(block, copy, exe):
    if block["kind"] == "run":
        return run_one(block, copy, exe)
    if block["kind"] == "save":
        target = (copy / block["path"]).resolve()
        if copy.resolve() not in target.parents:
            return {"verdict": "differs", "why": f"{block['path']} is outside the working folder"}
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(block["text"] + "\n", encoding="utf-8", newline="\n")
        return {"verdict": "kept"}
    if block["kind"] == "file":
        got = file_lines(copy, block["path"], block["first"], block["last"])
        return {"verdict": "kept"} if got else {"verdict": "differs", "why": f"{block['path']} {block['first']}-{block['last']} is not in the working folder"}
    if block["kind"] == "graph":
        for rel, key in ((block["path"], "nodes"), (block["run"], "ladder")):
            if rel is None:
                continue
            got = file_lines(copy, rel)
            if not got:
                return {"verdict": "differs", "why": f"{rel} is not in the working folder"}
            try:
                data = json.loads("\n".join(got[2]))
            except ValueError:
                return {"verdict": "differs", "why": f"{rel} is not JSON"}
            if key not in data:
                return {"verdict": "differs", "why": f"{rel} holds no {key}"}
        return {"verdict": "kept"}
    if block["kind"] == "record":
        # a file of the book's own: Testoor's record of its run of the book, written by tools/book_testoor.py
        try:
            data = json.loads((ROOT / block["path"]).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"verdict": "differs", "why": f"{block['path']} is not there, or not JSON: run tools/book_testoor.py"}
        if data.get("testoor") != "logbook" or not data.get("tours"):
            return {"verdict": "differs", "why": f"{block['path']} is not Testoor's record of a run"}
        return {"verdict": "kept"}
    return {"verdict": "differs", "why": f"unknown block {block['kind']}"}


def main():
    everything = "--all" in sys.argv
    exe = {"haro": env_path("HARO", "the runtime that runs Haro programs"),
           "testoor": env_path("TESTOOR", "the Testoor program"),
           "python": pathlib.Path(sys.executable)}
    snap = snapshot()
    t = now()
    sums = {k: hashlib.sha256(v.read_bytes()).hexdigest()[:16] for k, v in exe.items()}
    twin = checked_build()
    if twin is not None:
        sums["haro_checked"] = hashlib.sha256(twin.read_bytes()).hexdigest()[:16]
    old = load_json("book-run.json", {}) or {}
    same = old.get("run", {}).get("pin") == HARO_PIN and old.get("run", {}).get("programs") == sums \
        and old.get("run", {}).get("examples") == (snap / ".examples-hash").read_text()
    chapters, broken = {}, 0
    for path, meta, body in sources("en"):
        key = f"en/{path.stem}"
        bl = blocks(body)
        hashes = [b["hash"] for b in bl]
        before = old.get("chapters", {}).get(key)
        if before and same and not everything and [b.get("hash") for b in before["blocks"]] == hashes:
            chapters[key] = before
        else:
            copy = fresh_copy(snap, path.stem) if bl else None
            recs = []
            for b in bl:
                rec = act(b, copy, exe)
                recs.append({"hash": b["hash"], "kind": b["kind"], "what": b.get("command") or b.get("path"), **rec})
            runs = [r for r in recs if r["kind"] == "run"]
            chapters[key] = {"blocks": recs, "runs": len(runs), "kept": sum(r["verdict"] == "kept" for r in runs),
                             "ran": day(t), "stamp": stamp(t)}
            if bl:
                print(f"  {key}: {chapters[key]['kept']} of {len(runs)} runs answered as printed")
        for r in chapters[key]["blocks"]:
            if r["verdict"] != "kept":
                broken += 1
                print(f"  BROKEN {key}: {r['what']}\n         {r.get('why', '')}")
    save_json("book-run.json", {
        "run": {"date": day(t), "stamp": stamp(t), "pin": HARO_PIN, "programs": sums,
                "examples": (snap / ".examples-hash").read_text()},
        "chapters": chapters})
    total = sum(c["runs"] for c in chapters.values())
    kept = sum(c["kept"] for c in chapters.values())
    print(f"book run: {kept} of {total} runs answered as printed, at Haro {HARO_PIN[:7]}; haro {sums['haro']}, testoor {sums['testoor']}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
