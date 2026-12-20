---
id: a-test-read-as-a-tour
part: 2
number: 8
title: A test, read as a tour
subject: a tour
says: "Testoor reads a test as a tour: a tour takes a program through a few steps and says, at each step, the result that the program must give; such a statement is called a claim, and Testoor judges each claim separately."
stage:
  built: "Testoor reads the steps and the claims of a Haro test written with Scenario and Then from its text, before it runs it, and judges each claim with the line where it is written; every run of this chapter"
  designed: "the gate of Part X, which reads this record claim by claim"
  next: "the same reading, before the run, for each of the other ways in which the library has written tests, as they move to Haro"
status: draft
---

This chapter is about the first thing that Testoor, the testing framework of this book, does with a test: it reads it. A test is a small program that runs another program and checks its results, and each result that it expects is a claim. Testoor reads a test as a text before it runs it as code, and it finds in that text the steps of the test and the claims made at each step. I show what Testoor reads in the test of the introduction, and how it judges each claim on its own.

## What is usually done

Programmers who use most testing tools learn what a test holds only when it runs. A test calls a function of the tool, called an assertion, which checks one result and stops the test when the result is wrong. The tool then counts the tests that passed and the tests that failed, and reports the first assertion that failed in each.

So the tool knows only what ran. When a test stops early, because the program it tests stopped with an error, the claims after that point are not seen: the usual tools do not count them, and their reports do not name them.

## The principle of this chapter

**Testoor reads a test as a tour: a tour takes a program through a few steps and says, at each step, the result that the program must give; such a statement is called a claim, and Testoor judges each claim separately.**

Two things here have two names, one in plain words and one in Testoor's record. Here they are, so that the rest of the chapter can use them.

| The thing | In this book | In Testoor's record |
|---|---|---|
| what a person writes to check a program | a test | a tour, the test as Testoor runs it |
| one step of a test, such as one scenario | a step | a stop |

This book says step; the record says stop. When the word "stop" appears in a record, it means a step, and never a program stopping.

::: figure ch08-tour
Testoor reads a test as a tour of steps, with claims at each step, and judges each claim on its own.
:::

## The text of a test

Here again is the test of the introduction, with the number of each line before it. It tests a program of two functions, `Total()` and `Largest()`, on a list of prices, and it is written in Haro, Softanza's programming language. Its first two lines bring in the program and four functions that write a test: `Scenario`, `Given`, `When` and `Then`.

```file first-test/prices_narrated.haro
```

Testoor reads this text, line by line, before it runs it. It looks for two things.

A line that begins with `Scenario(` opens a step, and the text between the quotation marks is its title. This test has two steps, on lines 4 and 10.

A line that begins with `Then(` is a claim of the step in progress: the text between the quotation marks is the claim, the code after it computes the result that the program gives, and the last value is the result expected. This test has four claims, on lines 7, 8, 12 and 13.

The lines that begin with `Given` and `When` say what is given and what is done. They are for the person who reads the test; Testoor does not record them.

## What Testoor read and judged

Now run the test, and ask for the record as data with `--json`: JSON is a way of writing data as text that programs read easily, and the record holds, for each step and each claim, what Testoor read and what it judged. In JSON, braces `{ }` hold one record, brackets `[ ]` hold a list of records, and each pair `"name":value` is one part of a record. The page prints the line's parts that matter here, and `…` stands for the parts left out.

::: plate The steps and the claims of a test, as Testoor reads and judges them
```run
> testoor walk first-test --json
{"testoor":"logbook",…"stops":[{"title":"Three prices","line":4,…"claims":[{"claim":"their total is 20","kind":"sees","line":7,"state":"kept"},{"claim":"their largest is 10","kind":"sees","line":8,"state":"kept"}]},{"title":"No price at all","line":10,…"claims":[{"claim":"its total is 0","kind":"sees","line":12,"state":"kept"},{"claim":"its largest is 0","kind":"sees","line":13,"state":"unreached"}]}…
```
In words: Testoor gives each step its title and its line, and each claim its text, its kind, its line and its verdict. Three claims were true, and the last, on line 13, was not reached.
:::

The record begins with `"testoor":"logbook"`: logbook is Testoor's name for the record of a run. Read the record of one claim: `{"claim":"their total is 20","kind":"sees","line":7,"state":"kept"}`. The claim is "their total is 20". Its kind is `sees`, the record's word for a claim that a program checks; a claim of the kind `perceives` waits for a person to judge it, as Part VIII shows. It is written on line 7. And its state, `kept`, is Testoor's verdict: the claim was true.

Now read the last claim: "its largest is 0", line 13, `unreached`. On line 13 the program asked for the largest price of an empty list; `Largest()` looks for the first price, and an empty list has none, so the program stopped with an error, and the claim was never checked. But Testoor knows the claim, its text and its line, because it read them in the test before the run. A tool that learns a test only while it runs would not know that this claim exists.

## Each claim, on its own

The four claims of this test are judged one by one. Three are `kept`, and one is `unreached`. The claim that was not reached does not change the verdict of the three before it, and the three that were kept do not make the whole run true.

Here is the same idea on a test that runs to its end. Save this test in a folder of its own, `tour`: it brings in the program and the four functions from the folder `first-test`, where `..` means the folder above, and its second claim is wrong on purpose.

```save tour/claims_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 6", Largest([4, 10, 6]), 6)
Then("their total, counted again, is 20", Total([6, 10, 4]), 20)
```

```run
> testoor walk tour --prose
DIVERGED    tour/claims_narrated.haro  1 stops: 2 kept, 1 diverged  seed …  (… s)
    diverged  Three prices  (… s)
        diverged  their largest is 6
…
exit 1
```

The test ran to its end, with one step, `1 stops`. Two claims are `kept`, and one is `diverged`, Testoor's word for a claim whose result was different from the one expected: the largest of 4, 10 and 6 is 10, and the claim said 6. The claim after it was still checked, and still kept. The seed is a number that chapter 24 explains, and the time of the run, in seconds, is printed as `…` because it changes from one run to the next. The last line, `exit 1`, is the number that Testoor gives at the end: 0 when no claim had a different result and every test ran to its end, 1 here.

## A claim before any step

A test may make a claim before it opens any scenario. Testoor then opens a step of its own for it, named `(the tour)`, so that every claim belongs to a step. Chapter 10 shows a test written that way.

## The choices of the design

Testoor does not learn a test only by running it. A test is a text to be read before it is code to be run: what it claims is written in it, and a claim that the run never reached is still a claim, with its text and its line.

Testoor does not stop at the first claim that differs. Each claim is judged on its own, so a run in which one claim differs still says what it found about the others.

Testoor does not guess a claim's text. When a test builds the text of a claim while it runs, such as a claim written as `"the total of " + nCount + " prices"`, where `+` joins texts and `nCount` is a number, Testoor counts the claim when it reads the test, and records its text only when the run prints it.

## The tests behind this chapter

Testoor's reading of a Haro test is tested by its own tests of its core, the main part of its program. Among them: a test that a claim's text is read only when it is written directly between quotation marks, never when the test builds it while it runs; a test that a helper, a function that prints the verdicts of claims, holds no claim of its own; and a test that an expected result written in the code, which chapter 11 shows, is a claim. Testoor also keeps stored verdicts: the records of runs whose right verdicts a person decided once, which each new build of Testoor must write again, byte for byte. On 2 December 2026, at commit 336b660ce of Softanza's library, all 187 tests of the core passed.

## Where the usual way is better

A tool that learns a test while it runs needs no rules about how a test is written. A claim can be made anywhere, in any form, and the tool finds it when it runs. Before the run, Testoor reads a claim of a test written with `Scenario` and `Then` only on a line that begins with `Then(`.

And a test that stops at its first wrong result gives a short report, with one line to read. A team that corrects one mistake at a time may prefer it.

## What is built, what is designed

Testoor reads the steps and the claims of a Haro test written with `Scenario` and `Then` from its text, before it runs it, and judges each claim with the line where it is written. Every run of this chapter shows it.

The library has written tests in other ways over the years. Reading each of them in the same way, before the run, as it moves to Haro, is the next thing to build; chapter 10 shows the three ways that Testoor reads today.

## Try it yourself

Add a claim to `tour/claims_narrated.haro`, before its `Scenario` line: a claim that the total of one price, 7, is 7. Run the folder again with `--json`, and find, in the record, the step that Testoor opened for that claim.

Then make the program stop in the middle of the test: add a claim on the largest of an empty list, after the second claim. Run again, and count the claims that Testoor reports as not reached. This is the open question of Part III: should a claim that the program never reached count against the test, for it, or neither? Answer it yourself before you read chapter 13.

The next chapter writes a test from nothing, from the moment you have Haro and Testoor on your computer to the moment Testoor reads its claims.
