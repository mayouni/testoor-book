---
id: would-the-tours-find-a-mistake
part: 7
number: 31
title: Would the tours find a mistake?
subject: a mistake put into a copy of the program on purpose, to test the tests
says: "Testoor puts a mistake into a copy of the program on purpose, by changing one result at a time, and runs the tours again; a tour that still passes would not have found that mistake."
stage:
  built: "testoor mutants chooses, among the functions that few tours ran, those that most other functions call, and writes into a copy a call around each of their results that gives another value of the same kind when its number is switched on; testoor mutate runs again the tours that ran each function, once for each mistake, and lists each mistake that no tour found (Testoor's protocol, version 3, section 6.11); every run of this chapter"
  designed: "for Testoor on Haro, the near misses of a language declared in Haro: sentences one change away from the language's right sentences, each judged by the language's court (the plan for Testoor on Haro, phase 3)"
  next: "the record of a mutation read beside the grades of a walk, in Testoor's report: a function whose mistake no tour found, named beside its grade 2 (Testoor's protocol, version 3, section 6.11)"
status: draft
---

This chapter is about testing the tests. A test that passes shows something only if it would fail on a wrong program, and nothing in a passing test says whether it would. Testoor, this book's testing framework, calls one run of a test a tour, and a claim is a result that a test says the program must give; a tour's verdict is `kept` when each of its claims held, `diverged` when a claim's result was different, and `unreached` when the run stopped before a claim (chapter 13). I show how Testoor makes a wrong program on purpose: it changes one result of one function, in a copy of the program, and runs again the tours that ran that function. A tour whose verdict does not change would not have found that mistake. Then I show a test whose one example gives the same result with the mistake and without it.

## What is usually done

The check is called mutation testing. A tool changes the program in a small way, each change being called a mutant, runs the tests on each mutant, and reports the mutants that every test passed: these are said to survive. PIT, for programs written in Java, Stryker, for JavaScript, and mutmut, for Python, are such tools. Since they run the tests once for each mutant, teams that use them often keep them for the code where a mistake would cost most.

## The principle of this chapter

**Testoor puts a mistake into a copy of the program on purpose, by changing one result at a time, and runs the tours again; a tour that still passes would not have found that mistake.**

::: figure ch31-mutant
Testoor puts a mistake into a copy of the program and runs the tours; a tour that still passes would not have found that mistake.
:::

## Before the first command

You work in the folder that chapter 9 prepares, Haro's folder `spike` with this book's examples; Haro is Softanza's programming language, and Softanza the platform of this book's programs. Testoor is the program that chapter 9 builds from Softanza's library, the collection of ready-made code that holds Testoor's own code. This chapter uses the folder `shop`: four functions on a list of prices, `Total()`, `Largest()`, `Average()` and `Receipt()`, with a test of `Average()` and a test of `Largest()` (chapters 18 and 19). Open a command window in the working folder and type each command after the sign `>`, without the sign. Under each run, the page gives its day and the commit it used, a commit being one saved state of Haro's files.

## Which tour ran which function

Testoor puts its mistakes in functions that the tours ran, so it first learns which ran. As in chapter 19, it makes a copy of the folder with a probe in each function, a call that notes the function the first time it runs: `--into` names the copy, `shop-mutated`, and `--out` the file of its graph, Testoor's record of which function calls which, each function a node of the graph (chapter 18). In what Testoor prints, `…` stands for what the page leaves out.

```run err
> testoor probe shop --into shop-mutated --out shop-mutated.graph.json
testoor probe: shop copied into shop-mutated, 3 file(s)
testoor probe: 3 file(s), 4 function(s) and method(s) probed; the record holds 4 node(s), complete
```

`complete` says that the graph holds every call of the program. Then run the copy's tests with `testoor walk`, which runs every test of a folder, a run that Testoor calls a walk. `--graph` gives the walk the graph, so its record notes, for each function, the tours that ran it; `--ladder` adds each function's grade, a number from 0 to 5 that says how strong the evidence about it is (chapter 27), which this chapter's exercise uses; `--json` asks for the record as data, and `>` sends it into the file named after it.

```run
> testoor walk shop-mutated --graph shop-mutated.graph.json --ladder --json > shop-mutated.run.json
```

## One mistake in each function

`testoor mutants` reads the record of the walk and the graph, and chooses the functions to put a mistake in: it keeps the functions that one to three tours ran, puts first the ones that most other functions call, and stops at twenty. A wrong result in a function that many others call reaches the most functions, and few tours would see it. `--root` names the folder that the graph's file names start from; `--into` names the copy that receives the mistakes, here the probe's copy itself, so that the walk's tours, which run in it, meet them; and `--out` names the plan, Testoor's list of the mistakes it wrote.

```run err
> testoor mutants shop-mutated.run.json --graph shop-mutated.graph.json --root shop-mutated --into shop-mutated --out shop.plan.json
testoor mutants: 3 function(s) the tours ran under at most 3 tour(s) each; 3 mutant(s) in 3 function(s), …; written into shop-mutated
```

The tours ran three functions, so three mutants: `Receipt()`, which no tour ran, has none. Read the copy's program, with its probes and its mistakes.

```file shop-mutated/prices.haro
```

`TestoorProbeHit(1)` is the probe of chapter 19. `TestoorMutant("1", nT)` wraps what `Total()` returns: it gives the result unchanged, unless the run is told to switch on mistake number 1, which `testoor mutate` does through an environment variable, `TESTOOR_MUTANT`, a named value that a program passes to the programs it starts. Then it gives another value of the same kind: for a number `x`, the number `1 - x`; for `true`, `false`; for a text, an empty text, or `~` when it was empty; for a list, an empty list, or `[0]` when it was empty. An object it leaves unchanged, and Testoor calls such a mistake inert. A function with several `return`s gets a mistake at each, up to four. Every mistake stands in the copy at once, switched off, and each run switches on one.

## The tours, run against each mistake

`testoor mutate` reads the plan and runs each tour once with no mistake switched on, to know its verdict; then, for each mistake, it runs the tours that ran its function, until one of them changes its verdict. A mistake that a tour found is killed; a mistake that no tour found survives.

```run err
> testoor mutate shop.plan.json --out shop.mutation.json
testoor mutate: baseline 1/2 shop-mutated/average_narrated.haro: steady (… s)
testoor mutate: baseline 2/2 shop-mutated/largest_narrated.haro: steady (… s)
testoor mutate: mutant 1/3 Total line 9: killed by shop-mutated/average_narrated.haro (1 walk(s), … s)
testoor mutate: mutant 2/3 Largest line 20: killed by shop-mutated/largest_narrated.haro (1 walk(s), … s)
testoor mutate: mutant 3/3 Average line 24: killed by shop-mutated/average_narrated.haro (1 walk(s), … s)
testoor mutate: 3 mutant(s): 3 killed, 0 survived, 0 inert, 0 unreached, 0 unjudged; 2 of 2 tour(s) steady
```

| The part | What it says |
|---|---|
| `baseline 1/2 …: steady` | with no mistake switched on, the tour gave the verdict that the walk's record holds, so a change of verdict comes from the mistake |
| `mutant 1/3 Total line 9: killed by …average_narrated.haro` | with the mistake of line 9 switched on, the test of `Average()` changed its verdict: it found the mistake |
| `1 walk(s)` | Testoor ran one tour, once, to judge that mistake |
| `3 killed, 0 survived` | every mistake was found by a tour |
| `0 inert, 0 unreached, 0 unjudged` | no mistake of a kind that Testoor leaves unchanged; none on a line that no run reached, a mistake's state and not a tour's verdict; none without a steady tour to judge it |

A verdict changes when a claim's result is different, or when the run stops before a claim. With the mistake in `Total()` switched on, `Total([4, 10, 7])` gives `1 - 21`, which is -20, and `Average()` divides it by 3: -20 divided by 3 has no exact decimal, a division that Haro refuses, so the run stopped before its claim, and the tour went from `kept` to `unreached`. The record, `shop.mutation.json`, keeps both verdicts. The test of `Average()` found two mistakes: the one in `Average()`, and the one in `Total()`, which `Average()` calls. Here is that test, as the copy holds it.

```file shop-mutated/average_narrated.haro
```

## An example that misses a mistake

Now another test of `Average()`: one claim, on the two prices 0 and 1. Save it in place of the test of `Average()` of the folder `shop`; the copy `shop-mutated` keeps the first one.

```save shop/average_narrated.haro
load "prices.haro"
load "../first-test/narrated.haro"

Scenario("The average of two prices")
Then("the average of 0 and 1 is 0.5", Average([0, 1]), 0.5)
```

The claim is true: the average of 0 and 1 is 0.5. Run the same four commands on a second copy, `shop-thin`.

```run err
> testoor probe shop --into shop-thin --out shop-thin.graph.json
testoor probe: shop copied into shop-thin, 3 file(s)
…
```

```run
> testoor walk shop-thin --graph shop-thin.graph.json --ladder --json > shop-thin.run.json
```

```run err
> testoor mutants shop-thin.run.json --graph shop-thin.graph.json --root shop-thin --into shop-thin --out thin.plan.json
testoor mutants: 3 function(s) …; written into shop-thin
```

```run err
> testoor mutate thin.plan.json --out thin.mutation.json
…
testoor mutate: mutant 1/3 Total line 9: killed by shop-thin/average_narrated.haro (1 walk(s), … s)
testoor mutate: mutant 2/3 Largest line 20: killed by shop-thin/largest_narrated.haro (1 walk(s), … s)
testoor mutate: mutant 3/3 Average line 24: survived (1 walk(s), … s)
testoor mutate: 3 mutant(s): 2 killed, 1 survived, 0 inert, 0 unreached, 0 unjudged; 2 of 2 tour(s) steady
```

The mistake in `Average()` survived. With it switched on, `Average([0, 1])` gives `1 - 0.5`, which is 0.5 again: for this one list, the right result and Testoor's wrong one are the same number, and the test passes on both. Another mistake in `Average()`, such as giving the total, 1, would fail this test; the survivor says only that this one example gives the same number with Testoor's mistake and without it. The mistake in `Total()` did not survive: on `[0, 1]`, the wrong `Total()` gives `1 - 1`, which is 0, and the average becomes 0. Testoor writes each survivor in its record, `thin.mutation.json`, as a finding: a warning that names the function, its file and its line (Testoor's protocol, the document that describes its records, version 3, section 6.11).

## The choices of the design

Testoor does not rewrite a person's own folder. `testoor mutants` refuses to write into a folder kept under git, a tool that keeps the saved states of a folder's files, unless `testoor probe --into` made it, as here: every file of such a copy was written by Testoor.

Testoor does not judge a mistake with a tour that gives another verdict even with no mistake switched on: its change of verdict would say nothing of the mistake, and Testoor uses it to judge none.

## The tests behind this chapter

Testoor keeps earlier runs, each with the output a person checked as right, and must give that output again each time its tests run; one is a program of five functions with mistakes put in it, walked on Haro, whose plan, copy and record of mutants are kept that way. All 195 tests of Testoor's core, the main part of its program, passed on 3 December 2026, at commit 756f13669 of Softanza's library. On the library itself, on 29 November 2026, Testoor put 49 mistakes in 40 functions that many functions call and few tours ran, some functions having more than one `return`: 39 were found, 2 survived, 1 was inert, and 7 stood on lines that no run reached, in functions that ran by another path; a test written for the two survivors found them the same day (Testoor's protocol, version 3, section 6.11).

## Where the usual way is better

PIT, Stryker and mutmut change more than a result: they turn a comparison around, move a bound by one, or remove a line, and Stryker can switch its mutants on inside one running program. Testoor changes only what a function returns, and starts the program again for each run of a tour.

## What is built, what is designed

`testoor mutants` and `testoor mutate`, both run above, are built: the first chooses functions and writes a mistake around each of their results that it can wrap, in a copy; the second runs again the tours that ran each function, once for each mistake, and lists each mistake that no tour found.

A thing is designed when a document describes it before its code is written. For Testoor on Haro, the near misses of a language declared in Haro (chapter 4) are designed: sentences one change away from the language's right sentences, each made from the language's declaration, the text that names the language's words and rules, and judged by its court, the program that accepts or refuses its sentences. The plan for Testoor on Haro describes them as its third step.

What comes next is the record of a mutation read beside the grades of a walk, in Testoor's report: a function whose mistake no tour found, named beside its grade 2, the grade of a function that a tour ran with its claims true (chapter 27).

## Try it yourself

Add to the test of `Average()` in `shop` a second claim, `Then("the average of 4, 10 and 7 is 7", Average([4, 10, 7]), 7)`, and run the four commands again, into a copy `shop-thin-2`, with `shop-thin-2.graph.json`, `shop-thin-2.run.json`, `thin2.plan.json` and `thin2.mutation.json`. Is the mistake in `Average()` found now?

Then the next thing to build, by hand: open `thin.mutation.json`, find its finding for `Average`, run `testoor report shop-thin.run.json --graph shop-thin.graph.json` (chapter 27), and write the line that the report could print beside the grade of `Average()`.

The next chapter checks a program with no expected result written at all.
