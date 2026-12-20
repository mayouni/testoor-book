---
id: interruptions-of-a-run
part: 5
number: 25
title: Interruptions of a run, written in the test before it runs
subject: an interruption that a test writes before its run
says: "A program often starts a second program to do part of its work, and that second program can stop without warning; a test can say in advance that it stops at the third step, and Testoor's clock tells the program so at that step in every run; a test can also say that the clock jumps forward."
stage:
  built: "Testoor's clock file gives a test written in Haro the function Weather(), which writes an interruption before the run, a second program that stops at a step or a clock that jumps forward, and ClockTick(), which gives it back to the program at its step, once; Testoor keeps each interruption in its record of the run (base/testoor/testoor_clock.haro); in Softanza's library, a function, WeatherKill, written to stop a real second program through the library's supervisor of programs; every run of this chapter"
  designed: "in Testoor, a model's reply written in the test before the run, as an interruption is (the plan for Testoor on Haro, phase 8)"
  next: "the step chosen from the seed the same on every system, as Testoor's core chooses it for the library, where the clock file chooses it with Haro's Random()"
status: draft
---

This chapter is about an interruption that a test writes before its run. I show how a test written in Haro, the programming language of Softanza, the platform of this book's programs, ties to one step of a clock the moment when a second program stops, or when the clock jumps forward, with the clock file of Testoor, this book's testing framework. A program that gives part of its work to a second program must do something when that one stops, and a test, a small program that checks the results of another, must meet that moment at the same step at every run, or a failure that it finds cannot be repeated.

## What is usually done

Teams that build programs made of many programs working together test what happens when one of them stops by stopping it, on purpose. Chaos Monkey, a program that Netflix, a company that streams films, published, stops programs at random while all of them run together, at moments that it chooses; with Toxiproxy, a program placed between two programs, a test cuts or slows what passes between them while it runs. With Chaos Monkey, a run that failed is repeated only when the same interruption happens to come again.

## The principle of this chapter

**A program often starts a second program to do part of its work, and that second program can stop without warning; a test can say in advance that it stops at the third step, and Testoor's clock tells the program so at that step in every run; a test can also say that the clock jumps forward.**

::: figure ch25-interruption
A test writes before the run that a second program stops at the third step; Testoor's clock tells the program so at that step in every run.
:::

## Before the first command

The commands run in the folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as that chapter shows. They use the folder `worker`, with a program that collects prices from a second program, Testoor's clock file in the folder `testoor`, the program of the folder `dice` (chapter 22), and the folder `first-test`, whose file `narrated.haro` holds the functions that write a test. Type each command after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## A program and its worker

The program of the folder `worker` collects one price at each step from a second program, its worker, and starts the worker again when it stops. To keep the example small, a function stands for the worker.

```file worker/collect.haro
```

`Worker(nStep)` gives the price of a step, twice the step's number. `Collect(nSteps)` runs the steps: `for` repeats the lines up to its `end` once for each step, and at each step the program asks for one tick, with `ClockTick()`. A tick is one step of the clock of Testoor's clock file, `testoor_clock.haro`, a file of Haro whose clock the test controls; the clock tells the program, at its tick, that its worker stopped, and the program does what it does then. The clock gives back the interruptions that the test tied to that tick, as a list, and `Len()` counts them. When one falls due, the program counts one start of the worker again, and collects nothing at that step; the function that stands for the worker needs no real start, so counting it is all the program does; otherwise it collects the worker's price, with `vPrices + Worker(nI)`, which adds it to the list. `Collect()` gives two numbers: how many prices it collected, and how many times it started the worker again.

Over five steps, with the worker stopping once, how many prices does the program collect?

## An interruption, written before the run

Save a test that writes the interruption first. `load` brings in the code of another file; `Scenario` opens one part of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected.

```save worker/collect_narrated.haro
load "collect.haro"
load "../first-test/narrated.haro"

Scenario("Five steps, and the worker stops at the third")
ClockTo(:stepped, [ 0, 1000 ])
Weather(:child_killed, [ "worker", 3 ])
vDone = Collect(5)
Then("four prices are collected", vDone[1], 4)
Then("the worker is started again once", vDone[2], 1)
```

`ClockTo(:stepped, [ 0, 1000 ])` starts a clock that moves only by ticks, from 0 milliseconds and by 1000 at each tick (chapter 23). `Weather(:child_killed, [ "worker", 3 ])` writes the interruption: at the third tick, the clock is to report that the program called `"worker"` stopped. Testoor's code calls an interruption weather, and a second program a child. `vDone[1]` is the first number of the list that `Collect()` gives, and `vDone[2]` the second.

Run the test with `haro`, the program that runs a file written in Haro.

```run
> haro worker/collect_narrated.haro
SCENARIO: Five steps, and the worker stops at the third
[testoor clock stepped]
[testoor weather child_killed@3]
[testoor weather fired child_killed@3]
  THEN  four prices are collected  [PASS]
  THEN  the worker is started again once  [PASS]
```

Read it line by line.

| The line | What it says |
|---|---|
| `[testoor clock stepped]` | the clock is set to move by ticks |
| `[testoor weather child_killed@3]` | the interruption is written: at tick 3, the clock will report that the worker stopped |
| `[testoor weather fired child_killed@3]` | at tick 3, the clock gave it to the program, once; `fired` says that it came |
| the two `THEN` lines | four prices, and one start of the worker again: both claims true |

Run it again, and again: the interruption falls at the third tick each time, because the test wrote it there.

## What Testoor records

`testoor walk worker` runs every test of the folder with Testoor, and `--json` asks for Testoor's record of the run in JSON, a format of text for data (chapter 16). In what Testoor prints, `…` stands for the parts of the line left out.

```run
> testoor walk worker --json
…"file":"worker/collect_narrated.haro",…"weather":["child_killed@3"],…
```

`"weather":["child_killed@3"]` is the interruption of this test, kept beside its claims. A person who reads the record knows what the run met, and when.

## A clock that jumps forward

A program can also meet a clock that jumps: the computer's clock is set forward by an hour, or a pause of the computer lasts a minute, and a program that waits for a moment, or measures a duration, then acts too early. `Weather(:skew, [ 60000 ])`, a skew being Testoor's word for such a jump, makes the stepped clock jump forward by 60,000 milliseconds, one minute, at once. Save a test of the program of the folder `dice`, whose `Stamp()` writes a throw with the time (chapter 22).

```save worker/skew_narrated.haro
load "../dice/dice.haro"
load "../first-test/narrated.haro"

Scenario("A throw after the clock jumped a minute")
ClockTo(:stepped, [ 1000, 250 ])
Weather(:skew, [ 60000 ])
Then("it is stamped a minute after the start", Stamp(7), "throw 7 at 61000 ms")
```

Run the folder with Testoor. `--prose` asks for Testoor's account of the run as text for a person; `(… s)` is a time in seconds, and `…` alone on a line stands for lines left out.

```run
> testoor walk worker --prose
KEPT        worker/collect_narrated.haro  1 stops: 2 kept  (… s)
KEPT        worker/skew_narrated.haro  1 stops: 1 kept  (… s)
…
exit 0
```

`KEPT`, on the line of a test, says that it ran to its end with each of its claims true; `1 stops` is Testoor's count of the steps of a test, which it calls stops, and has nothing to do with a worker that stopped. The clock started at 1000 milliseconds and jumped by 60,000; it moves by 250 only at a tick, and this test makes none, so the throw is stamped at 61,000, at every run.

## The choices of the design

Testoor does not interrupt a run at a moment that it chooses while the program runs. An interruption that comes when it comes makes a failure that cannot be repeated. A test writes each interruption before the program runs, with the step where it falls, or with a seed (chapter 24) from which the clock file chooses that step when the test writes it, and the record keeps it.

An interruption does not fall twice. The clock gives each interruption back once, at its tick; a program that asks again at the next tick is told nothing more.

## The tests behind this chapter

What this chapter says of interruptions is checked by the test of the clock file in Softanza's library, the collection of ready-made code that holds Testoor's code, `base/test/testoor/testoor_clock_face_narrated.haro`: an interruption falls due at its tick, once, and a jump moves the stepped clock at once. Its 25 claims were all true on 2 December 2026, at commit cf49a1eca, judged by Testoor. Testoor's core, the main part of its program, checks the same for the library's clock: "weather falls due once, at its tick, and the guard's table of ticks holds", a guard being what Softanza's library calls one of its own tests; all 188 of its tests passed at commit b707d1d8e.

## Where the usual way is better

A tool that stops programs at random finds interruptions that nobody thought to write: the step that no test named. Testoor's interruptions are the ones that a person wrote; a team that writes none tests none. And in this chapter a function stands for the worker: the clock file tells the program that the worker stopped, and the program must ask the clock at each step to learn of it.

## What is built, what is designed

What the runs above use is built: Testoor's clock file gives a test written in Haro the function `Weather()`, which writes an interruption before the run: a second program that stops at a step, or a clock that jumps forward. `ClockTick()` gives it to the program at its step, once, and Testoor keeps each interruption in its record of the run. Softanza's library also holds a function, `WeatherKill`, written to stop a real second program through the library's supervisor of programs, its part that starts other programs and starts them again. The runs of this chapter show the clock file at work.

Designed means that a document describes a thing before its code is written. A model's reply, the text that an AI model gives back to a program, written in the test before the run as an interruption is, is designed: the eighth step of the plan for Testoor on Haro, a document of Softanza's library.

When a test writes an interruption with no step, the clock file chooses the step with Haro's `Random()`, from the seed that the test set: the same seed gives the same step on the same system. A step chosen from the seed the same on every system, as Testoor's core chooses it for the library, is the next thing to build.

## Try it yourself

Write a second interruption into `collect_narrated.haro`, the worker stopping again at the fifth tick, and change the claims to what you expect. Run it. Then write both interruptions at the same tick, the third: how many times does the program start the worker again, and is that what a program should do when told twice at once that its worker stopped?

The next chapter asks Testoor which tests reach a function that can make two runs differ, and set nothing.
