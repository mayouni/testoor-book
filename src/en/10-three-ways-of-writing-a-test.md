---
id: three-ways-of-writing-a-test
part: 2
number: 10
title: Three ways of writing a test, all read by Testoor
subject: three ways of writing a test
says: "Softanza's library writes its tests in three ways: the way of chapter 9, a list of claims with one claim on each line, and expected results written beside the code; Testoor reads all three as tours and brings no way of its own; a test written for another testing tool keeps running in that tool, beside Testoor, as Part XI shows."
stage:
  built: "Testoor reads, in Haro, a test written with Scenario and Then, a list of claims printed one to a line, and expected results written in the code, and judges each of them; every run of this chapter"
  designed: "a reading, before the run, of the claims of a list written with a helper of its own, so that a claim the run never reached is known in that way too"
  next: "chapter 11: the third way, expected results written in the code"
status: draft
---

This chapter is about the ways in which tests are written, and why Testoor, the testing framework of this book, brings none of its own. Softanza's library, the large collection of ready-made code that Softanza's programs are built with, writes its tests in three ways. I show one small test in each way, on the program of the introduction, and Testoor running all three in one run. A test is a small program that runs another program and checks its results; Testoor reads a test as a tour, its word for a test as it runs it.

## What is usually done

Each testing tool brings its own way of writing a test: its functions, the words that a test uses, and the names its files must have. JUnit, a testing tool for programs written in Java, asks for a class whose methods carry a mark; pytest, for programs written in Python, asks for functions whose names begin with `test`, and checks results with the word `assert`.

A team that adopts a tool therefore writes its new tests in the tool's way, and very often rewrites its old ones. A large program that has lived for years ends up with tests written in several ways, run by several tools, or rewritten at great cost into one way.

## The principle of this chapter

**Softanza's library writes its tests in three ways: the way of chapter 9, a list of claims with one claim on each line, and expected results written beside the code; Testoor reads all three as tours and brings no way of its own; a test written for another testing tool keeps running in that tool, beside Testoor, as Part XI shows.**

## The first way: a scenario and its claims

The way of chapter 9: `Scenario` opens a step and `Then` makes a claim, with the result the program gave and the result expected. Save this test in a folder `three-ways`.

```save three-ways/scenario_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)
```

Testoor reads this way from the text, before the run, as chapter 8 showed: a line that begins with `Then(` is a claim.

## The second way: a list of claims

Many tests of the library are written as a list of claims, one claim on each line, with a small function of their own that checks one claim and prints `[OK]` or `[FAIL]` before its text. Here the function is called `chk`; its first value is the claim, and its second is the check itself, true or false.

```save three-ways/list_narrated.haro
load "../first-test/prices.haro"

func chk(tWhat, bOk)
    if bOk
        ? "  [OK] " + tWhat
    else
        ? "  [FAIL] " + tWhat
    end
end

chk("the total of 4, 10 and 6 is 20", Total([4, 10, 6]) = 20)
chk("the largest of 4, 10 and 6 is 10", Largest([4, 10, 6]) = 10)
chk("the total of no price is 0", Total([]) = 0)
```

`?` prints a line. `+` joins two texts. Each `chk` line is one claim. Testoor recognises the function `chk` as a helper, a function that prints verdicts and holds no claim of its own, and it judges each claim from the line that the helper prints when the test runs.

## The third way: expected results in the code

The third way writes, under a line that prints a result, the result that it must print, after the sign `#-->`. The computer ignores everything after `#`; Testoor does not. Chapter 11 is about this way.

```save three-ways/promised_narrated.haro
load "../first-test/prices.haro"

? Total([4, 10, 6])
#--> 20
? Largest([4, 10, 6])
#--> 10
? Total([])  #--> 0
```

The last line says both on one line: the code, then its expected result.

## One run, three ways

Run the folder.

::: plate Three tests, written in three ways, run in one run
```run
> testoor walk three-ways --prose
KEPT        three-ways/list_narrated.haro  1 stops: 3 kept  (… s)
KEPT        three-ways/promised_narrated.haro  1 stops: 3 kept  (… s)
KEPT        three-ways/scenario_narrated.haro  1 stops: 2 kept  (… s)
owned 3 tours, run 3 (two figures, never summed)
  claims: 8 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```
In words: Testoor runs the three tests, one after the other. Each ran to its end, and each of its claims was true: eight claims in all.
:::

Three tests, written in three ways, and one record. Not one line of the three was written for Testoor: the first uses the library's four functions, the second its own helper, the third the notes of the code. Testoor read each as it was written.

The two tests in the second and third ways have no scenario. Testoor gave each one step of its own: `(the tour)` for the list, as chapter 8 said, and `(the file)` for the expected results, as chapter 11 shows.

## A test written for another tool

A test written for another testing tool, such as pytest, is written in that tool's way, and keeps running in that tool. Testoor does not ask a team to rewrite it. Part XI shows a test written in Python running beside Testoor, and how a test in another language prints its claims in lines that Testoor reads.

## What I chose not to do

I refused to give Testoor a way of writing tests of its own. A way of its own would ask every team to rewrite its tests, which is the first habit that chapter 7 named.

I refused to make the three ways one. Each way has a reason: a scenario reads as a story, a list of claims is short to write, and an expected result written under the code reads as an example. Testoor reads them as they are.

## The tests behind this chapter

The run of this chapter is made each time the book is made. Testoor's reading of the three ways is held by the tests of its core: "a helper is named so, or prints a verdict; its body holds no claim", for the second way, and "an expected result written in the code is a claim: `#-->` under its code, or beside it", for the third. All 186 tests of the core passed on 2 December 2026, at commit 0c169ad59 of Softanza's library.

## Where the usual way is better

One way of writing tests is easier to learn and to teach: a newcomer to a team that uses pytest learns one way, and reads every test of the team.

And in the second way, Testoor knows a claim only when the run prints it. If the program stops before a `chk` line, that claim is not counted as a claim that was not reached, as a claim written with `Then` would be: the run does not print it, and Testoor did not read it before.

## What is built, what is designed

Testoor reads, in Haro, a test written with `Scenario` and `Then`, a list of claims printed one to a line, and expected results written in the code, and it judges each claim. The run of this chapter shows the three.

Reading, before the run, the claims of a list written with a helper of its own, so that a claim that the run never reached is known in that way too, is designed.

## Try it yourself

Rewrite the test of chapter 9, the total of 5 and 10, in the second way and in the third. Put the two files in `three-ways`, and run the folder.

Then make the program stop in the middle of the list: add, before the last `chk` line, a `chk` on the largest of an empty list. Run again, and compare what Testoor says of the list with what chapter 8 showed of a scenario that stops. Decide which way you would choose for a test that may stop early, and why. Answer that question yourself.

The next chapter looks at the third way closely: an expected result written in the code, and how Testoor judges it.
