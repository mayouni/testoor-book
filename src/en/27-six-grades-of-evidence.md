---
id: six-grades-of-evidence
part: 6
number: 27
title: Six grades of evidence
subject: the grades that Testoor gives to evidence
says: "The grades are numbered from zero to five: at zero Testoor has listed a function, at one a tour ran it, at two a tour whose claims were true ran it, at three a claim was true for many inputs, at four it was true for every input inside a limit, and at five it is proved for all inputs; ordinary tours give the three lowest grades, and a team can require a higher one for the code where a mistake would cost most."
stage:
  built: "Testoor gives each function of a run of a probed copy grade 0, 1 or 2 (testoor walk --ladder, testoor report), and a claim over many inputs grade 3 or 4 (testoor property, testoor exhaust); a floor of a run can ask for a grade over the functions that a change reaches (Testoor's protocol, version 3, section 5.2); every run of this chapter"
  designed: "grade 5, a proof that a checker gives, kept by Testoor with the exact bytes of the code it proves (the plan of Testoor's grades, its fifth step)"
  next: "testoor walk taking the grade of testoor property and testoor exhaust into its list of grades, beside the functions that the claim is about"
status: draft
---

This chapter is about the grades that Testoor, this book's testing framework, gives to evidence. A grade is a number from 0 to 5 that says how strong the evidence about a function is. Evidence is what the tests show about a program: a test that ran a function shows that the function ran, and a test whose claim was true shows that the function gave the right result for the input that the test gave it, a claim being a result that a test says the program must give. The two are not the same evidence, and a gate, the check that a change must pass before it is kept (chapter 2), needs to know which it has. Testoor calls one run of a test a tour. I show the six grades, from a function that no test ran to a claim proved for every input, and the runs that give grades 1 to 4.

## What is usually done

Teams of programmers sum up their evidence with two figures: the tests passed or failed, and a share of coverage, the share of the program's lines that the tests ran (chapter 19). A change is kept when the tests pass and the share stays above a figure that the team chose. Some teams also check certain functions with many generated inputs, using tools of property-based testing such as Hypothesis, for programs written in the programming language Python, and a few prove certain functions with tools such as Dafny, a language in which a program is written with the proof of what it does. Each of these is reported apart, in its own tool.

## The principle of this chapter

**The grades are numbered from zero to five: at zero Testoor has listed a function, at one a tour ran it, at two a tour whose claims were true ran it, at three a claim was true for many inputs, at four it was true for every input inside a limit, and at five it is proved for all inputs; ordinary tours give the three lowest grades, and a team can require a higher one for the code where a mistake would cost most.**

::: figure ch27-ladder
Six grades of evidence, from 0, a function only listed, to 5, a claim proved for all inputs.
:::

## Before the first command

The working folder is the one that chapter 9 prepares: Haro's folder `spike` with this book's examples, Haro being the programming language of Softanza, the platform of this book's programs. This chapter uses three of its folders. `shop` holds a program of four functions on a list of prices, `Total()`, `Largest()`, `Average()` and `Receipt()`, with a test of `Average()` and a test of `Largest()` (chapters 18 and 19). `first-test` holds the introduction's program. `testoor` holds two files of Haro that Testoor gives to a test: the clock file of chapter 23, and the input file, which this chapter uses and chapter 28 reads line by line. Open a command window in the working folder and type each command after the sign `>`, without the sign; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## The three lowest grades

Save a third test of the program, of `Receipt()`, with a claim whose expected result is wrong on purpose: the total of 4, 10 and 6 is 20, not 21. If you saved a test of `Receipt()` in chapter 19's exercise, this one takes its place, under the same name. `load` brings in the code of another file; `Scenario` opens one part of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected.

```save shop/receipt_narrated.haro
load "prices.haro"
load "../first-test/narrated.haro"

Scenario("A receipt of three prices")
Then("the receipt of 4, 10 and 6 is total 21, largest 10", Receipt([4, 10, 6]), "total 21, largest 10")
```

To know which functions each test ran, Testoor runs a copy of the folder with a probe in each function, a call that notes the function the first time it runs (chapter 19). `testoor probe` makes the copy and places the probes; `--into` names the copy, `shop-graded`, and `--out` the file of its graph, Testoor's record of which function calls which (chapter 18).

```run err
> testoor probe shop --into shop-graded --out shop-graded.graph.json
testoor probe: shop copied into shop-graded, 4 file(s)
testoor probe: 4 file(s), 4 function(s) and method(s) probed; the record holds 4 node(s), complete
```

The graph lists each function as a node, and `complete` says that it holds every call of the program (chapter 18).

Now run the tests of the copy with `testoor walk`, which runs every test of a folder; Testoor calls such a run a walk. `--graph` gives the walk the graph, `--ladder` asks for the grades, and `--prose` for Testoor's account of the run as text for a person. In what Testoor prints, `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

```run
> testoor walk shop-graded --graph shop-graded.graph.json --ladder --prose
KEPT        shop-graded/average_narrated.haro  1 stops: 1 kept  (… s)
KEPT        shop-graded/largest_narrated.haro  1 stops: 1 kept  (… s)
DIVERGED    shop-graded/receipt_narrated.haro  1 stops: 0 kept, 1 diverged  seed …  (… s)
…
  ladder: 3 exemplified, 1 observed, 0 named, of 4 owned
…
exit 1
```

| The part | What it says |
|---|---|
| `KEPT` | every claim of the tour was true |
| `DIVERGED` | a claim's result was different from the result expected (chapter 13) |
| `1 stops: 1 kept` | the tour has one step, the part that `Scenario` opens, and its one claim was true, `kept` |
| `seed …` | the starting number of the tour's random choices, which changes from run to run when neither the test nor `--seed` sets one (chapter 24) |
| `ladder: … of 4 owned` | the grades of the four functions that the graph lists |
| `exit 1` | the exit code, 1 because a claim's result was different (chapter 16) |

To read the grade of each function, ask `testoor report`, which writes Testoor's report for a person from the record of a run. Write the record into a file first: `--json` asks for it as data (chapter 16), and `>` near the end of the command sends what Testoor prints into the file named after it.

```run
> testoor walk shop-graded --graph shop-graded.graph.json --ladder --json > shop-graded.run.json
```

```run
> testoor report shop-graded.run.json --graph shop-graded.graph.json
# Evidence report: shop-graded
…
| grade | what it says | functions |
|---|---|---:|
| exemplified | a tour that kept its claims and finished ran it | 3 |
| observed | a tour ran it; none that ran it kept its claims and finished | 1 |
| named | no tour ran it | 0 |
…
```

Read the three grades from the bottom.

| Grade | Its name | What it says, here |
|---|---|---|
| 0 | `named` | the graph lists the function, and no tour ran it; none of the four, today |
| 1 | `observed` | a tour ran it, and every tour that ran it had a claim whose result was different, or stopped early: `Receipt()`, run only by the test whose claim was wrong |
| 2 | `exemplified` | a tour that ran to its end with its claims true ran it: `Total()`, `Largest()` and `Average()` |

`Receipt()` ran. Grade 1 says only that: the one tour that ran it made a claim that was not true. `Total()` stands at grade 2: `Average()` calls `Total()`, so the test of `Average()` ran it, and that test's claim was true, for the one list that it gave. These are the grades that ordinary tests give.

## Grades 3 and 4

A claim over many inputs gives more: a claim that was true for many lists of a kind, or for every one. Chapter 28 writes such a claim and chapter 29 tries every input inside a limit; here is the grade that they give. Save, in a new folder `grades` of the working folder, a test that claims, for a list of 0s and 1s that Testoor gives it, that its total is the number of its 1s. `TestoorInput("xs")` reads the list, from Testoor's input file, `testoor/testoor_input.haro`.

```save grades/total_property.haro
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

Read it line by line. `vPrices` is the list that Testoor gave. `nCount` starts at 0, and the loop goes through the list, from its first item to its last, `nLen` being the number of its items; at each item equal to 1, it adds one to `nCount`. `Then` claims that `Total()`, the program's function, gives the same number as that count. The test loads the introduction's program, whose `Total()` is the same function as the one in `shop`, copied.

`testoor property` runs the test once for each list that it takes from a domain, the kind of input written after `--domain`: here, the lists of 0 to 10 items, each item a whole number from 0 to 1. `--tries 100` asks it to take 100 of them. It makes them from a seed, a starting number, 5 unless `--seed` names another, so the same command takes the same lists again (chapter 24).

```run err
> testoor property grades/total_property.haro --domain "xs list 0..10 of int 0..1" --tries 100
{"testoor":"property",…"tried":100,"of":2047,"exhaustive":false,"held":true},"grade":"generalised","runs":100}
testoor property: total_property held on 100 inputs, seed 5: grade 3, generalised (…)
```

There are 2,047 such lists, `"of":2047`: one with no item, 2 with one item, 4 with two, and so on, the count doubling at each length up to 1,024 lists of ten items. `held` is the record's word for a claim that was true: it was true on the 100 lists tried, grade 3, which Testoor's record calls `generalised`. Now ask for lists of 0 to 3 items only.

```run err
> testoor property grades/total_property.haro --domain "xs list 0..3 of int 0..1"
{"testoor":"property",…"tried":15,"of":15,"exhaustive":true,"held":true},"grade":"exhausted","runs":15}
testoor property: total_property held on 15 of 15 inputs, every value of the domain: grade 4, exhausted inside the bound (…)
```

Fifteen lists, 1 + 2 + 4 + 8, fewer than the 100 that Testoor takes when `--tries` is not given, so it tried each: grade 4, `exhausted`. The claim is true for every list of up to three items of 0 or 1, the limit that Testoor's line calls the bound, and Testoor says no more than that.

## The six, side by side

| Grade | Its name in Testoor's record | What gives it |
|---|---|---|
| 0 | `named` | the graph lists the function |
| 1 | `observed` | a tour ran the function |
| 2 | `exemplified` | a tour whose claims were true ran it, for its inputs |
| 3 | `generalised` | a claim was true on many inputs of a domain, taken from a seed |
| 4 | `exhausted` | a claim was true on every input of a domain, inside its limit |
| 5 | `proved` | a checker, a program that reads another without running it, proved the claim for every input (chapter 30) |

A team does not need grade 4 everywhere. A gate can ask for a grade over the functions that a change reaches, which Testoor finds on the graph (chapter 21). The manifest, the file that tells `testoor run` what to run (chapter 16), can carry a floor, the lowest grade it accepts, written `"floor":{"min_grade":"exhausted","over":"impact"}`, beside the record of the functions that the change reaches; a run in which one of those functions stands below the floor fails (Testoor's protocol, the document that describes its records, `base/testoor/TESTOOR_PROTOCOL_3.md` in Softanza's library, section 5.2). A team asks for grade 4 where a mistake would cost most, such as the computing of a price, and accepts grade 2 elsewhere.

A floor reads the grades that the run's own tours give. A tour gives grades 3 and 4 when its test tries many inputs inside its own run, as a test that loads Softanza's library does (chapter 28). `testoor property`, which runs the test once for each input, writes its grade in its own record, which a floor does not read. So in a run, the tests of this chapter reach grade 2 at most; a gate that asks for grade 4 of them reads the record of `testoor property` itself.

## The choices of the design

Testoor gives no single figure for the whole program. A share of lines run puts `Receipt()`, which ran under a wrong claim, and `Total()`, run by a test whose claim was true, in the same count. Testoor gives each function its grade, and a person reads which ones stand low.

A grade says no more than its evidence. Grade 4 covers every input inside the limit; a list of four items is outside it, and the grade says nothing of it.

## The tests behind this chapter

Testoor's own tests check what this chapter says of it. Among the earlier runs that Testoor keeps with the output a person once checked as right, and must print again exactly each time its tests run, are runs whose grades go from `named` to `exhausted`. The tests of Testoor's core, the main part of its program, include "a property walked one run per input: every list of up to three items of 0 or 1, fifteen of them, is grade 4". All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code, kept in a repository of its own.

## Where the usual way is better

Two figures, tests passed and a share of lines, are read in a second, and most teams' tools give them. Six grades for each function are a list to read. And a team that uses Hypothesis or Dafny has the evidence of grades 3 and 5 already; it is reported apart, where Testoor puts all six in one record.

## What is built, what is designed

The runs above used what is built: grades 0, 1 and 2 for each function of a walk of a probed copy, with `testoor walk --ladder` and `testoor report`; grades 3 and 4 for a claim over many inputs, with `testoor property`, and, for the interruptions of chapter 25, with `testoor exhaust` (chapter 29); and a floor of a run, which asks for a grade over the functions that a change reaches.

Designed means that a document describes a thing before its code is written. Grade 5 is designed: a proof that a checker gives, kept by Testoor with the exact bytes of the code that it proves, so that, once the code changes, the proof no longer counts. The plan of Testoor's grades, `base/testoor/TESTOOR_EVIDENCE_LADDER.md` in Softanza's library, describes it as its fifth step. Chapter 30 shows what Haro's checker proves today.

Next comes `testoor walk` taking the grade of `testoor property` and `testoor exhaust` into its list of grades, beside the functions that the claim is about.

## Try it yourself

Change the claim of `shop/receipt_narrated.haro` to the right total, 20, probe a new copy, with `--into shop-graded-2` and `--out shop-graded-2.graph.json`, and walk it again. Which grade does `Receipt()` stand on now, and why?

Then a question for you: in the walk of `shop-graded`, `Total()` stands at grade 2, from the test of `Average()`; in the record of `testoor property`, a claim about the same function, copied in the folder `first-test`, earns grade 4 for lists of up to three 0s and 1s, and that record grades the claim without naming the function. If both were in one list of grades, which should it give for `Total()`, and what would each tell a person who reads it?

The next chapter writes a claim for every input of one kind.
