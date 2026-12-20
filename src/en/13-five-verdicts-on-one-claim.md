---
id: five-verdicts-on-one-claim
part: 3
number: 13
title: Five verdicts on one claim
subject: a verdict
says: "Testoor gives each claim one of five verdicts: the claim was true, the result was different, the run did not reach the claim, the claim could not be judged, or a person has not yet judged it; each verdict is counted separately, and this chapter says what to do for each."
stage:
  built: "Testoor gives each claim of a run one of five verdicts, and counts each verdict separately, for each test and for the whole run; every run of this chapter; in Softanza's library, a gate whose stage of evidence refuses a change when a claim had a different result or a test did not run to its end, and, for a change proposed below the highest level of trust on a value marked as risky, when a claim was not reached or could not be judged"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "naming, for a claim that could not be judged, the line of the test that kept it from being checked"
status: draft
---

This chapter is about the verdict: the judgement that Testoor, this book's testing framework, gives to a claim. A claim is a statement of the result that a program must give, and a test is a small program that makes claims and checks them. Most testing tools judge a whole test with one of two words, passed or failed. Testoor gives each claim one of five verdicts. I show all five in one run, on tests written in Haro, the programming language of Softanza, the platform that this book's programs are built with, and I say what to do for each.

## What is usually done

Programmers who use most testing tools, such as pytest for programs written in the language Python, read a report of the tests that passed and the tests that failed. Many tools add a third word, skipped, for a test that a programmer chose not to run. A test passes when each of its checks gives the result expected, and it fails at its first check that does not.

So one word covers several events. In most tools, a test fails when a result was different. It also fails when the program it tests stops with an error before the test reaches its later claims, and those claims are not counted (chapter 8). And a check that only a person can make, such as whether a list of prices is easy to read on a screen, is not in the report at all: the programmers make it outside the tool, or do not make it.

## The principle of this chapter

**Testoor gives each claim one of five verdicts: the claim was true, the result was different, the run did not reach the claim, the claim could not be judged, or a person has not yet judged it; each verdict is counted separately, and this chapter says what to do for each.**

::: figure ch13-verdicts
Five verdicts on a claim: not reached, could not be judged, waiting for a person, kept, or diverged.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, where Haro keeps its examples, with this book's examples copied into it. One of them is the folder `first-test`, which holds the introduction's program and its test. Haro and Testoor must be on your computer (chapter 9). Open a command window in the working folder, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's files that it used: a commit is one saved state of a collection of files.

## Two tests, five verdicts

Save two tests in a folder `verdicts`, inside the working folder. Their first two lines load, that is, bring in, two files of the folder `first-test`: the introduction's program, which computes the total and the largest of a list of prices, and `narrated.haro`, which holds the functions that write a test (chapter 9). A function is a named piece of code, and `..` means the folder that holds this one. The tests' names end in `_narrated.haro`, as Testoor asks of the Haro tests that it runs in a folder.

The first test runs to its end.

```save verdicts/finished_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 6", Largest([4, 10, 6]), 6)
ThenPerceived("their list is easy to read on a screen", "prices.list-easy-to-read")

Scenario("Prices above 100")
if Total([4, 10, 6]) > 100
    Then("their total is above 100", Total([4, 10, 6]) > 100, true)
end
```

`Scenario` opens a step of the test, with its title. `Then` makes a claim: its text, the result that the program gives, and the result expected.

The first step, "Three prices", makes three claims. The first two are written with `Then`, and the second is wrong on purpose: the largest of 4, 10 and 6 is 10, not 6. The third is written with `ThenPerceived`, the fifth function of `narrated.haro`. It makes a claim that no program can check, "their list is easy to read on a screen", and gives it a name, `prices.list-easy-to-read`. A person's verdict on the claim is kept under that name, as Part VIII shows.

The second step, "Prices above 100", makes one claim inside a condition. `if` runs the lines up to its `end` only when what follows it is true, and `>` asks whether the number on its left is larger than the number on its right. The claim compares the answer of that question, `true` or `false`, with `true`. But the total of 4, 10 and 6 is 20, not above 100. So the lines inside the condition are skipped, and the claim is never checked.

The second test stops before its end.

```save verdicts/stopped_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("No price at all")
Then("its total is 0", Total([]), 0)
Then("its largest is 0", Largest([]), 0)
```

Its first claim is true. Its second asks for the largest price of an empty list, which stops the program with an error, as in the introduction: `Largest()` begins with the first price of the list, and an empty list has none.

What will Testoor say of these six claims? Run the folder: `testoor walk verdicts` runs every test of the folder `verdicts`, and `--prose` asks for the record, Testoor's account of the run, as text for a person. In what Testoor prints, `seed …` is a starting number for random choices, which chapter 24 explains and these tests do not use; `(… s)` is a time in seconds; and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

::: plate Five verdicts in one run
```run
> testoor walk verdicts --prose
DIVERGED    verdicts/finished_narrated.haro  2 stops: 1 kept, 1 diverged, 1 unjudged, 1 unperceived  seed …  (… s)
    diverged  Three prices  (… s)
        diverged  their largest is 6
        unperceived  their list is easy to read on a screen
    unjudged  Prices above 100  (… s)
        unjudged  their total is above 100
BROKE       verdicts/stopped_narrated.haro  1 stops: 1 kept, 1 unreached  seed …  (… s)
    unreached  No price at all  (… s)
        unreached  its largest is 0
owned 2 tours, run 2 (two figures, never summed)
  claims: 2 kept, 1 diverged, 1 unreached, 1 unjudged, 1 unperceived
…
exit 1
```
In words: of the six claims of the two tests, two were true, one had a different result, one was not reached, one could not be judged, and one waits for a person.
:::

## Reading the record

Read the record line by line.

| The line | What it says |
|---|---|
| `DIVERGED verdicts/finished_narrated.haro 2 stops: ...` | the first test: its verdict, its file, its two steps, which the record calls stops, and its claims counted by verdict |
| `diverged Three prices`, and the lines under it | a step, and under it each of its claims that was not true; a claim that was true is counted on the test's line, and not named |
| `BROKE verdicts/stopped_narrated.haro ...` | the second test: it stopped because the program stopped with an error |
| `owned 2 tours, run 2` | the tests in the run's scope, here the two tests of the folder, and the tests that Testoor started; a tour is the record's word for a test |
| `claims: 2 kept, 1 diverged, ...` | the claims of the whole run, counted by verdict |
| `exit 1` | the number that Testoor gives at the end of the run |

Six claims, and five verdicts. Here they are in this book's words and in the record's.

| In this book | In the record | What happened |
|---|---|---|
| the claim was true | kept | the program gave the result expected |
| the result was different | diverged | the program gave another result |
| the run did not reach the claim | unreached | the test stopped before it checked the claim |
| the claim could not be judged | unjudged | the test went past the claim without checking it, and ran to its end |
| a person has not yet judged it | unperceived | the claim waits for a person |

Five numbers, side by side: Testoor never adds them into one score.

The first word of each test's line sums up the test. For a test that did not run to its end, it says how the test ended: `BROKE`. For a test that ran to its end, it is the most serious verdict among the test's claims, in this order, from the least serious to the most: kept, unperceived, unjudged, unreached, diverged. So the first test is `DIVERGED`.

## What to do for each verdict

**The claim was true**, `kept`: the program gave the result expected, in this run. Nothing more is needed for this run. Chapter 15 says what a true claim does not tell you.

**The result was different**, `diverged`: the program gave a result other than the one expected. One of the two is wrong, the program or the test, and you decide which: chapter 14 shows how.

**The run did not reach the claim**, `unreached`: the test stopped before the claim was checked. Here the program stopped with an error while it computed the result for the claim, so the claim was never compared with anything. Testoor read the claim in the text of the test before the run, so it can name it (chapter 8). Nothing is known of the claim. Find why the test stopped, correct that, and run the test again: the claim then gets one of the other verdicts.

**The claim could not be judged**, `unjudged`: the test went past the claim without checking it, and ran to its end. Testoor read the claim before the run; the run skipped it, here because a condition was false, and never printed its verdict. A claim that some runs skip is checked only by the others. Move it out of its condition, so that every run checks it; or give the test prices that make the condition true; or remove it.

**A person has not yet judged it**, `unperceived`: the claim waits for a person. Here `ThenPerceived` printed the claim's text followed by `[testoor perceive prices.list-easy-to-read]`. That mark tells Testoor that the claim is for a person to judge. Look at what the claim is about, here the list of prices on a screen, and record your verdict, with your name and your words. Part VIII shows how, and how a run given the file of persons' verdicts reads yours.

## The number at the end of a run

When a program ends, it gives a number to the program that started it: here to your command window, and often to a program that runs a team's tests each time a programmer changes the team's program (chapter 16). Testoor gives 0 when no claim had a different result and every test ran to its end, 1 otherwise, and 2 when it could not run at all.

This run ends with the number 1, because one claim had a different result and one test did not run to its end. A claim that could not be judged, or that a person has not yet judged, does not by itself make the number 1. It is not a claim found false, and the record counts it under its own name.

## An error that a test expects

Chapter 11 asked you a question: should a test that expects an error count as a test that ran to its end? In this test, `?` prints the result of what follows it, and a note that begins with `#-->` says what the line above it must print; chapter 11 calls such a note a promise. The second promise, `#--> ERROR:`, says that the largest price of an empty list stops the program with an error whose message contains `Index out of range`: the program asked for a position, an index, that the list does not have.

```save expected-error/prices_narrated.haro
load "../first-test/prices.haro"

? Total([4, 10, 6])
#--> 20
? Largest([])
#--> ERROR: Index out of range
```

::: plate An error that the test expected
```run
> testoor walk expected-error --prose
KEPT        expected-error/prices_narrated.haro  1 stops: 2 kept  (… s)
…
exit 0
```
In words: both promises were kept, the error among them, and Testoor ends with the number 0.
:::

The test has no `Scenario`: Testoor puts the promises of a file in one step of its own, which it calls `(the file)`, and that is the one stop counted here. The program stopped on its last line, with the error that the promise expected. Testoor counts the promise as true, and the test as one that ran to its end. An error that a test expects is a result like any other.

## The choices of the design

Testoor does not count a claim that the run did not reach as a claim that failed. Nothing is known of it, so it is counted under its own verdict, and not as a failure or as a success. The test that stopped is named, and the run ends with the number 1, but the claim is not called false.

Testoor does not count a claim that only a person can judge as true while no person has judged it, or as false. It waits, and the record says so in each run, until a run is given a person's verdict on it.

Testoor does not add the five counts into one score, or into a share of the claims. A run of 99 claims kept and one claim not reached is not a run of 99 per cent: it is a run in which one claim is not known.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Its stored verdicts are records of runs whose right verdicts a person decided once, and which each new build of Testoor, each new version of its program, must write again exactly. Among them are a claim that was true, a claim whose result was different, a claim inside a condition that the run did not enter, a test that stops before its end, and a test that never ends. A test of Testoor's core, the main part of its program, checks the mark that a test prints for a claim that a person judges. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

Two words are quick to learn, and a team reads "3 passed, 1 failed" at once. Five verdicts ask each reader to learn five words, and the summary of a run is a line of five numbers.

And a test that a tool reports as failed is a problem that every reader of the report sees. A Testoor run whose only claims that were not true could not be judged, or wait for a person, ends with the number 0. A program that reads only that number does not see them.

## What is built, what is designed

Testoor gives each claim of a run one of five verdicts, and counts each verdict separately, for each test and for the whole run; the run of this chapter shows all five.

A gate is the check that a change to a program must pass before it is kept (chapter 2). Softanza's library has one. Its last stage, the stage of evidence, runs the program's tests on the program as the change would leave it, and reads these counts. A claim whose result was different, or a test that did not run to its end, makes it refuse the change. A claim not reached, or one that could not be judged, makes it refuse a change proposed at a lower level of trust, such as a change proposed by an AI agent (chapter 3), when the change touches a value that the program's authors marked as risky. Part X shows this gate at work.

In Haro, the language itself is designed to hold that gate: its tenth principle, one of the principles that Haro is designed on, asks for one gate over every change of a program (chapter 2). Naming, for a claim that could not be judged, the line of the test that kept it from being checked is the next thing to build in Testoor.

## Try it yourself

Copy `verdicts/finished_narrated.haro` into a folder of its own, `unjudged`. In the copy, correct the claim on the largest price, and remove the line that begins with `ThenPerceived`. Run the folder, and read the number at the end.

Should a claim that could not be judged make that number 1? Testoor's answer has two parts. A run alone does not; the gate of Softanza's library refuses such a claim in a change proposed at a lower level of trust, on a value marked as risky. Decide whether you would answer in the same way, and why, before you read Part X.

The next chapter takes the verdict that needs a decision from you: a claim whose result was different, and the choice between the program and the test.
