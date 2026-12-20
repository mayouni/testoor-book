---
id: three-ways-of-writing-a-test
part: 2
number: 10
title: Three ways of writing a test, all read by Testoor
subject: three ways of writing a test
says: "Softanza's library writes its tests in three ways: the way of chapter 9, a list of claims with one claim on each line, and expected results written beside the code; Testoor reads all three as tours and brings no way of its own; a test written for another testing tool keeps running in that tool, beside Testoor, as Part XI shows."
stage:
  built: "Testoor reads, in Haro, a test written with Scenario and Then, a list of claims printed one to a line, and expected results written in the code, and judges each of them; every run of this chapter"
  designed: "the record of every way read by the gate of Part X"
  next: "a reading, before the run, of the claims of a list written with a helper of its own, so that a claim the run never reached is known in that way too"
status: draft
---

This chapter is about the ways in which tests are written, and why Testoor, the testing framework of this book, has no way of its own. Softanza's library, the large collection of ready-made code that Softanza's programs are built with, writes its tests in three ways. I show one small test in each way, on the program of the introduction, and Testoor running all three in one run. A test is a small program that runs another program and checks its results, and each result that it expects is a claim. Testoor reads a test as a tour, its word for a test as it runs it. The tests of this chapter are written in Haro, Softanza's programming language.

## What is usually done

Each testing tool brings its own way of writing a test: its functions, the words that a test uses, and the names its files must have. JUnit, a testing tool for programs written in Java, asks for functions marked as tests; pytest, for programs written in Python, asks for functions whose names begin with `test`, and checks results with the word `assert`.

A team that adopts a tool therefore writes its new tests in the tool's way, and often rewrites its old ones. A large program used for years ends up with tests written in several ways, run by several tools, or rewritten with much work into one way.

## The principle of this chapter

**Softanza's library writes its tests in three ways: the way of chapter 9, a list of claims with one claim on each line, and expected results written beside the code; Testoor reads all three as tours and brings no way of its own; a test written for another testing tool keeps running in that tool, beside Testoor, as Part XI shows.**

::: figure ch10-three-ways
Three ways of writing a test, each read by Testoor as a tour, in one run with one record.
:::

## First way: a scenario

The way of chapter 9: `Scenario` opens a step of the test and `Then` makes a claim, with the result the program gave and the result expected. The first two lines bring in the program of the introduction and the file of the functions that write a test, from the folder `first-test`; `..` means the folder above. Save this test in a folder `three-ways`.

```save three-ways/scenario_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)
```

Testoor reads this way from the text, before the run, as chapter 8 showed: a line that begins with `Then(` is a claim.

## Second way: a list of claims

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

`?` prints a line. `+` joins two texts. `=`, inside `chk(...)`, asks whether two values are equal. Each `chk` line is one claim. The function `chk` itself is a helper: a function that prints the verdict of each claim it is given, `[OK]` when it is true and `[FAIL]` when it is not. Testoor recognises a helper by its name, one of `Chk`, `ChkEq`, `Sec`, `Then`, `Scenario` or `Summary`, in capitals or not, or, whatever its name, because its lines print `[OK]`, `[PASS]` or `[FAIL]`; it does not look for claims inside the helper, and it reads `[OK]` and `[PASS]` alike; it judges each claim from the line that the helper prints when the test runs.

## Third way: results in the code

The third way writes expected results in the code: under a line that prints a result, the result that it must print, after the sign `#-->`. The computer ignores everything after `#`; Testoor does not. Chapter 11 is about this way.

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

Read the record. Each line names a test, `KEPT` for a test that ran to its end with every claim true, its steps (`stops`, the record's word for a step) and its claims kept; tours is the record's word for tests; and the last line, `exit 0`, is the number Testoor gives at the end, 0 when no claim had a different result and every test ran to its end.

Three tests, written in three ways, and one record. Not one line of the three was written for Testoor: the first uses the library's functions `Scenario` and `Then`, in this book's shorter copy, the second its own helper, the third the notes written in the code. Testoor read each as it was written.

The two tests in the second and third ways have no scenario. Testoor gave each one step of its own, which the record names when it is written as data: `(the tour)` for the list, the name Testoor gives a step that it opens for claims made before any scenario, and `(the file)` for the expected results.

## A test written for another tool

A test written for another testing tool, such as pytest, is written in that tool's way, and keeps running in that tool: Testoor does not ask a team to rewrite it. A test in another language can also print its claims in lines of Testoor's own form; Part XI shows a test written in Python that prints its claims that way, run by Testoor.

## The choices of the design

Testoor has no way of writing tests of its own. A way of its own would ask every team to rewrite its tests: rewriting the tests that exist is the first of the six habits that chapter 7 named.

The three ways are not made into one. Each way has a reason: a scenario reads as a story, a list of claims is short to write, and an expected result written under the code reads as an example. Testoor reads them as they are.

## The tests behind this chapter

Testoor's reading of the three ways is held by the tests of its core, the main part of its program: "a helper is named so, or prints a verdict; its body holds no claim", for the second way, and "an expected result written in the code is a claim: `#-->` under its code, or beside it", for the third. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library.

## Where the usual way is better

One way of writing tests is easier to learn and to teach: a newcomer to a team that uses pytest learns one way, and reads every test of the team.

And in the second way, Testoor knows a claim only when the run prints it. If the program ends with an error before a `chk` line, Testoor never learns of that claim. A claim written with `Then` is known from the text before the run, and is counted as not reached.

## What is built, what is designed

Testoor reads, in Haro, a test written with `Scenario` and `Then`, a list of claims printed one to a line, and expected results written in the code, and it judges each claim. The run of this chapter shows the three.

Reading, before the run, the claims of a list written with a helper of its own, so that a claim that the run never reached is known in that way too, is the next thing to build.

## Try it yourself

Rewrite the test of chapter 9, the total of 5 and 10, in the second way and in the third. Put the two files in `three-ways`, and run the folder.

Then make the program end with an error in the middle of the list: add, before the last `chk` line, a `chk` on the largest of an empty list, which stops the program, since an empty list has no first price. Run again, and compare what Testoor says of the list with what chapter 8 showed of a scenario that stops. This is what Testoor's next thing to build answers: decide which way you would choose today for a test that may stop early, and why. Answer that question yourself.

The next chapter looks at the third way closely: an expected result written in the code, and how Testoor judges it.
