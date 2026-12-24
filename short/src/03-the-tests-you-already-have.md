---
id: the-tests-you-already-have
number: 3
title: The tests you already have
says: "Testoor reads a test written as a story, as a list of checks, or as results noted beside the code, and rewrites none of them."
status: draft
---

Most programs have tests before they meet Testoor. Must you write them again?

No. Testoor reads the tests that exist, in the way they were written. In this chapter I show you the shop tested in three ways, then one run that reads all three. At the end we run a shop that stops too early, and you see what each way can still tell you.

::: figure s03-three-ways
Three ways of writing a test. Testoor reads each one as it is, and gives one answer for all of them.
:::

## As a story

You know this way: it is the one of chapter 2. A scenario names a situation, and each `Then` says what must be true in it.

```file three-ways/story_narrated.haro
```

It reads almost like a story that you would tell a colleague. It suits a program whose situations matter: a shop with nothing to sell, an account that is empty, a customer who comes back.

## As a list of checks

Many programmers write one line for each thing to check, with a small function of their own that prints `[OK]` or `[FAIL]`.

```file three-ways/list_narrated.haro
```

Here the function is called `check`, and it stands at the end of the file. `?` prints a line, and `+` joins two texts. The `=` inside each check asks a question: is the total equal to 20?

The code of this file has nothing in it for Testoor. Testoor reads the lines that the test prints: `[OK]` before a claim says that it is true, and `[FAIL]` says that it is not. This way is quick to write, and it suits a long list of small facts.

## As results noted beside the code

The third way is the shortest. You write the code, and under it, in a note, the result that it must print.

```file three-ways/notes_narrated.haro
```

A line that begins with `#` is a note, and the computer ignores it. Testoor does not ignore the ones that begin with `#-->`: it compares each one with what the line above printed.

You find such notes in the pages that explain how to use a program. They are useful to a reader, but nothing keeps them true: when the code changes, the note stays as it was, and it may now be false. When Testoor checks them, a false note is found at the next run.

## One run for all three

```run
> testoor walk three-ways --prose
KEPT        three-ways/list_narrated.haro  1 stops: 2 kept  …
KEPT        three-ways/notes_narrated.haro  1 stops: 2 kept  …
KEPT        three-ways/story_narrated.haro  1 stops: 2 kept  …
owned 3 tours, run 3 …
  claims: 6 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

Three tests, written in three ways, and one answer: six claims, all true. The list and the notes have no scenario, so Testoor counts each of those files as one step.

Must you rename your files, so that they end with `_narrated.haro`? No: tell Testoor the ending that you use. If your tests are in a folder `tests`, with names that end in `_test.haro`, you type `testoor walk tests --suffix _test.haro --prose`.

## Which way to choose?

Keep the way that your team already uses. When you write a new test, one difference is worth knowing. It shows when a program stops too early.

The folder `stopped` holds three tests of the shop where nothing was sold, one in each way. Each makes two claims: the total is 0, and the largest is 0. As you know, the program stops on the second one. Here is the list:

```file stopped/list_narrated.haro 1-4
```

```run
> testoor walk stopped --prose
BROKE       stopped/list_narrated.haro  1 stops: 1 kept  …
BROKE       stopped/notes_narrated.haro  1 stops: 1 kept, 1 unreached  …
    unreached  (the file)  …
        unreached  Largest([])
BROKE       stopped/story_narrated.haro  1 stops: 1 kept, 1 unreached  …
    unreached  No price at all  …
        unreached  its largest is 0
…
exit 1
```

Compare the three lines that begin with `BROKE`. All three tests stopped before their end. For the story, Testoor names the claim that was never checked, in your words. For the notes, it names it by its line of code, `Largest([])`. For the list, it counts only the claim that was printed.

Why this difference? Testoor reads the `Then` lines of a story, and the notes, before it runs the test, so it knows which claims to expect. The claims of a list appear only when the test prints them, and this test stopped before it printed the second one.

| | As a story | As a list | As notes |
|---|---|---|---|
| Good for | situations | many small facts | examples that people read |
| A claim is named by | your words | your words | its line of code |
| If the program stops early | the missing claims are named | the stop is reported | the missing results are named |

## And the tests of other languages?

The same idea holds outside Haro. If your program is in Python, your pytest tests stay as they are: Testoor starts pytest, and a plug-in, a small addition to pytest, tells Testoor what each test did. Chapter 14 shows it. If your program is in Rust, a command does the same for the tests that you run with cargo, Rust's own tool. For any other language, a test can print a few short lines that Testoor reads: chapter 13 shows them.

In each case you add Testoor beside your tests, and you can take it away again without changing one of them.

## What to remember

- Testoor reads your tests as they are written, and one run can hold tests of several kinds.
- A result noted beside the code becomes a claim that is checked at every run.
- When a program may stop early, write a story: Testoor names each claim that was never checked, in your own words.

## Try it yourself

The shop of this book has carried a mistake since the introduction: with no price, `Largest` stops the program. I leave the repair to you.

Open `shop/shop.haro` and correct `Largest`, without looking at chapter 1 if you can. Then run `testoor walk stopped --prose` again. All three lines must begin with `KEPT`, each with two claims kept. If one still begins with `BROKE`, the program stops before your correction: ask yourself which line of `Largest` runs first.

You now know how a test is written and run. Part II looks closely at what the run shows you: the five things that can happen to a claim, one of which only a person can judge, and the path that each test takes through your program.
