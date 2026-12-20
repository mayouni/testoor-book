---
id: a-clock-that-the-test-sets
part: 5
number: 23
title: A clock that the test sets
subject: the time that a test gives a program
says: "A program asks the computer for the time; a test can supply the time itself, hold it still or move it forward by steps, and the program then reads the same time at every run."
stage:
  built: "Testoor's clock file, a file of Haro that a program and its tests load: a test holds the clock still, moves it by steps or gives it back to Haro's clock, and each choice prints a line that Testoor reads (base/testoor/testoor_clock.haro); in Softanza's library, the same functions also hold still the library's own clock of dates and times; every run of this chapter"
  designed: "in Testoor, a model's reply written in the test as the clock is (the plan for Testoor on Haro, phase 8)"
  next: "what a test set, kept in Testoor's record of every run, where Testoor keeps it today in a run made with the program's graph (chapter 26)"
status: draft
---

This chapter is about the time that a test gives a program. I show how a test written in Haro, the programming language of Softanza, the platform of this book's programs, holds the time still or moves it by steps, with the clock file of Testoor, this book's testing framework, so that every run of the test reads the same time. A test, a small program that checks the results of another, runs that program again at each of its own runs: when the program reads the time, its result changes from run to run, and a claim about it, the statement of what the result must be, is true at one run and different at the next.

## What is usually done

Programmers who test a program that reads the time replace the clock in the test. In Java, a programming language, the program is written to ask an object of the class `Clock` for the time, and a test gives it `Clock.fixed(…)`, a clock that always gives one time. In Python, teams use a library that a test loads, such as freezegun, which makes Python's functions of date and time give the time that the test chose. In each, the test sets the clock, and the program reads the clock that the test set.

## The principle of this chapter

**A program asks the computer for the time; a test can supply the time itself, hold it still or move it forward by steps, and the program then reads the same time at every run.**

::: figure ch23-clock
The test supplies the time that the program reads, held still or moved by steps, so every run reads the same time.
:::

## Before the first command

Work in the folder that chapter 9 prepares, Haro's folder `spike` with this book's examples copied into it, with Haro and Testoor installed as that chapter shows: this is the working folder. It holds the program of the folder `dice`, which chapter 22 reads, and Testoor's clock file, `testoor_clock.haro` in the folder `testoor`, a file of Haro whose functions a test calls to set the time and the random choices that a program reads; you save the tests of this chapter in a new folder of the working folder, `clock`. Type each command after the sign `>`, without the sign, in a command window opened in the working folder. The note under each run gives its day and the commit, one saved state of Haro's files, that it used.

## Where the program reads the time

The program of the folder `dice` throws two dice, and `Stamp()` writes a throw as a line of text with the time: `Stamp(7)` gives `throw 7 at` a number of milliseconds, thousandths of a second. It reads that number from `ClockNow()`, a function of Testoor's clock file, which is this.

```file testoor/testoor_clock.haro 129-134
```

`func` begins the function and `end` closes it. `$tTestoorClockMode` is a value that the whole program shares, a global, written with `$`: the clock's mode, which a test sets. `if` asks whether the mode is `"live"`, the mode in which no test has set the clock: then `ClockNow()` gives Haro's `Clock()`, which counts the time since the program started, in units of its own; `ClocksPerSecond()` says how many of them make a second, so `Clock() * 1000 / ClocksPerSecond()` is that time in milliseconds. Otherwise `ClockNow()` gives the time that the test set, `$nTestoorClockMs`.

So a program that reads its time from `ClockNow()` reads Haro's clock, until a test says otherwise. A program that called Haro's `Clock()` itself would read Haro's clock whatever the test said: a test can set the clock that a program asks, and not Haro's. The clock file has three clocks, then: live, Haro's own; frozen, held still at one time; and stepped, moved only by the test. The next sections set the other two.

## A claim about the time

Save a test of `Stamp()` in the folder `clock`. `load` brings in the code of another file: the program, and `narrated.haro`, the file of the functions that write a test, from the folder `first-test`; `..` means the folder that holds this one. `Scenario` opens a step of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected.

```save clock/stamp_narrated.haro
load "../dice/dice.haro"
load "../first-test/narrated.haro"

Scenario("A throw of 7, stamped")
Then("it is stamped at 1000 ms", Stamp(7), "throw 7 at 1000 ms")
```

Will its claim be true? Run it. `testoor walk clock` runs every test of the folder; `--prose` asks for Testoor's account of the run as text for a person, and `--values` for the two results of a claim that did not hold (chapter 14). In what Testoor prints, `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

```run
> testoor walk clock --prose --values
DIVERGED    clock/stamp_narrated.haro  1 stops: 0 kept, 1 diverged  seed …  (… s)
    diverged  A throw of 7, stamped  (… s)
        diverged  it is stamped at 1000 ms
            expected: throw 7 at 1000 ms
            got:      throw 7 at … ms
…
exit 1
```

`DIVERGED` says that a claim had another result than the one expected; around it, `1 stops` counts the steps of the test, which Testoor calls stops, `seed …` is a number that Testoor chooses at random for each run, which chapter 24 explains, and `exit 1` is the number that Testoor gives at its end, 1 when a claim had another result (chapter 16). The test expected 1000 ms; the program read Haro's clock, which counts the time since the program started, a number that the test cannot know before the run.

## A clock held still

Now the test sets the clock. `ClockTo(:frozen, 1000)` holds it still at 1000 milliseconds: every call of `ClockNow()` then gives 1000. `:frozen` is a name written with a colon, which Haro reads as the text `"frozen"`. Save the test again, with a second claim, a moment later.

```save clock/stamp_narrated.haro
load "../dice/dice.haro"
load "../first-test/narrated.haro"

Scenario("A throw of 7, stamped on a frozen clock")
ClockTo(:frozen, 1000)
Then("it is stamped at 1000 ms", Stamp(7), "throw 7 at 1000 ms")
Then("and again at 1000 ms", Stamp(7), "throw 7 at 1000 ms")
```

```run
> testoor walk clock --prose
KEPT        clock/stamp_narrated.haro  1 stops: 2 kept  (… s)
…
exit 0
```

`KEPT`, on the line of a test, says that it ran to its end with each of its claims true. Both claims held: the clock did not move between them. Run it again, as many times as you like: the same two results.

## A clock moved by steps

A program that measures a duration needs a clock that moves. `ClockTo(:stepped, [ 1000, 250 ])` starts a clock at 1000 milliseconds that moves only when the test moves it; `[ 1000, 250 ]` is a list of two numbers, the start and the step: `ClockTick()` moves it by one step of 250 milliseconds, and `ClockAdvance(750)` by 750. Save a second test.

```save clock/steps_narrated.haro
load "../dice/dice.haro"
load "../first-test/narrated.haro"

Scenario("Three throws on a clock moved by steps")
ClockTo(:stepped, [ 1000, 250 ])
Then("the first is stamped at the start", Stamp(7), "throw 7 at 1000 ms")
ClockTick()
Then("the second one step later", Stamp(9), "throw 9 at 1250 ms")
ClockAdvance(750)
Then("the third 750 ms after that", Stamp(5), "throw 5 at 2000 ms")
```

```run
> testoor walk clock --prose
KEPT        clock/stamp_narrated.haro  1 stops: 2 kept  (… s)
KEPT        clock/steps_narrated.haro  1 stops: 3 kept  (… s)
…
exit 0
```

Three times, each the one that the test chose. Only the test moves the clock: between `ClockTick()` and `ClockAdvance()`, the time did not move, however long the program took.

## What Testoor records

When a test sets the clock, the clock file prints a line for Testoor. Run the second test alone with `haro`, the program that runs a file written in Haro, and read what it prints.

```run
> haro clock/steps_narrated.haro
SCENARIO: Three throws on a clock moved by steps
[testoor clock stepped]
  THEN  the first is stamped at the start  [PASS]
  THEN  the second one step later  [PASS]
  THEN  the third 750 ms after that  [PASS]
```

`[testoor clock stepped]` is the line that `ClockTo()` prints, and `[PASS]` is what the test prints after a claim that was true. Testoor reads the line `[testoor clock stepped]` as what the test controls, and keeps it in its record of the run, the account that it writes of each run, when the run is made with the program's graph, the record of which function calls which (chapter 18): chapter 26 uses it to see which tests set the clock.

## The choices of the design

A test does not change the computer's clock. The computer's clock serves every program running on it; a test that moved it would move them all. The clock file is the program's own clock, and a test sets it for its own run.

In a test that steps the clock, the clock does not move by itself. A stepped clock moves only at `ClockTick()`, at `ClockAdvance()`, and at a jump that the test writes before the run (chapter 25): a test that measures a duration measures the steps that it made, and not how fast the computer was that day.

## The tests behind this chapter

What this chapter says of the clock file is checked by its own test in Softanza's library, the collection of ready-made code that holds Testoor's code, `base/test/testoor/testoor_clock_face_narrated.haro`: a stepped clock moves only when it is moved, a frozen clock gives one time at every call, and a live one reads Haro's clock again. Its 25 claims were all true on 2 December 2026, at commit cf49a1eca, judged by Testoor. Testoor's core, the main part of its program, keeps the clock of a test written with the library itself, and its tests check the same behaviour there, among them "a clock that is not stepped refuses to tick, to advance, and to be skewed"; all 188 passed at commit b707d1d8e.

## Where the usual way is better

Java's `Clock` is part of Java's own library, and freezegun is installed with one command for a program written in Python. Testoor's clock file is one more file to load, and a program must read its time from `ClockNow()` for a test to set it: a program written before it, which calls `Clock()` itself, is changed first.

## What is built, what is designed

The clock file is built, and the runs above use it: a file of Haro that a program and its tests load. A test holds the clock still, moves it by steps or gives it back to Haro's clock, and each choice prints a line that Testoor reads. In Softanza's library, the same functions also hold still the clock from which the library's functions of dates and times read the time. The runs of this chapter show the clock file at work.

Designed means that a document describes a thing before its code is written. A model's reply, the text that an AI model gives back to a program, written in the test as the clock is, is designed: the eighth step of the plan for Testoor on Haro, a document of Softanza's library.

What a test set, kept in Testoor's record of every run, where Testoor keeps it today only in a run made with the program's graph (chapter 26), is the next thing to build.

## Try it yourself

Run `testoor walk clock --json`, and look in the record of `steps_narrated.haro` for the clock that it set. Then run the folder as chapter 26 does, on a copy with its probes, calls that note each function that runs (chapter 19), and with its graph, and look again; `--json` asks for the record as data (chapter 16). What differs between the two records, and what does the section above say is the next thing to build?

Then write a function `Opening()` in a file of your own, which loads the clock file and says `"open"` from 9 in the morning to 6 in the evening and `"closed"` otherwise. A frozen clock gives the number that the test chose; here, count it from midnight, 3,600,000 milliseconds to the hour. What should `Opening()` say at 6 in the evening exactly, 64,800,000 milliseconds? Decide, write the claim, and run it.

The next chapter sets the random choices of a program, as this one set its time.
