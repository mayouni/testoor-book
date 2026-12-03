#!/usr/bin/env python3
"""The book, run by Testoor. Writes a manifest with one tour for each chapter that holds a block, each tour the chapter
run by tools/book_tour.py, and gives it to `testoor run`, which starts each tour and judges it from the lines it prints.

    python tools/book_testoor.py

Writes data/book.manifest.json, Testoor's record of the run as Testoor printed it, data/book-testoor.json, and
data/book-testoor.meta.json: the day, the minute and the SHA-256 of the two programs, which a record does not hold.
Chapter 34 prints the record (a `record` block). Exit status: Testoor's.
"""
import hashlib
import subprocess
import sys

from book_common import DATA, ROOT, blocks, day, env_path, now, save_json, sources, stamp


def main():
    exe = {"haro": env_path("HARO", "the runtime that runs Haro programs"),
           "testoor": env_path("TESTOOR", "the Testoor program")}
    tours = []
    for path, _, body in sources("en"):
        if not blocks(body):
            continue
        tours.append({"file": f"src/en/{path.name}", "cwd": ".",
                      "argv": ["python", "tools/book_tour.py", f"en/{path.stem}"], "readable": 1})
    save_json("book.manifest.json", {"run": {"by": "the build of the Testoor book", "root": "src/en", "topic": "the book"},
                                     "tours": tours})
    t = now()
    done = subprocess.run([str(exe["testoor"]), "run", "data/book.manifest.json", "--json", "--timeout", "600000"],
                          cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (DATA / "book-testoor.json").write_text(done.stdout, encoding="utf-8", newline="\n")
    sums = {k: hashlib.sha256(v.read_bytes()).hexdigest()[:16] for k, v in exe.items()}
    save_json("book-testoor.meta.json", {"date": day(t), "stamp": stamp(t), "programs": sums, "exit": done.returncode})
    print(f"book run by Testoor: {len(tours)} tour(s), exit {done.returncode}; the record in data/book-testoor.json")
    if done.stderr.strip():
        print(done.stderr.strip()[-2000:])
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())
