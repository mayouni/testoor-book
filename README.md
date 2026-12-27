# Testoor: the book

*Testoor: Testing for Refinement-Oriented Programming, Softanza's paradigm for the agentic era: every program a graph, every
test a tour.* By Mansour Ayouni. The fifth of the AYOUNI books.

Testoor is the testing framework of Softanza. This book teaches testing at a time when AI agents write much of the code, from
seven principles: read the tests, do not rewrite them; say exactly what happened; see the program as a graph; write down what
changes between two runs; grade the evidence; test the tests; keep a person's verdict. It shows each principle on programs
written in Haro, Softanza's programming language, then at the gate of Refinement-Oriented Programming, where a change is kept
or refused on the evidence of its tests, and then on a program written in Python, with the Testoor program alone.

The book runs. Every command a chapter prints is given to the program when the book is built, and a page whose output differs
stops the build. Testoor itself runs the book, one tour for each chapter, and chapter 34 prints that record. Every count is read
from a run, with its day.

Every page is a **draft** until its author has read it; the reader says so on each page.

## The short book

*Testoor, the short book: from a first test to a change that you can trust* is in this repository too, in `short/`. It teaches the
same seven principles in 21 chapters and 168 printed pages, on small programs in Python, Haro and Rust. Each chapter names the
chapters of the full book that go further.

- [Read it online](https://mayouni.github.io/ayouni/books/testoor-short/en/), in the AYOUNI reader.
- [The PDF to print](https://github.com/mayouni/testoor-book/releases/tag/short-proof-copy-2026-12-27), with its covers.

## Layout

| path | what it is |
|---|---|
| `src/structure.yaml` | the title block, the introduction, the eleven parts with the sentence each one says, the chapters, the conclusion |
| `src/en/` | the introduction, the 52 chapters and the conclusion, in Markdown, in the fixed shape `CLAUDE.md` describes |
| `en/index.html` | the reader, built and committed on the AYOUNI house's reader shell: one self-contained page |
| `reader/` | the house's reader shell, as the house carries it (the Aicha book's copy) |
| `print/release.json` | the press edition, a PDF to print with its covers: its size and its SHA-256; the PDF itself is attached to the repository's releases |
| `short/` | the short book: its pages in `src/`, its examples, its covers, and its reader, `en/index.html` |
| `examples/` | the programs and the tests that the chapters run; chapter 9 says how to copy them into the working folder |
| `assets/cover/` | the front and the back cover, and the illustration of Testour that they are drawn from |
| `data/` | what the last build ran: each command's verdict, and Testoor's record of its run of the book |
| `tools/` | the build: the runs, the book run by Testoor, the reader, the PDF, the covers |
| `research/` | what the readers of each part found, and what each finding became |
| `DECISIONS.md` | the decisions on the book, each with the choices it was made between |
| `RULINGS.md` | the author's rulings, each with his words |

## Building it

The build needs Python 3 with `markdown`, `PyYAML` and, for the PDF, `pypdf` and Chrome; Haro; and Testoor, named by three variables: `HARO_REPO`, the folder of
Haro's repository; `HARO`, the Haro program; `TESTOOR`, the Testoor program. Chapter 9 shows how to get each.

```text
python tools/book_run.py --all     # every command of every chapter, in a fresh copy of the working folder
python tools/book_testoor.py       # the book run by Testoor, one tour for each chapter
python tools/build_reader.py       # each page as text for a fresh reader, build/en/
python tools/build_book.py         # the reader, en/index.html, on the house's reader shell
python tools/print_book.py        # the PDF to print, print/testoor-en.pdf, laid out by Chrome (headless)
python tools/short_book.py        # the short book: its runs, its reader and its PDF, build/short/testoor-short.pdf
```

## Licence

The text is under CC BY-NC-ND 4.0, and the code and the examples under the MIT licence: see `LICENSE.md`.

Copyright © 2026 Mansour Ayouni. Free to read and share under CC BY-NC-ND 4.0; code under the MIT licence.
