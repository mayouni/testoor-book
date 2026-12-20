---
id: true-for-every-input-inside-a-limit
part: 6
number: 29
title: True for every input inside a limit
subject: a claim tried on every input inside a limit
says: "When each item is one of two values, there are only fifteen lists of up to three items: one empty list, two of one item, four of two and eight of three; Testoor tries all fifteen, and a claim that is true for each of them is true for every input inside that limit; it does the same for every pair of steps at which two interruptions can happen."
stage:
  built: "testoor property tries every value of a domain no larger than the inputs it is asked for, and gives grade 4 when the claim held on each; testoor exhaust runs a test once for every schedule of its interruptions up to a depth, and gives grade 4 when every run kept its claims; every run of this chapter"
  designed: "in Haro, a whole language declared in Haro tried inside a limit, every sentence up to a length, made from its declaration (the plan for Testoor on Haro, phase 3)"
  next: "testoor walk taking the grades of testoor property and testoor exhaust into its list of grades, beside the functions that each claim is about"
status: draft
---

This chapter is about a claim tried on every input inside a limit. An interruption is the moment a second program, which a run started to do part of its work, stops without warning (chapter 25). I show how Testoor, this book's testing framework, tries all fifteen lists of up to three items of 0 or 1, and all thirty-six pairs of steps at which two interruptions of a run can happen, and what it can say then: not "true for many inputs", but "true for every input inside this limit". The programs and their tests are written in Haro, the programming language of Softanza, the platform of this book's programs.

## What is usually done

Teams that must be sure of a small piece of a program check every case of it: a function of two choices, each yes or no, has four cases, and a test can list them all. Tools that do this for programs of many steps are called model checkers: TLA+ and its checker, TLC, used at Amazon among others, try every order in which the steps of a design can happen, up to a size that a person sets. Tools of property-based testing such as Hypothesis, for the language Python, draw their inputs at random.

## The principle of this chapter

**When each item is one of two values, there are only fifteen lists of up to three items: one empty list, two of one item, four of two and eight of three; Testoor tries all fifteen, and a claim that is true for each of them is true for every input inside that limit; it does the same for every pair of steps at which two interruptions can happen.**

::: figure ch29-every
With two values for each item, there are fifteen lists of up to three items, and Testoor tries all fifteen.
:::

## Before the first command

The runs of this chapter happen in the working folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as that chapter shows. They use three of its folders: `first-test`, the introduction's program; `testoor`, which holds Testoor's input file, `testoor_input.haro`, which a test uses to read its input (chapter 28), and Testoor's clock file (chapter 23); and `worker`, a program that collects a price at each step from a worker, a second program that gives one price at each step, and starts the worker again when Testoor's clock says that it stopped (chapter 25). Each command goes after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## Fifteen lists

Count the lists of up to three items, each item 0 or 1. There is one list of no item, `[]`; two of one item, `[0]` and `[1]`; four of two, from `[0, 0]` to `[1, 1]`; and eight of three. One, two, four and eight: fifteen. Those fifteen lists are a domain, the kind of input written after `--domain`. When a domain holds no more values than Testoor is asked to try, 100 unless `--tries` names another number, it tries every one, in order.

Save, in a new folder `every` of the working folder, a test that claims of every such list that its largest is one of its items, on the introduction's `Largest()`. `load` brings in the code of another file; `TestoorInput("xs")` reads the list that Testoor gives the run; the loop sets `bIn` to `true` when an item is the largest. `Scenario` opens one part of the test, and `Then` makes the claim.

```save every/largest_property.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"
load "../testoor/testoor_input.haro"

vPrices = TestoorInput("xs")
nLargest = Largest(vPrices)
bIn = false
nLen = Len(vPrices)
for nI = 1 to nLen
    if vPrices[nI] = nLargest
        bIn = true
    end
end
Scenario("The largest of a list of 0s and 1s")
Then("it is one of the items of the list", bIn, true)
```

`testoor property` runs the test once for each list of the domain: lists of 0 to 3 items, each a whole number from 0 to 1. In what Testoor prints, `…` stands for what the page leaves out.

```run err
> testoor property every/largest_property.haro --domain "xs list 0..3 of int 0..1"
{"testoor":"property",…"tried":1,"of":15,"exhaustive":false,"held":false,"counterexample":{"xs":[]},"shrinks":0},"found":{"xs":[]},"grade":null,"runs":1}
testoor property: largest_property did not hold: counterexample {"xs":[]}, the run's state unreached, after 0 shrink(s) from {"xs":[]}, the input 1 of those tried (…)
exit: 1
```

The first list in order is the empty one, and the claim did not hold on it: `the run's state unreached` says that the program stopped before the claim was reached. Testoor tries no more lists after the first that fails, so `"tried":1`; the empty list has no simpler list to shrink to, so `"shrinks":0`; a claim that did not hold earns no grade, `"grade":null`; and the exit code is 1 (chapter 16). It is the mistake of chapter 15, the introduction's `Largest()` reading the first price of a list that has none, found because the empty list is one of the fifteen.

Now a claim that holds on the empty list too: the total of a list of 0s and 1s is the number of its 1s. Save it beside the first.

```save every/total_property.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"
load "../testoor/testoor_input.haro"

vPrices = TestoorInput("xs")
nCount = 0
nLen = Len(vPrices)
for nI = 1 to nLen
    if vPrices[nI] = 1
        nCount = nCount + 1
    end
end
Scenario("The total of a list of 0s and 1s")
Then("it is the number of its 1s", Total(vPrices), nCount)
```

```run err
> testoor property every/total_property.haro --domain "xs list 0..3 of int 0..1"
{"testoor":"property",…"tried":15,"of":15,"exhaustive":true,"held":true},"grade":"exhausted","runs":15}
testoor property: total_property held on 15 of 15 inputs, every value of the domain: grade 4, exhausted inside the bound (…)
```

| The part | What it says |
|---|---|
| `"tried":15,"of":15` | 15 lists tried, of 15 in the domain |
| `"exhaustive":true` | every list of the domain was tried |
| `"grade":"exhausted"` | grade 4: the claim is true for every input inside the limit, which Testoor's line calls the bound (chapter 27) |

The grade covers the limit and nothing beyond it: a list of four items, or a list with a 2 in it, is outside, and the grade says nothing of them.

## Every pair of steps

Chapter 25 wrote an interruption at a step that the test chose. A test can also write it without a step, and let the step be chosen: then Testoor can try every step. Save a test of the worker program in which the worker stops twice, at steps that the test does not name, over six steps. The test's file is named for a race, a mistake that shows only when two events fall in a certain order or at the same moment.

```save worker/race_property.haro
load "collect.haro"
load "../first-test/narrated.haro"

Scenario("Six steps, and the worker stops twice")
Seed(5)
ClockTo(:stepped, [ 0, 1000 ])
Weather(:child_killed, [ "worker" ])
Weather(:child_killed, [ "worker" ])
vDone = Collect(6)
Then("the worker is started again once for each stop", vDone[2], 2)
```

Read it line by line. `ClockTo(:stepped, [ 0, 1000 ])` starts Testoor's clock at 0, moving by 1000 milliseconds at each tick, one step of the clock (chapter 23). `Weather(:child_killed, [ "worker" ])` writes one interruption: the clock is to report that the program called `"worker"` stopped, at a step that the test leaves open; chapter 25 wrote it with a step, `[ "worker", 3 ]`. Written twice, it is two stops. `Collect(6)` runs six steps and gives two numbers, and `vDone[2]` is the second: the number of times that it started the worker again. The claim is that it started the worker again once for each stop. `Seed(5)` gives the starting number from which a step is chosen when the test does not set it (chapter 24): run alone, the test takes both steps from the seed 5, and runs the same way each time.

`testoor exhaust` runs the test once for each schedule, each choice of the two steps, and the schedule sets them: `--picks 2` says that two steps are chosen, and `--depth 6` that each is one of the steps 1 to 6; 6 is the largest depth that it takes. That makes 6 times 6, thirty-six schedules, from `[1, 1]` to `[6, 6]`. Testoor gives each run its schedule in an environment variable, `TESTOOR_SCHEDULE`, a named value that a program passes to the programs it starts, and the clock file reads it. Testoor prints its progress, then its record, then a line for a person.

```run err
> testoor exhaust worker/race_property.haro --picks 2 --depth 6
…
{"testoor":"exhaustion",…"of":36,"tried":36,"kept":30,"grade":null,"first_counterexample":[1,1],"counterexamples":[{"schedule":[1,1],…},{"schedule":[2,2],…},{"schedule":[3,3],…},{"schedule":[4,4],…},{"schedule":[5,5],…},{"schedule":[6,6],…}]}
testoor exhaust: 30 of 36 schedule(s) kept: refuted; the first counterexample is in the record
exit: 1
```

Thirty schedules were kept and six were not: `[1, 1]`, `[2, 2]` and so on, each time the two stops fall at the same step. `testoor exhaust` says that a schedule was kept where `testoor property` says that a claim held on an input: each means that every claim of the run was true. `exit: 1` is the exit code that `testoor exhaust` gives when a schedule was not kept, as a run gives when a claim was not true (chapter 16). Read the program of the folder `worker` again (chapter 25); a function, `Worker()`, stands there for the second program.

```file worker/collect.haro 11-23
```

At each step, `ClockTick()` gives back the list of interruptions due at that step, `vFired`. When the list holds any, the program counts one start, `nRestarts + 1`, however many stopped. Two stops at one step are counted as one. A test that wrote its two steps itself finds the mistake only if it chose the same step twice: with steps 2 and 4, each stop falls at its own step and is counted, and the claim is true. Trying every pair finds all six that fail.

## The program corrected

The correction counts one start for each interruption that the step gave back: `Len(vFired)`, the number of items in the list. Save it as a second program, and a test of it.

```save worker/collect_each.haro
# The program of the folder worker, corrected: it starts the worker again once for each interruption that a step gives
# back, so two that fall at one step are two starts.

load "../testoor/testoor_clock.haro"

func Worker(nStep)
    return nStep * 2
end

func Collect(nSteps)
    vPrices = []
    nRestarts = 0
    for nI = 1 to nSteps
        vFired = ClockTick()
        if Len(vFired) > 0
            nRestarts = nRestarts + Len(vFired)
        else
            vPrices + Worker(nI)
        end
    end
    return [ Len(vPrices), nRestarts ]
end
```

```save worker/race_each_property.haro
load "collect_each.haro"
load "../first-test/narrated.haro"

Scenario("Six steps, and the worker stops twice")
Seed(5)
ClockTo(:stepped, [ 0, 1000 ])
Weather(:child_killed, [ "worker" ])
Weather(:child_killed, [ "worker" ])
vDone = Collect(6)
Then("the worker is started again once for each stop", vDone[2], 2)
```

```run err
> testoor exhaust worker/race_each_property.haro --picks 2 --depth 6
…
testoor exhaust: 36 of 36 schedule(s) kept: grade 4, exhausted inside the bound
exit: 0
```

All thirty-six: grade 4. For every pair of steps from 1 to 6, the worker is started again once for each stop.

## The choices of the design

Testoor does not sample a domain that can be tried whole. When the domain holds no more values than Testoor is asked to try, it tries every one, and, when the claim held on each, says so, `"exhaustive":true`; a draw at random could miss the empty list, the one that failed above.

A limit covers no more than what is tried. `testoor exhaust` refuses a limit of more than 4,096 schedules, and a depth above 6, rather than try some of the schedules: a grade 4 that rests on a part of the schedules would say more than its evidence.

## The tests behind this chapter

Testoor's own tests check what this chapter says of it. Two tests of Testoor's core, the main part of its program, check the two commands: "a property walked one run per input: every list of up to three items of 0 or 1, fifteen of them, is grade 4", and "exhausted when every schedule is walked and kept; else the first counterexample, the smallest". All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. A test that loads Softanza's library holds a mistake written on purpose, two stops at one step counted as one; on 29 November 2026, at commit 69474e187 of Softanza's library, it gave 30 of 36 schedules kept, and its correction 36 of 36 (Testoor's protocol, the document that describes its records, version 3, section 6.17).

## Where the usual way is better

A model checker such as TLC explores designs far larger than 36 schedules, noting each state of the design that it has already visited, so that it visits none twice; Testoor runs the test once for each schedule and refuses a limit past 4,096 schedules. And a test that lists its cases by hand reads as a table that a person checks quickly, where Testoor's fifteen lists are made by its core.

## What is built, what is designed

Two commands, both used above, are built. `testoor property` tries every value of a domain no larger than the inputs it is asked for, and gives grade 4 when the claim held on each; `testoor exhaust` runs a test once for every schedule of its interruptions up to a depth, and gives grade 4 when every run kept its claims.

Designed means that a document describes a thing before its code is written. For a language declared in Haro (chapter 4), a claim tried on every sentence up to a length, each sentence made from the language's declaration, is designed; Testoor's plan for its work on Haro describes it as its third step.

To build next: `testoor walk` taking the grades of these two commands into its list of grades, beside the functions that each claim is about.

## Try it yourself

Change the domain of `every/total_property.haro` to lists of up to four items, `"xs list 0..4 of int 0..1"`. How many lists are there, before you run it? Run it and compare with `"of"`.

Then a question for you: `testoor exhaust` with `--depth 6` tried the steps 1 to 6 of a program of six steps. What would a stop at step 7 mean for that program, and should a test try it? `testoor exhaust` takes a depth of 1 to 6, so answer this one by reading the program.

The next chapter asks what Haro's checker proves without running the program at all.
