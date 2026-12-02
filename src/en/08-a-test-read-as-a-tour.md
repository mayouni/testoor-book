---
id: a-test-read-as-a-tour
part: 2
number: 8
title: A test, read as a tour
subject: a tour
says: "Testoor reads a test as a tour: a tour takes a program through a few steps and says, at each step, the result that the program must give; such a statement is called a claim, and Testoor judges each claim separately."
stage:
  built: "Testoor reads the steps and the claims of a test from its text, before it runs it, and judges each claim with the line where it is written; every run of this chapter"
  designed: "the same reading for the other ways of writing a test that the library has used, as each one moves to Haro"
  next: "Part III: the five verdicts that Testoor gives a claim"
status: draft
---

This chapter is about the first thing that Testoor, the testing framework of this book, does with a test: it reads it. A test is a small program that runs another program and checks its results. Testoor reads a test as a text before it runs it as code, and it finds in that text the steps of the test and the claims made at each step. I show what Testoor reads in the test of the introduction, and how it judges each claim on its own.

## What is usually done

Most testing tools run a test first, and learn what it holds while it runs. The test calls a function of the tool, such as an assertion, a function that checks one result and stops the test when the result is wrong; the tool counts the assertions that ran, and reports the first one that failed.

So the tool knows only what ran. When a test stops early, because the program it tests stopped with an error, the claims after that point are never seen: no tool counts them, and no report names them.

## The principle of this chapter

**Testoor reads a test as a tour: a tour takes a program through a few steps and says, at each step, the result that the program must give; such a statement is called a claim, and Testoor judges each claim separately.**

A tour is Testoor's word for a test, as Testoor reads it and runs it. The word is new, and the thing is the same test: a person writes a test, and Testoor reads it as a tour.

## The text of a test

Here again is the test of the introduction. It tests a program of two functions, `Total()` and `Largest()`, on a list of prices, and it is written in Haro, Softanza's programming language. Read the numbers of its lines in the margin of your editor: they matter in this chapter.

```file first-test/prices_narrated.haro
```

Testoor reads this text, line by line, before it runs it. It looks for two things.

A line that begins with `Scenario(` opens a step: Testoor calls a step a stop, and the text between the quotation marks is its title. This test has two stops, on lines 4 and 10.

A line that begins with `Then(` is a claim of the stop in progress: the text between the quotation marks is the claim, and the two values after it are the result that the program gave and the result expected. This test has four claims, on lines 7, 8, 12 and 13.

The lines that begin with `Given` and `When` say what is given and what is done. They are for the person who reads the test, and Testoor keeps them as they are.

## What Testoor read, and what it judged

Now run the test, and ask for the record as data, in JSON, the way of writing data as text that the introduction showed. The record holds, for each stop and each claim, what Testoor read and what it judged.

::: plate The stops and the claims of a test, as Testoor reads and judges them
```run
> testoor walk first-test
{"testoor":"logbook",…"stops":[{"title":"Three prices","line":4,…"claims":[{"claim":"their total is 20","kind":"sees","line":7,"state":"kept"},{"claim":"their largest is 10","kind":"sees","line":8,"state":"kept"}]},{"title":"No price at all","line":10,…{"claim":"its largest is 0","kind":"sees","line":13,"state":"unreached"}]}…
```
In words: Testoor gives each stop its title and its line, and each claim its text, its kind, its line and its verdict. The last claim, on line 13, was not reached.
:::

Read the record of one claim: `{"claim":"their total is 20","kind":"sees","line":7,"state":"kept"}`. The claim is "their total is 20". Its kind is `sees`: the program's result is checked by a program, where a claim of the kind `perceives` waits for a person, as Part VIII shows. It is written on line 7. And its state, `kept`, is Testoor's verdict: the claim was true.

Now read the last claim: "its largest is 0", line 13, `unreached`. The program stopped on line 13, while it computed that claim's result, as the introduction showed, so the claim was never checked. But Testoor knows the claim, its text and its line, because it read them in the test before the run. A tool that learns a test only while it runs would not know that this claim exists.

## Each claim, on its own

The four claims of this test are judged one by one. Three are `kept`, and one is `unreached`. None of them is hidden by another: the claim that was not reached does not make the three before it count as failures, and the three that were kept do not make the run count as a pass.

Here is the same idea on a test that does not stop. Save this test in a folder of its own, `tour`: it loads the program and the four functions from the folder `first-test`, and its second claim is wrong on purpose.

```save tour/two_claims_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 6", Largest([4, 10, 6]), 6)
Then("their total, counted again, is 20", Total([6, 10, 4]), 20)
```

```run
> testoor walk tour --prose
DIVERGED    tour/two_claims_narrated.haro  1 stops: 2 kept, 1 diverged  seed …  (… s)
    diverged  Three prices  (… s)
        diverged  their largest is 6
…
exit 1
```

The test ran to its end. Two claims are `kept`, and one is `diverged`, Testoor's word for a claim whose result was different from the one expected: the largest of 4, 10 and 6 is 10, and the claim said 6. The claim after it was still checked, and still kept. Each claim has its own verdict, and the record names the one that differs.

## A claim before any step

A test may make a claim before it opens any scenario. Testoor then opens a stop of its own for it, named `(the tour)`, so that every claim belongs to a stop. Chapter 10 shows a test written that way.

## What I chose not to do

I refused to learn a test only by running it. A test is a text to be read before it is code to be run: what it claims is written in it, and a claim that the run never reached is still a claim, with its text and its line.

I refused to stop at the first claim that differs. Each claim is judged on its own, so a run that differs on one claim still says what it found about the others.

I refused to guess a claim's text. When a test builds the text of a claim while it runs, such as a claim written as `"the total of " + nCount + " prices"`, Testoor counts it when it reads the test, and records its text only when the run prints it.

## The tests behind this chapter

Testoor's reading of a Haro test is tested by its own tests of its core. Among them: "a literal is one quoted text followed by a comma or a parenthesis; anything built is not", the rule by which a claim's text is never guessed; "a helper is named so, or prints a verdict; its body holds no claim"; and "a claim whose text ends in a space is one claim, kept once". The stored verdicts of Testoor, runs whose right verdicts a person decided once, compare each record line by line each time Testoor's core is tested; on 2 December 2026, at commit 0c169ad59 of Softanza's library, all 186 tests of the core passed.

## Where the usual way is better

A tool that learns a test while it runs needs no rules about how a test is written. A claim can be made anywhere, in any form, and the tool finds it when it runs. Testoor finds a claim in a narrated test only on a line that begins with `Then(`.

And a test that stops at its first wrong result gives a short report, with one line to read. A team that fixes one mistake at a time may prefer it.

## What is built, what is designed

Testoor reads the stops and the claims of a Haro test from its text, before it runs it, and judges each claim with the line where it is written. Every run of this chapter shows it.

The library has used other ways of writing a test over the years. As each one moves to Haro, reading it in the same way is designed; chapter 10 shows the three that Testoor reads today.

## Try it yourself

Add a fourth claim to `tour/two_claims_narrated.haro`, before its `Scenario` line: a claim that the total of one price, 7, is 7. Run the folder again, and find, in the record, the stop that Testoor opened for that claim.

Then make the program stop in the middle of the test: add a claim on the largest of an empty list, after the second claim. Run again, and count the claims that Testoor reports as not reached. Decide whether a claim that the program never reached should count against the test, for it, or neither, and say why. That is the first question of Part III.

The next chapter writes a test from nothing, from the moment you have Haro and Testoor on your computer to the moment Testoor reads its claims.
