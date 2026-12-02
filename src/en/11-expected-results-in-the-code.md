---
id: expected-results-in-the-code
part: 2
number: 11
title: Expected results written in the code
subject: an expected result written in the code
says: "The result that a line of code must give can be written under that line, as a note that the computer ignores, and Testoor judges each such note as a claim."
stage:
  built: "Testoor reads, in a Haro test, an expected result written under a line of code, or beside it, after the sign #-->, and judges it in order against what the test printed; every run of this chapter"
  designed: "the same reading for a file that mixes expected results with a scenario, each claim kept in its own step"
  next: "chapter 12: a library's own tests, run on a version made from it"
status: draft
---

This chapter is about the shortest way of writing a test: a line of code that prints a result, and under it, as a note, the result it must print. Softanza's library holds thousands of such notes, written beside its examples. I show how to write them in Haro, Softanza's programming language, and how Testoor, the testing framework of this book, judges each of them as a claim: a statement of the result that a program must give.

## What is usually done

Many programmers write, in the documentation of a function, an example of its use and the result it gives. In Python, a tool called doctest runs the examples written in that documentation and compares what they print with what the documentation says.

In most projects, though, the result written beside an example is not checked by any program. It is a note for the reader, and it stays true for as long as nobody changes the code. When the code changes, the note can become false, and nothing says so.

## The principle of this chapter

**The result that a line of code must give can be written under that line, as a note that the computer ignores, and Testoor judges each such note as a claim.**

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

`KEPT`, with `3 kept`: the three promises were kept, which is Testoor's word for a claim that was true. The test has no scenario, so Testoor put its three promises in one step of its own, which it calls `(the file)`.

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
In words: two promises were kept, and one was not. Testoor names it by its code, `Total([4, 10, 6])`, and gives the number 1.
:::

`DIVERGED`: the test ran to its end, and one of its claims had a result different from the one expected. A promise has no title of its own, so Testoor names it by the code it is about: `Total([4, 10, 6])`. The program printed 20, and the note said 21.

## How a note is compared

Testoor compares each promise with the lines that the test printed, in order: the first promise with the first lines, the next one after the line where the first was found. Three rules decide whether a promise is kept.

1. A short promise, of fewer than five characters, such as `20`, must equal a whole printed line. Without this rule, `6` would be found inside a line that prints `[ 6, 28 ]`, and a wrong result would pass.
2. A promise of five characters or more may be found inside a longer line, since a line often prints a label beside its value.
3. A promise that begins with `ERROR:` says that the line above it must stop the program, and what is searched for is the error's message.

These rules were learned from a program that compared promises before Testoor, by watching it accuse the library of mistakes it had not made; they are written at the top of the file of Testoor that applies them.

## What I chose not to do

I refused to let a note become false without anyone knowing. An expected result written in the code is a claim, and Testoor judges it at every run, as it judges a claim written with `Then`.

I refused to ask the library to rewrite its notes as tests of another kind. The notes are read where they are, as they are.

## The tests behind this chapter

The runs of this chapter are made each time the book is made. Testoor's reading of a promise in a Haro test is held by a test of its core, "an expected result written in the code is a claim: `#-->` under its code, or beside it"; its comparison of a promise with what a test printed is held by its stored verdicts, among them three cases on promises written in different spellings, on a promise that lies, and on a promise of an error. All 186 tests of the core passed on 2 December 2026, at commit 0c169ad59 of Softanza's library.

## Where the usual way is better

A test written with `Then` gives each claim a sentence: "their total is 20". A promise is named only by its code, `Total([4, 10, 6])`, which says what was computed and not what was meant.

A promise is compared with printed text, so a result that prints in two ways, such as a number with or without its decimals, needs care in how the note is written. A claim written with `Then` compares two values directly.

And when the program stops with an error part of the way through, Testoor counts a promise that it did not find as not reached, even one above the error, as the program that came before it did. A test written with `Then` places the stop exactly.

## What is built, what is designed

Testoor reads, in a Haro test, an expected result written under a line of code, or beside it, after the sign `#-->`, and judges it in order against what the test printed. The runs of this chapter show it.

A file that mixes promises with a scenario, each claim kept in the step where it is written, is designed; today the promises of a file are one step, `(the file)`.

## Try it yourself

Add a promise on the largest of an empty list to `promised/prices_narrated.haro`: the program stops there, with an error. Write the promise that the line must stop the program, with `#--> ERROR:` and a word of the error's message, and run the folder.

Read what Testoor says of the test, and of each promise. Then decide whether a test that expects an error should count as a test that ran to its end. Answer that question yourself, and compare your answer with chapter 13's five verdicts.

The next chapter takes the tests of a whole library and runs them on a version that a team made from it.
