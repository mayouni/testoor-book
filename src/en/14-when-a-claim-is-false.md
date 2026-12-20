---
id: when-a-claim-is-false
part: 3
number: 14
title: When a claim is false
subject: a claim whose result was different
says: "When the program gives another result than the one that a claim expects, Testoor shows the two results side by side, and you decide which of the two is wrong, the program or the test."
stage:
  built: "Testoor shows, under a claim whose result was different, the result expected and the result that the program gave, as the test printed them, when the run asks for them with --values; every run of this chapter; in Softanza's library, a gate whose stage of evidence refuses a change while a claim has a different result"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "the two results of an expected result written in the code, shown in the same way"
status: draft
---

This chapter is about a claim whose result was different. A claim is a statement of the result that a program must give; here the program gave one result, and the claim expected another. One of the two is wrong, the program or the test that makes the claim, and no testing tool can say which. I show how Testoor, this book's testing framework, shows you the two results, and how to decide, on a change that a colleague made to the program of the introduction. The program and its test are written in Haro, the programming language of Softanza, the platform that this book's programs are built with.

## What is usually done

When a check of a test fails, most testing tools print the result expected and the result that the program gave. JUnit, a testing tool for programs written in the programming language Java, prints them as "expected" and "but was"; pytest, for programs written in the language Python, prints the two values of the comparison that failed.

The programmer then decides, and what matters is the next step. When the result that the program gave looks reasonable, a quick correction is to copy it into the test, as the new result expected, and run again: the test passes. Some tools do this for many tests in one command. Jest, a testing tool for programs written in the language JavaScript, stores the results of a run, called snapshots, and replaces them with new ones when it is asked to. A test corrected in that way checks only that the program keeps giving what it gives.

## The principle of this chapter

**When the program gives another result than the one that a claim expects, Testoor shows the two results side by side, and you decide which of the two is wrong, the program or the test.**

::: figure ch14-two-results
When a claim is false, Testoor shows the two results side by side, and a person decides which of the two is wrong.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, where Haro keeps its examples, with this book's examples copied into it. Among them are the folder `first-test`, with the introduction's program and its test, and the folder `changed`, used below. Haro and Testoor must be on your computer (chapter 9). Open a command window in the working folder, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's files that it used: a commit is one saved state of a collection of files.

## A colleague's change

The program of the introduction has two functions, named pieces of code: `Total()` gives the total of a list of prices, and `Largest()` the largest price. `Largest()` begins with the first price of the list, so on an empty list, which has no first price, the program stops with an error. A colleague changed `Largest()` so that it does not. Here is the changed program, in the folder `changed`.

```file changed/prices.haro
```

Read it line by line. `#` begins a note that the computer ignores. `func` begins a function, and the `end` under it closes it; `return` ends the function and gives its result. `Len()` gives the number of prices in a list, and `vPrices[nI]` is the price at position `nI`. `for nI = 1 to nLen` repeats the lines up to its `end` once for each position, from 1 to the number of prices. The first letter of each name says what it holds: `n` a number, `v` a list.

Now `Largest()`. It starts from 0, `nMax = 0`, and looks at each price in turn. `>` asks whether a price is larger than the largest found so far, and when it is, the price becomes the largest. An empty list gives 0, and the program no longer stops there.

Save a test of the change beside it, in the same folder. `load` brings in the code of another file: here the changed program, `prices.haro`, and `narrated.haro`, the file of the functions that write a test, from the folder `first-test`; `..` means the folder that holds this one. `Scenario` opens a step of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected. A price cut is a change of price below zero: a price that drops by 4 has changed by -4. And the first claim's expected result, 21, is typed wrong on purpose, as a mistake of typing would be.

```save changed/prices_narrated.haro
load "prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 21", Total([4, 10, 6]), 21)
Then("their largest is 10", Largest([4, 10, 6]), 10)

Scenario("Three price cuts")
Then("the largest of -4, -10 and -6 is -4", Largest([-4, -10, -6]), -4)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
```

## What the test prints

First run the test alone, with `haro`, the program that runs a file written in Haro.

```run
> haro changed/prices_narrated.haro
SCENARIO: Three prices
  THEN  their total is 21  [FAIL]
    expected: 21
    got:      20
  THEN  their largest is 10  [PASS]
SCENARIO: Three price cuts
  THEN  the largest of -4, -10 and -6 is -4  [FAIL]
    expected: -4
    got:      0
SCENARIO: No price at all
  THEN  its largest is 0  [PASS]
```

`[PASS]` follows a claim that was true, and `[FAIL]` a claim that was not. Under each claim that was not true, `Then()` printed two lines: the result expected, after `expected:`, and the result that the program gave, after `got:`. Chapter 9 shows `narrated.haro`, where `Then()` is written. This book says that such a claim is false, or that its result was different; the test prints `[FAIL]`, and Testoor's record, below, says `diverged`.

## The two results, under the claim

Now run the same folder with Testoor. `testoor walk changed` runs every test of the folder `changed`, and `--prose` asks for the record, Testoor's account of the run, as text for a person. `--values` is an option, a word that begins with `--` and changes what a command does: it asks Testoor to place, under each claim whose result was different, the two results that the test printed. In what Testoor prints, `seed …` is a starting number for random choices, which chapter 24 explains and this test does not use; `(… s)` is a time in seconds; and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

::: plate Two claims whose result was different, each with its two results
```run
> testoor walk changed --prose --values
DIVERGED    changed/prices_narrated.haro  3 stops: 2 kept, 2 diverged  seed …  (… s)
    diverged  Three prices  (… s)
        diverged  their total is 21
            expected: 21
            got:      20
    diverged  Three price cuts  (… s)
        diverged  the largest of -4, -10 and -6 is -4
            expected: -4
            got:      0
…
exit 1
```
In words: two claims had a different result. For the total, the test expected 21 and the program gave 20; for the largest price cut, the test expected -4 and the program gave 0.
:::

Read the record line by line.

| The line | What it says |
|---|---|
| `DIVERGED changed/prices_narrated.haro 3 stops: 2 kept, 2 diverged` | the test: one of its claims had a different result; it has three steps, which the record calls stops, and four claims, two true and two different |
| `diverged Three prices` | the step "Three prices", which holds a claim whose result was different |
| `diverged their total is 21` | that claim |
| `expected: 21` and `got: 20` | the two results that the test printed under it, together, one under the other |
| `exit 1` | the number that Testoor gives at the end: 0 when no claim had a different result and every test ran to its end, 1 otherwise, and 2 when Testoor could not run (chapter 16) |

Two claims, and for each, its two results. Without `--values`, the record shows each claim with its verdict only, as in the chapters before. Testoor shows the two results that the test printed, and it shows them only when the run asks for them.

## Which of the two is wrong

The two results do not say which is wrong. Ask a third source, one that is neither the program nor the test: a count made by hand, the description of what the function must do, or a person who knows the prices.

The total: 4 + 10 + 6 is 20. The program is right, and the test is wrong: its claim expected 21.

The largest price cut: of -4, -10 and -6, the largest is -4, the cut closest to zero. The program gave 0, a number that is not in the list, and the largest of a list must be one of its numbers. The test is right, and the program is wrong. The change made the empty list right and the price cuts wrong: starting from 0 gives the right result only when the largest price of the list is 0 or more.

Correct each one where it is wrong. Save the corrected program beside the colleague's, as `prices_corrected.haro`: `Largest()` gives 0 for an empty list, and otherwise starts from the first price. `if nLen = 0` asks whether the list has no price: `=`, after `if`, asks whether two numbers are equal.

```save changed/prices_corrected.haro
# The program of the introduction, changed by a colleague, and corrected: an empty list has a largest price of 0, and
# any other list starts from its first price.

func Total(vPrices)
    nT = 0
    nLen = Len(vPrices)
    for nI = 1 to nLen
        nT = nT + vPrices[nI]
    end
    return nT
end

func Largest(vPrices)
    nLen = Len(vPrices)
    if nLen = 0
        return 0
    end
    nMax = vPrices[1]
    for nI = 2 to nLen
        if vPrices[nI] > nMax
            nMax = vPrices[nI]
        end
    end
    return nMax
end
```

Then correct the test: it loads the corrected program, and the total of 4, 10 and 6 is 20.

```save changed/prices_narrated.haro
load "prices_corrected.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)

Scenario("Three price cuts")
Then("the largest of -4, -10 and -6 is -4", Largest([-4, -10, -6]), -4)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
```

Run the folder again.

::: plate The program and the test, each corrected where it was wrong
```run
> testoor walk changed --prose --values
KEPT        changed/prices_narrated.haro  3 stops: 4 kept  (… s)
…
exit 0
```
In words: each of the four claims was true, and Testoor ends with the number 0.
:::

## The choices of the design

Testoor has no command that copies the result that the program gave into the test, as its new result expected. Such a command makes every claim true in one step, and each claim that it corrects then checks only that the program keeps giving what it gave. The decision between the program and the test is yours.

Testoor does not compute the two results. Testoor shows what the test printed under the claim, and only what it printed: a value that Testoor computed itself could differ from the one that the test compared.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. A test of Testoor's core, the main part of its program, checks `--values`: "a claim that diverged carries the two results its test printed, written only when asked". It gives Testoor the lines of a run in which a test printed `expected: 6` and `got: 10` under a claim whose result was different. Then it checks that the claim carries the two results, and that the record shows them only when the run asks for them. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

Most testing tools show the two results without being asked, and take them from the comparison that failed: the test does not need to print them. In Testoor, the function that makes the claim prints them, and the run asks for them.

And a command that copies results into the tests saves time when a change to a program is meant to change many results at once. A date can be written 2 December 2026 or 2026-12-02; when a program changes the way it writes dates, every result that holds a date changes. A team reads the new results once, in one list, and stores them all.

## What is built, what is designed

Testoor shows, under a claim whose result was different, the result expected and the result that the program gave, as the test printed them, when the run asks for them with `--values`. The runs of this chapter show it.

A gate is the check that a change to a program must pass before it is kept (chapter 2). Softanza's library has one: its last stage, the stage of evidence, runs the program's tests on the program as the change would leave it, and refuses the change while a claim has a different result. Part X shows it at work. In Haro, one gate over every change of a program is designed: it is Haro's tenth principle, one of the principles that Haro is designed on (chapter 2).

Showing in the same way the two results of an expected result written in the code (chapter 11) is the next thing to build.

## Try it yourself

Three programs of this book give three results for the largest price of an empty list. The program of the introduction stops with an error; the copy of a library that a team made in chapter 12 gives -1; the corrected program of this chapter gives 0. Decide which result is right for a program of prices, write the claim that says it in `changed/prices_narrated.haro`, and run the folder.

No test can make this decision for you: it is a question of what the program must do, and the test only writes down the result. Decide, and say why.

The next chapter asks what a test whose claims were all true tells you, and what it does not.
