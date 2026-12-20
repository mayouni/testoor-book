# The Testoor book: rules for whoever writes here

This repository is one book of AYOUNI Press: *Testoor: Testing for Refinement-Oriented Programming, Softanza's paradigm
for the agentic era: every program a graph, every test a tour*, by Mansour Ayouni, the fifth of the AYOUNI books. It
instantiates the **AYOUNI Writing Framework 0.8** (`ayouni/writing-framework/FRAMEWORK.md`, at 6bd5b73): read it whole
before touching prose. Where this file is silent, the framework rules. The design of the book and of its site is in the
Softanza library's repository, `libraries/stzlib/base/testoor/TESTOOR_BOOK_AND_SITE.md`, and its contents in
`TESTOOR_BOOK_CONTENTS.md` beside it (version 13, stzlib 147a0f23e). The author's rulings are in `RULINGS.md`.

## What the book is about

The author's statements of 1 December 2026 are the brief (RULINGS.md, TESTOOR-D06 and TESTOOR-D07): Testoor is a
testing framework made, like everything in Softanza, by thinking testing again from first principles; it was born from
Softanza's need to test its own large library; it serves any software; and it is most useful for Refinement-Oriented
Programming, the paradigm that Softanza holds to be what the agentic era needs. **The focus is Softanza and its
paradigm**, and that Testoor serves programs in other languages shows that its principles belong to testing in general.
Since TESTOOR-D13 and D14 the book **stands on Haro**, Softanza's language: Testoor uses what Haro knows about a program,
and the examples are written in Haro, except in Part XI.

## The evidence: the book runs

- Every command a chapter prints is a `run` block, given to `haro` or `testoor` in the **working folder**: Haro's `spike`
  folder at the pin (`tools/book_common.py`, `HARO_PIN`), with this book's `examples/` laid over it, each chapter in a
  fresh copy. Every line printed under the command must be among what the program printed, in order; `…` stands for
  any run of characters (a time, a seed). A run that does not answer as printed fails the build
  (`python tools/book_run.py`).
- A file the reader saves is a `save PATH` block, written into the copy before the next run. A file the page shows is a
  `file PATH [A-B]` block, read by the build from the working folder; no file of Haro or of the examples is typed in a
  page.
- The machine is named by three environment variables, never in a file: `HARO_REPO`, `HARO`, `TESTOOR`. The record of
  the runs (`data/book-run.json`) carries the pin and the SHA-256 of both programs.
- A number of the record is quoted with its date and its source. A count the build can read is read.

## The plan

An introduction that sets the scene (`src/en/00-introduction.md`), then eleven parts. Part I: Refinement-Oriented
Programming, Haro, and the evidence a gate needs (chapters 1 to 7). Parts II to VIII: one principle each. Part IX: a
language made in Haro, tested by its own cases. Part X: Testoor at the gate. Part XI: any software, Testoor outside
Softanza. Each part has one sentence that says what it says (`src/structure.yaml`), and each chapter one sentence, its
principle: read in a row they are the book's argument (C13). After a change of a title, a part or the order: a contents
reading by a fresh reader (`briefs/contents-reader.md`).

## The shape of a chapter

The Aicha book's ten elements (its SHAPE-02 and SHAPE-03):

1. The opening, in the first person, a few sentences; its first sentence says what the chapter's subject is.
2. `## What is usually done`: how the subject is handled today, and by whom, named in each sentence: programmers,
   teams that test software, the people who write testing tools, the AI industry. Never "the field".
3. `## The principle of this chapter`: opens on one bold sentence, which the contents print. **Right after it, a
   diagram of the chapter's logic**, before the first command: `::: figure NAME`, a caption that labels it, `:::`. The
   drawing is data in `tools/figures.py` (boxes on a grid, arrows, a tone for Testoor, Haro, kept, refused, a person);
   the reader, the plain reader and the PDF all draw it, in the light and the dark colours. Every word and number in it
   is one that its chapter states. An AYOUNI book explains with diagrams (the author, 2026-12-20, RULINGS.md
   TESTOOR-D24); `python tools/figures.py` writes `build/figures.html`, every figure on one page, to be looked at.
4. Free sections (a title of six words at most) that run, then read.
5. `## The choices of the design`: each paragraph states one choice of Testoor, Haro, the gate or the page, in the third
   person ("Testoor does not...", "The gate never..."), then its reason. Never "I refused": the book is written in the
   name of its human author, and never from the side of the AI agent that drafted it (the author's AICHA-D25, said again
   for this book on 2026-12-20, RULINGS.md TESTOOR-D23).
6. `## The tests behind this chapter`: the tests that hold what the chapter says of the programs.
7. `## Where the usual way is better`: the loss printed beside the win.
8. `## What is built, what is designed`: from the front matter's `stage`, in affirmative sentences.
9. `## Try it yourself`: an exercise on something real and unfinished, named as such.
10. A closing bridge to the next chapter, never a summary.

Front matter: `id`, `part`, `number`, `title` (as the contents print it: a chapter's title is the author's call, and he
read the contents' version 13), `subject`, `says` (the principle, as the contents print it), `stage` (`built`,
`designed`, `next`), `status: draft`. A free section's title is six words at most.

## The voice

The Aicha book's six rules, which come before every other line here:

1. **Never the builder's side.** No account of what was written, read, tried or measured while making the book, no
   sentence on what a chapter owes, no question to the author in a page. "I" is the author as teacher and as designer.
2. **Every new word is introduced**, where a chapter first uses it, in each chapter that uses it.
3. **Teach as he teaches.** A question to the reader, then the run, then the answer read line by line, then a verdict
   of a few words. Counted sets with names. A table when two things are set side by side.
4. **Say which is Testoor, which is Haro, which is Softanza.** Testoor works on a program in any language; on a program
   written in Haro it does more, with what Haro knows. A page that names a part of Softanza says so.
5. **No figure where a plain word exists** (C5). "Tour" is the author's word and stays, said in plain words where it is
   first used. "Graph" is explained where it is first used. Haro's own words are Haro's (a declaration, a sentence, a
   refinement, a court), each said in plain words where first used. Testoor's other names (stop, traveller, route, map,
   weather, logbook, souvenir, Testoor's court) stay in the commands and the files; a page says a step, a claim, a path,
   an interruption, the record of a run, a person's verdict.
6. **The reader is met with care** (C14): no general word for a precise thing, every term explained, no stock
   expression and no idiom, nothing assumed. Before a chapter is shown, a newcomer reads it.

**One word for one thing** (the design, section 3): a **result** (never an answer); a **claim**, with its expected
result; a **test** (what a person or an agent writes) and a **tour** (that test as Testoor runs it); a **verdict**, one of
five: the claim was **true**, the result was **different**, the run **did not reach** it, it **could not be judged**, a
person **has not yet judged** it; an **interruption**; a **mistake** (never a fault, a bug or a defect). The record's own
words (kept, diverged, unreached, unjudged) are given as the words the reader sees in the record. "Accepts" for what a
court admits; "lists" for what Testoor names.

- The language is **Haro**; the former host language is named nowhere.
- No emoji. No superlative without a source. A number read from a run carries its date and its commit.
- "I", "we", "you" as the framework's C6 says. Imperatives are the spine: run, save, read, try.

## What an agent never does here

- Fill a hole where a particular of the author's belongs. The hole is a question in `QUESTIONS-FOR-THE-AUTHOR.md`,
  never in a page.
- Invent a name, a date, a place, a memory or a sentence of the author's.
- Move a page beyond `draft`: only the author does.
- Type a count, a file of Haro or of the examples, or what a program prints.
- Name a customer, a partner, or a private repository.
