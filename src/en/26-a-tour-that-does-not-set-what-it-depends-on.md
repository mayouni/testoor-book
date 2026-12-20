---
id: a-tour-that-does-not-set-what-it-depends-on
part: 5
number: 26
title: A tour that does not set what it depends on
subject: a test that reaches the time or chance and sets neither
says: "When a tour runs a function that can make two runs differ and does not set what that function depends on, the time or the seed, Testoor lists the tour, the functions and what it did not set: a test of a program that imitates two dice thrown at random and reads the time, and that sets neither, is listed twice, and the same test with a seed and a clock moved by steps is not listed."
stage:
  built: "Testoor reads, in the record of a run of a copy with its probes, the functions that each tour ran, and the clock and the seed that the tour set, and lists each tour that reached a function that can vary by chance or by the clock without setting the seed or the clock (testoor varies --logbook); a tour that reaches a file, a person's input, another program or code loaded while running is always listed; every run of this chapter"
  designed: "in Testoor, a model's reply, set by the test as the seed is, and a tour that reaches a model without setting its reply listed in the same way (the plan for Testoor on Haro, phase 8)"
  next: "a line of Testoor's own for each of the other things that can vary, a file, a person's input, another program, code loaded while running, so that a tour can set them and leave the list"
status: draft
---

This chapter is about a test that reaches the time or chance and sets neither. I show how Testoor, this book's testing framework, finds such a test from what Haro, the programming language of Softanza, the platform of this book's programs, knows about each function, from what the test's run reached, and from what the test set. A test, a small program that checks the results of another, reaches a function when its run calls it; a test that reaches the dice of chapter 24 without writing down their seed, the starting number of their random choices, or the clock of chapter 23 without setting it, can pass today and fail tomorrow, and nothing in it says so.

## What is usually done

Teams find a test that depends on the time or on chance when it fails, and they mark it flaky, a test that sometimes passes and sometimes fails with no change to the program. Some keep a list of flaky tests and run them separately, or run each test several times before trusting it: Google, the company of the search engine, wrote in 2016, on its blog about testing, that almost 16 per cent of its tests showed some flakiness. The list is made from failures, after they happen.

## The principle of this chapter

**When a tour runs a function that can make two runs differ and does not set what that function depends on, the time or the seed, Testoor lists the tour, the functions and what it did not set: a test of a program that imitates two dice thrown at random and reads the time, and that sets neither, is listed twice, and the same test with a seed and a clock moved by steps is not listed.**

::: figure ch26-unset
A tour that reaches the time and chance without setting them is listed; the same tour with a seed and a stepped clock is not.
:::

## Before the first command

This chapter works in the folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as that chapter shows. It uses the program of the folder `dice`, which throws two dice and writes the throw with the time (chapter 22), and Testoor's clock file in the folder `testoor`, a file of Haro whose `Seed()` sets the seed (chapter 24) and whose `ClockTo()` sets the clock (chapter 23). Type each command after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## Two tests that both pass

The program has four functions: `Die()` throws one die, `Throw()` throws two and adds them, `Stamp()` writes a throw with the time in milliseconds, thousandths of a second, read from `ClockNow()`, and `Turn()` throws and writes, giving a line such as `throw 7 at 1000 ms`.

```file dice/dice.haro 6-20
```
 Save two tests of it in its folder. `load` brings in the code of another file; `Scenario` opens a step, and `Then` makes a claim: its text, the result that the program gives, and the result expected. Testoor calls a test a tour while it runs it.

```save dice/turn_narrated.haro
load "dice.haro"
load "../first-test/narrated.haro"

Scenario("One turn")
tTurn = Turn()
Then("the turn begins with the word throw", Left(tTurn, 5), "throw")
```

```save dice/turn_set_narrated.haro
load "dice.haro"
load "../first-test/narrated.haro"

Scenario("One turn, with the seed and the clock set")
Seed(7)
ClockTo(:stepped, [ 1000, 250 ])
Then("the turn is the same at every run", Turn(), "throw 7 at 1000 ms")
```

`Left(tTurn, 5)` gives the first five letters of the text. The first test claims something that is true whatever the dice and the time: it reaches chance and the clock, and sets neither. The second sets the seed to 7, and a clock that starts at 1000 milliseconds and moves by 250 at each step, and claims the exact line; that the throw is 7 too is no rule, only the first throw of this program from the seed 7 (chapter 24). Run both: `testoor walk dice` runs every test of the folder, and `--prose` asks for Testoor's account of the run as text for a person. In what Testoor prints, `(… s)` is a time in seconds, and `…` alone on a line stands for lines left out.

```run
> testoor walk dice --prose
KEPT        dice/turn_narrated.haro  1 stops: 1 kept  (… s)
KEPT        dice/turn_set_narrated.haro  1 stops: 1 kept  (… s)
…
exit 0
```

`KEPT`, on the line of a test, says that it ran to its end with each of its claims true; `1 stops` counts its steps, which Testoor calls stops, and `exit 0` is the number that Testoor gives at its end when no claim had another result (chapter 16). Both pass. A list of failures has nothing to say about either. Is one of them a test to worry about?

## What each tour reached

To know what each tour ran, Testoor watches a run of a copy of the folder with a probe in each function, a call that writes the function's name the first time it runs (chapter 19). `testoor probe dice` places the probes; `--into dice-probed` makes the copy, and `--out` names the file of its graph, Testoor's record of its functions and of their calls, which chapter 18 draws.

```run err
> testoor probe dice --into dice-probed --out dice-probed.graph.json
testoor probe: dice copied into dice-probed, 3 file(s)
testoor probe: 3 file(s), 4 function(s) and method(s) probed; the record holds 4 node(s), complete
```

Four functions, the program's own: the clock file lies outside the folder `dice`, so it is neither copied nor probed.

Then run the tests of the copy, and write Testoor's record of the run into a file. `--graph` gives the run the graph, `--ladder` gives each function a grade, the subject of Part VI, and `--json` asks for the record in JSON, a format of text for data (chapter 16). The sign `>` near the end of the command sends what Testoor prints into the file named after it, so the screen shows nothing.

```run
> testoor walk dice-probed --graph dice-probed.graph.json --ladder --json > dice-probed.run.json
```

## The tours that set nothing

`testoor varies`, given the program and the record of the run with `--logbook`, puts three things together: what Haro's checker, the part of Haro that reads a program without running it, marks in each function, the calls of the graph that lead to it (chapter 22), and, for each tour, the functions that it ran and what it set. `--out` writes its record to a file, and it prints a line for each tour, for a person.

```run err
> testoor varies dice/dice.haro --logbook dice-probed.run.json --out dice.varies.json
testoor varies: dice-probed/turn_narrated.haro reached chance: 3 function(s); the clock: 2 function(s); NOT CONTROLLED: chance (it set no seed); the clock (it set no clock)
testoor varies: dice-probed/turn_set_narrated.haro reached chance: 3 function(s); the clock: 2 function(s)
testoor varies: 5 of 17 functions can make two runs differ (3 by chance, 3 by the clock); …
```

Read it line by line.

| The line | What it says |
|---|---|
| `turn_narrated.haro reached chance: 3 function(s); the clock: 2 function(s)` | among the program's own functions, the first tour ran three that can vary by chance, `Die`, which chooses at random, and `Throw` and `Turn`, which call it, directly or through `Throw`, and two that can vary by the clock, `Stamp` and `Turn`; it also ran the clock file's `ClockNow()`, which `Stamp` calls and which was not probed |
| `NOT CONTROLLED: chance (it set no seed); the clock (it set no clock)` | and it set neither: it is listed twice, and the record that `varies` wrote holds two entries for it, one for chance and one for the clock |
| `turn_set_narrated.haro reached chance: 3 …; the clock: 2 …` | the second tour reached the same functions, and the line ends there: it set the seed and the clock, so it is not listed |
| `5 of 17 functions can make two runs differ …` | the count of chapter 22, for the program and the clock file that it loads, thirteen of the seventeen functions being the clock file's; `Turn` varies both by chance and by the clock, so the counts by kind add up to more than 5 |

Both tests passed. The first passed with a claim that holds whatever the dice and the time; any claim that it makes on the throw or the time, now or later, depends on what it did not set. Testoor lists it before it fails. An AI agent asked to write tests for a program can write many such tests in an hour, each one passing; the list names every one that rests on what it did not set.

## How Testoor knows what a tour set

The clock file prints a line for each thing that a test sets: `[testoor seed 7]` for `Seed(7)` (chapter 24) and `[testoor clock stepped]` for `ClockTo(:stepped, …)` (chapter 23). Testoor reads those lines in the run, and keeps them as what the tour controls. In the record that `varies` wrote, the two tours read:

| The tour | What it controls | What it reached and did not control |
|---|---|---|
| `turn_narrated.haro` | no clock, no seed | chance: `Die`, `Throw`, `Turn`; the clock: `Stamp`, `Turn` |
| `turn_set_narrated.haro` | the clock, stepped; the seed | nothing |

A test that sets the clock and the seed it depends on is a test whose run can be repeated: the same run, and the same evidence, on the same system, whenever it is asked for.

## The choices of the design

Testoor does not wait for a test to fail before naming what it depends on. The first test above has passed at every run so far; Testoor lists it from what it reached and what it set, not from what it did.

Testoor does not count a test as setting something for which Testoor has no line. Testoor's record holds a line for the seed and a line for the clock, which a test prints to say what it set. A tour that reaches a file, what a person types, another program or code loaded while running is always listed, with the reason that nothing it prints sets them.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. A test of Testoor's core, the main part of its program, checks the list: "a tour that reaches the clock and sets none is named; a seed it set controls chance". All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document that describes its records, records the same list for a small program of four functions and three tests in that library, on 2 December 2026 (version 3, section 6.19): the test of two dice that set no seed and no clock was named for both, and the same test with a seed and a stepped clock for neither.

## Where the usual way is better

A list of tests that failed is made from what happened, in any language, with no checker and no probes. Testoor's list needs a program whose functions Haro's checker can read, and a second run, of a copy with its probes. And it names a test that can vary, which is not a test that will fail: a team that reads the list still decides which of its tests to change.

## What is built, what is designed

Testoor's list is built, and the runs above make it: Testoor reads, in the record of a run of a copy with its probes, the functions that each tour ran, and the clock and the seed that the tour set. It lists each tour that reached a function that can vary by chance or by the clock without setting the seed or the clock, with `testoor varies --logbook`; a tour that reaches a file, what a person types, another program or code loaded while running is always listed. The runs of this chapter show it.

Designed means that a document describes a thing before its code is written. A model's reply, the text that an AI model gives back to a program, set by the test as the seed is, is designed, and a tour that reaches a model without setting its reply will be listed in the same way: the eighth step of the plan for Testoor on Haro, a document of Softanza's library.

A line of Testoor's own for each of the other things that can vary, a file, what a person types, another program and code loaded while running, so that a tour can set them and leave the list, is the next thing to build.

## Try it yourself

Change `turn_narrated.haro` so that it sets the seed and not the clock. Before you run anything, write the line that `testoor varies` will print for it. Probe a new copy, with `--into dice-probed-2` and `--out dice-probed-2.graph.json`, run it, and compare.

Then a question for you. The first test claims only that the turn begins with the word `throw`, which is true whatever the dice and the time. Is it a test to change, then, or a test to keep as it is? Write down what would have to be true of its claim for the list to matter, and what would not.

The next part grades the evidence that a test gives.
