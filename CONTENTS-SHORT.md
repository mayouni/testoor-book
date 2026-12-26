# Testoor, the short book: contents proposed

*Version 2, 23 December 2026. Nothing of it is written until the author agrees (RULINGS.md, TESTOOR-D26). The book of 52
chapters stays online as the reference; each chapter here names the ones it is made from. Version 1 was read by a fresh
reader, a programmer who knew none of the three names: the gate moved after the first tests, Python came forward, and
each term is now said where it first stands.*

One small program runs through the whole book: a shop that adds prices, finds the largest one and prints a receipt.

**Introduction. What a test says** (7 pages). Testoor is a free program that runs your tests and tells you exactly what
they show. It belongs to Softanza, a platform for making software, and it works with the tests you have, in Python with
pytest for example. The first examples are in Haro, Softanza's programming language, which reads almost like English; a
Python reader is told which pages to begin with. *From 0.*

## Part I. A first test

1. **When an AI agent writes the code** (8). An agent can propose a thousand changes in an hour, more than a person can
   read, so tests must say whether each change is good. *From 1, 5.*
2. **Your first test** (12). You download Haro and Testoor, write a test of four lines, run it, then make it wrong on
   purpose and read what Testoor says. *From 9.*
3. **The tests you already have** (7). Testoor reads a test written as a story, as a list of checks, or as results noted
   beside the code, and rewrites none of them. *From 8, 10, 11.*

## Part II. What happened, and where

4. **Five verdicts, not two** (9). A test makes claims, each one a result that it expects. "Passed" and "failed" are too
   few words for them: the result was right, it was different, the test stopped before checking it, nothing was printed
   to judge it by, or only a person can say. *From 13, 15, 16.*
5. **When a result is different** (7). Either the program is wrong or the test is, and you learn how to tell. *From 14.*
6. **Your program, drawn as a graph** (8). Each function is a dot, each call from one function to another is a line, and
   the drawing shows what depends on what. *From 18, 20.*
7. **What each test runs** (8). A test passes through some of the functions, as a visitor passes through some streets of
   a town: Testoor calls that path a tour, and shows you the functions that no tour visits. *From 19, 20.*
8. **Which tests to run after a change** (9). Testoor picks the tests that ran the function you changed; the others can
   wait, and you learn when they cannot. *From 21, and what Testoor 3.6 added.*

## Part III. How far to trust a test

9. **The same run, twice** (9). A test that depends on the time or on chance can pass today and fail tomorrow, so the
   test itself says what time it is and which random numbers will come. *From 22 to 26.*
10. **Six grades of evidence** (9). Each function gets a grade, from "no test runs it" up to "tried on every possible
    input" and, for some claims about a program in Haro, "proved"; you ask for a higher grade where a mistake costs
    more. *From 27, 29, 30.*
11. **True for many inputs** (9). You state a rule instead of one example; Testoor tries hundreds of inputs and shows
    you the smallest one that breaks it. *From 28, 32.*
12. **Would your tests notice a mistake?** (8). Testoor puts mistakes into a copy of the program on purpose and lists
    those that no test noticed. *From 31.*

## Part IV. In your own project

13. **A program in Rust, or in another language** (8). A test speaks to Testoor with short lines that it prints; for Rust, a
    small tool prints them; and what Testoor does more when the program is in Haro. *From 48, 49.*
14. **Your pytest tests, as they are** (9). You add one plug-in to pytest and change no test: Testoor records what each
    test file runs, then picks the ones to run after each change. *New; and from 51.*
15. **Testoor in your team** (9). What to do on the first day, in the first weeks, and at each change. *From 50.*
16. **A page for those who decide** (7). Testoor writes one page that says what is tested, what is not, and what a
    change touches. *From 52.*

## Part V. No change without its tests

17. **A change must pass a gate** (10). In Haro a change can be written down with its author and its reason; the gate is
    the command that checks it against the rules of the program before keeping it. *From 2, 3.*
18. **A change kept, a change refused** (10). The gate also runs the tests that the change concerns: it keeps the change
    when they pass, refuses it when one does not, and can undo what it kept. *From 41, 42, 43.*
19. **When the change comes from an agent** (10). The gate asks more of an agent than of a person, and shows when a
    claim was removed or rewritten so that the tests would pass. *From 44, 46.*
20. **Testoor proposes, a person decides** (7). After a failure Testoor lists the functions to look at first, and for an
    untested one it drafts a test with the expected result left empty: a person fills it in. *From 47.*

## One last chapter

21. **Further uses** (12). Four short visits, each with one run and a link to the full chapters online: a sound that
    only an ear can judge; a small language made in Haro, tested with example sentences written in it; several versions
    of one function, compared; and this book, whose every command is itself a test. *From 34 to 40, 45.*

**Conclusion. Seven principles** (5). *From 53.*

## In figures

| | the reference, online | the short book |
|---|---|---|
| chapters | 52 | 21 |
| words | 122,000 | about 48,000 |
| pages, same size | 488 | about 200 |
| fixed parts of a chapter around its lesson | 8 | 3: a diagram, "What to remember" in three lines, one exercise |

- A word is explained once, where it first appears, and again in a two-page list of words at the end.
- What is planned and not built stays in the reference: the short book shows only what the reader can run.
- Every command is run when the book is made, as today.

Not taken from the reference: Softanza's own history with its tests (6, 7, 12), the inside of Testoor's checks (33), and
the detail of 4, 17, 25, 26, 29, 32 and 36 to 40 beyond the visits of chapter 21.
