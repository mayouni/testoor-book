---
id: expected-results-in-the-code
part: 2
number: 11
title: Expected results written in the code
subject: an expected result written in the code
says: "The result that a line of code must give can be written under that line, as a note that the computer ignores, and Testoor judges each such note as a claim."
stage:
  built: "Testoor reads, in a Haro test, an expected result written under a line of code, or beside it, after the sign #-->, and judges it in order against what the test printed; every run of this chapter"
  designed: "the record of every promise read by the gate of Part X"
  next: "each promise placed in the step where it is written, in a file that mixes promises with a scenario"
status: draft
---

This chapter is about a short way of writing a test: a line of code that prints a result, and under it, as a note, the result it must print. Softanza's library, the large collection of ready-made code that Softanza's programs are built with, holds more than twenty thousand such notes, written under the examples of its tests; nine hundred of them are in tests written in Haro (commit 0c169ad59). I show how to write them in Haro, Softanza's programming language, and how Testoor, the testing framework of this book, judges each of them as a claim: a statement of the result that a program must give.

## What is usually done

Many programmers write, in the documentation of a function, the text that explains how to use it, an example of its use and the result it gives. In Python, a tool called doctest runs the examples written in that documentation and compares what they print with what the documentation says.

In most teams of programmers, though, the result written beside an example is not checked by any program. It is a note for the reader, and it stays true for as long as nobody changes the code. When the code changes, the note can become false, and nothing says so.

## The principle of this chapter

**The result that a line of code must give can be written under that line, as a note that the computer ignores, and Testoor judges each such note as a claim.**

::: figure ch11-note
An expected result written as a note under a line of code is read by Testoor as a claim.
:::

## A note under the code

In Haro, a line that begins with `#` is a note that the computer ignores. A note that begins with `#-->` says what the line above it must print: Softanza calls it a promise. Save this test in a folder `promised`.

```save promised/prices_narrated.haro
load "../first-test/prices.haro"

# The program of the introduction, with what each line must print.
? Total([4, 10, 6])
#--> 20
? Largest([4, 10, 6])
#--> 10
? Total([5, 10])  #--> 15
```

`?` prints the result of what follows it. So the first line prints the total of 4, 10 and 6, and the note under it promises that it prints 20. The last line writes the code and its promise on one line, separated by the sign `#-->`.

To a person, the test reads as three examples with their results. To the computer, it is three lines that print, and four notes it ignores. To Testoor, it is three claims.

## Testoor judges the notes

```run
> testoor walk promised --prose
KEPT        promised/prices_narrated.haro  1 stops: 3 kept  (… s)
…
exit 0
```

Read the record, the result that Testoor prints about the run. `KEPT`, with `3 kept`: the test ran to its end, and its three promises were kept, which is Testoor's word for a claim that was true. A test's claims are grouped in steps; Testoor puts the promises of a file in one step of its own, which it calls `(the file)`: `1 stops` counts that step, stop being the record's word for a step. The last line, `exit 0`, is the number Testoor gives at the end: 0 when no claim had a different result and every test ran to its end.

## A promise that is not kept

Now break one promise. Save the test again, with a wrong total for 4, 10 and 6.

```save promised/prices_narrated.haro
load "../first-test/prices.haro"

# The program of the introduction, with what each line must print.
? Total([4, 10, 6])
#--> 21
? Largest([4, 10, 6])
#--> 10
? Total([5, 10])  #--> 15
```

::: plate An expected result written in the code, and not kept
```run
> testoor walk promised --prose
DIVERGED    promised/prices_narrated.haro  1 stops: 2 kept, 1 diverged  seed …  (… s)
    diverged  (the file)  (… s)
        diverged  Total([4, 10, 6])
…
exit 1
```
In words: two promises were kept, and one was not. Testoor names it by its code, `Total([4, 10, 6])`, and ends with the number 1, its exit.
:::

`DIVERGED`: the test ran to its end, and one of its claims had a result different from the one expected. The seed after the counts is a starting number for random choices, which chapter 24 explains; this test makes none. A promise has no title of its own, so Testoor names it by the code it is about: `Total([4, 10, 6])`. The program printed 20, and the note said 21.

## How a note is compared

Testoor looks for the first promise in the lines that the test printed, from the top; then for the next promise, in the lines after the one where it found the first; and so on, in order. Three of the rules that decide whether a promise is kept matter here.

1. A short promise, of fewer than five characters, such as `20`, must equal a whole printed line. Without this rule, `6` would be found inside a line that prints `[ 6, 28 ]`, and a wrong result would pass.
2. A promise of five characters or more may be found inside a longer line, since a line often prints a label beside its value.
3. A promise that begins with `ERROR:` says that the line above it must stop the program, and what is searched for is the error's message.

These rules come from an older program of the library that compared promises before Testoor: each one was added when that program reported a mistake that was not there. They are written at the top of the file of Testoor that applies them.

## The choices of the design

A note does not become false without anyone knowing. An expected result written in the code is a claim, and Testoor judges it at every run, as it judges a claim written with `Then`.

The library is not asked to rewrite its notes as tests of another kind. A note in a Haro test is read where it is, as it is.

## The tests behind this chapter

Testoor's reading of a promise in a Haro test is held by a test of its core, "an expected result written in the code is a claim: `#-->` under its code, or beside it"; its comparison of a promise with what a test printed is held by its stored verdicts. These are records of runs whose right verdicts a person decided once; each new build of Testoor must write them again exactly. Among them are three cases, on promises written in different forms, on a promise with a wrong expected result, and on a promise of an error. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library.

## Where the usual way is better

A test written with `Then` gives each claim a sentence: "their total is 20". A promise is named only by its code, `Total([4, 10, 6])`, which says what was computed and not what was meant.

A promise is compared with printed text, so a result that prints in two ways, such as a number with or without its decimals, needs care in how the note is written. A claim written with `Then` compares two values directly.

And when the program stops with an error part of the way through, Testoor counts a promise that it did not find as not reached, even one above the error: when a program stops with an error, what it printed is incomplete and the order of its lines can no longer be relied on, so Testoor does not call the promise different. The older program of the library did the same. A test written with `Then` shows exactly where the program stopped.

## What is built, what is designed

Testoor reads, in a Haro test, an expected result written under a line of code, or beside it, after the sign `#-->`, and judges it in order against what the test printed. The runs of this chapter show it.

Today the promises of a file are one step, `(the file)`. Placing each promise in the step where it is written, in a file that mixes promises with a scenario, is the next thing to build.

## Try it yourself

Add a promise on the largest of an empty list to `promised/prices_narrated.haro`: the program stops there, with an error. Write the promise that the line must stop the program, with `#--> ERROR:` and words of the error's message, which contains `Index out of range`, and run the folder.

Read what Testoor says of the test, and of each promise. Then decide whether a test that expects an error should count as a test that ran to its end. Answer that question yourself, and compare your answer with chapter 13's five verdicts.

The next chapter takes the tests of a whole library and runs them on a version that a team made from it.
