---
id: this-book-run-by-testoor
part: 7
number: 34
title: This book, run by Testoor
subject: the book's own examples, run as Testoor's tours, and the record of that run
says: "Every example in this book is a claim of a tour that Testoor ran when the book was made, one tour for each chapter; the record of that run, printed in this chapter, gives each chapter's verdict, how many of its claims were true, and the date."
stage:
  built: "the book's build acts on every block of every chapter in a fresh copy of the working folder and decides each block's claim (tools/book_run.py); each chapter is a tour that prints its claims in the form that Testoor's protocol defines (tools/book_tour.py), and testoor run gives each chapter its verdict and writes the record of the run and its exit code, from a manifest of those tours (tools/book_testoor.py); the record printed in this chapter"
  designed: "the site of this book, whose build checks every page before it is shown: no word alone on a last line, no line that lists what is missing, each name of a person or a customer only when released (the design of the book and its site, section 5.4)"
  next: "the site of this book, built with the checks that its design names"
status: draft
---

This chapter is about this book's own examples. Testoor, this book's testing framework, calls one run of a test a tour, and a claim is a result that a test says the program must give. Here each chapter is one tour, and each block of a page, a framed part such as a command and what it prints, is one claim. I show how the book's build, the program that makes the book's pages, acts on every block of every chapter; how Testoor judges the whole book from that, as it judges any program's tests; and the record of that run, with each chapter's verdict, how many of its claims were true, and on what day.

## What is usually done

Books and documents of programming hold examples, and a reader who types one and gets another result stops trusting the rest. Some tools run the examples of a document: doctest runs the examples written in the documentation of a program in Python, `mdbook test` runs the Rust examples of a book written with mdBook, and R Markdown runs the code of a report each time the report is made. Many books are checked by their authors, by hand, when they are written, and an example that a later version of the program changes goes unseen.

## The principle of this chapter

**Every example in this book is a claim of a tour that Testoor ran when the book was made, one tour for each chapter; the record of that run, printed in this chapter, gives each chapter's verdict, how many of its claims were true, and the date.**

::: figure ch34-book
Each chapter of the book is a tour that Testoor runs; its record is printed in chapter 34.
:::

## A page that runs

The working folder is the folder that chapter 9 prepares: Haro's folder `spike`, with this book's examples laid over it; Haro is Softanza's programming language, and Softanza the platform of this book's programs. A page of this book holds blocks of five kinds, and each block makes one claim:

| The block | What it shows | Its claim |
|---|---|---|
| a run block | a command after the sign `>`, and the lines it prints | run in the working folder, the command prints these lines, in this order; `…` inside a line stands for any part of it, and a line that is only `…` for lines left out |
| a save block | a file that you save in the working folder | the file is saved there |
| a file block | lines of a file of the working folder, read by the build, never typed | the working folder contains those lines |
| a graph block | a drawing of a graph record, Testoor's record of a program's functions and calls (chapter 18) | the record is there to be drawn |
| a record block | Testoor's record of its run of this book, below, with the start of the list of tours it was given | a record of a run of the book is there to be printed |

The book's build is a program of its own, `tools/book_run.py`. It acts on the blocks of a chapter in order, in a fresh copy of the working folder made anew for the chapter, so one chapter's files never reach another's: it saves each file, runs each command with Haro and Testoor, and compares what the command printed with what the page shows, line by line. Under each run block, the page says on what day it ran, with which commit, a commit being one saved state of Haro's files, and whether the command printed what the page shows. When a command does not print what its page shows, the build ends with the exit code 1, the number that a program gives back when it ends, 0 meaning that all went well, and the page says, under that block, that the command did not print it.

## Each chapter, a tour

To be judged by Testoor, each chapter is run as a tour. A second program of the book, `tools/book_tour.py`, acts on the chapter's blocks as the build does, decides each block's claim, and prints it in the form that Testoor's protocol defines, the form that the Python test of chapter 17 prints: for each block, `[testoor stop ...]` opens one step, named after the block, and `[testoor ok ...]` or `[testoor fail ...]` says whether its claim held. A manifest, the file that tells `testoor run` what to run (chapter 17), lists one tour for each chapter that holds a block, named by the file of the chapter's text, `src/en/...`, from which the page that you read is built. `testoor run` starts each tour and reads what it prints; it gives each chapter its verdict, and writes one record of the whole run and one exit code, as for any program's tests.

The book's folder, which holds its text, its examples and its programs, makes all of it with one command, `python tools/book_testoor.py`, run in that folder, which is why each tour's `cwd` is `.`, the folder itself. Three environment variables, named values that a program passes to the programs it starts, tell the programs where the rest is: `HARO_REPO` names Haro's folder, `HARO` the program `haro`, and `TESTOOR` the program `testoor`.

```record data/book-testoor.json
```

Each row is a chapter, read by Testoor as one tour: its verdict, `KEPT` when every claim held, its claims true out of all of its claims, one for each block, and the time that its tour took. The SHA-256 of a program is a number computed from every byte of it, so the same number means the same program.

This chapter is in the record too, with one claim, its record block. When Testoor runs this chapter's tour, the record on the book's disk is the one that an earlier run wrote, and the claim is that a record is there to be printed; when the run ends, Testoor's new record takes its place, and that new record, this chapter's row included, is what the page prints. What the record says is Testoor's.

## The choices of the design

The book types no result that a program prints. Every line under a run block is a line that the command printed when the book was made, `…` standing for what the page leaves out, and a command that does not print what its page shows makes the build end with the exit code 1.

The book does not give its own verdict. The book's programs decide each block's claim, and Testoor gives each chapter its verdict, the record and the exit code, with the same judge as for any program's tests; the page only sets that record out as a table.

## The tests behind this chapter

This chapter's test is the book. The record above is Testoor's, from the run of the day it names; the book's build also keeps a record of each block, in the book's file `data/book-run.json`, and the sentence under each run block is read from it. All 195 tests of Testoor's core, the main part of its program, passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

doctest and `mdbook test` come with their tools, and a writer adds an example and runs it with nothing more. This book's run needs its own programs, `tools/book_run.py`, `tools/book_tour.py` and `tools/book_testoor.py`, and the three environment variables that name Haro's folder, Haro and Testoor on the machine that makes the book.

## What is built, what is designed

The record above comes from what is built: the book's build acts on every block of every chapter in a fresh copy of the working folder and decides each block's claim; each chapter is a tour that prints its claims in the form that Testoor's protocol defines; and `testoor run` gives each chapter its verdict, and writes the record of the run and its exit code.

The site of this book is designed, that is, described in a document before its code is written: a build that checks every page before it is shown, for a word alone on a last line, for a line that lists what is missing, and for a name of a person or a customer that was not released. The design of the book and its site, `base/testoor/TESTOOR_BOOK_AND_SITE.md` in Softanza's library, names these checks in its section 5.4.

The site of this book, built with those checks, comes next.

## Try it yourself

Pick a run block of an earlier chapter, and run its command in your working folder, after the save blocks that come before it in the same chapter, since each chapter runs in its own copy. Compare what your computer prints with the page, line by line. Where they differ, is it the `…` of a part that changes from one run to the next, or something else?

Then a question for you: Testoor judged each chapter as one tour and each block as one claim. What would change in the record if each run block were a tour of its own?

The next part keeps a person's verdict, for what only a person can judge.
