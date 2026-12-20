#!/usr/bin/env python3
"""One chapter of the book as a Testoor tour. Its blocks are acted on as tools/book_run.py acts on them, in a fresh copy of
the working folder, and each block is one step with one claim, printed in Testoor's own protocol, the form chapter 17's
Python test prints: `[testoor plan N]`, then for each block `[testoor stop TITLE]` and
`[testoor ok CLAIM]` or `[testoor fail CLAIM]`. Testoor judges the tour from those lines, and tools/book_testoor.py starts
one tour for each chapter with `testoor run`.

    python tools/book_tour.py en/27-six-grades-of-evidence

It exits 0 whatever the claims: the verdict is Testoor's to give.
"""
import pathlib
import sys

from book_common import blocks, env_path, fresh_copy, snapshot, sources
from book_run import act

CLAIM = {
    "run": "it prints what the page shows",
    "save": "the file is saved in the working folder",
    "file": "the working folder holds the lines the page shows",
    "graph": "the record is there to be drawn",
    "record": "Testoor's record of the book's run is there to be printed",
}


def title(block):
    if block["kind"] == "run":
        what = "> " + (block["command"] or "")
    else:
        what = f"{block['kind']} {block.get('path') or ''}".strip()
    # a title holds no closing bracket, which would end the protocol line
    return what.replace("]", ")")


def main():
    key = sys.argv[1]
    lang, stem = key.split("/", 1)
    body = next((b for p, _, b in sources(lang) if p.stem == stem), None)
    if body is None:
        print(f"[testoor plan 1]\n[testoor stop {key}]\n[testoor fail the chapter is in the book]")
        return 0
    exe = {"haro": env_path("HARO", "the runtime that runs Haro programs"),
           "testoor": env_path("TESTOOR", "the Testoor program"),
           "python": pathlib.Path(sys.executable)}
    bl = blocks(body)
    print(f"[testoor plan {len(bl)}]", flush=True)
    copy = fresh_copy(snapshot(), stem) if bl else None
    for b in bl:
        rec = act(b, copy, exe)
        print(f"[testoor stop {title(b)}]")
        print(f"[testoor {'ok' if rec['verdict'] == 'kept' else 'fail'} {CLAIM[b['kind']]}]", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
