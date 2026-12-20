---
id: true-for-many-inputs
part: 6
number: 28
title: True for many inputs
subject: a claim checked on many inputs of one kind
says: "A claim can be written for every input of one kind, such as every list of up to ten numbers; Testoor makes hundreds of such lists, and when the claim is false for one of them, it shrinks that list, step by step, to a smaller list for which the claim is still false, because a small one is easier for a person to understand."
stage:
  built: "testoor property runs a test once for each input of a domain, which it makes from a seed, and shrinks the first input on which the claim did not hold, step by step, to an input none of whose simpler candidates fails, keeping both in its record; a test written in Haro reads its input with TestoorInput() (base/testoor/testoor_input.haro); in Softanza's library, a test that loads the library checks a claim over many inputs in a single run (TestoorProperty); every run of this chapter"
  designed: "in Haro, the inputs of a claim made from a language declared in Haro: its sentences, and texts that differ from one of them by a little (the plan for Testoor on Haro, phase 3)"
  next: "testoor walk taking the grade of testoor property into its list of grades, beside the functions that the claim is about"
status: draft
---

This chapter is about a claim checked on many inputs of one kind. Haro is the programming language of Softanza, the platform of this book's programs, and Testoor is this book's testing framework. I show how a test written in Haro makes a claim for every list of a kind; how Testoor makes hundreds of such lists and runs the test on each; and how, when the claim is false for one list, Testoor shrinks that list to a small one for which the claim is still false. Chapter 14 found a mistake in a colleague's `Largest()` with three price cuts, changes of price below zero, that a person thought of; this chapter finds it with lists that nobody wrote.

## What is usually done

Programmers who check a function on many inputs use a tool of property-based testing: the test states a property, a claim true for every input of a kind, and the tool generates the inputs. QuickCheck, for programs written in the programming language Haskell, made the idea known in 2000; Hypothesis does it for Python, and jqwik for Java. When an input fails, these tools shrink it, trying smaller inputs until none fails, and report the small one. A test of this kind is written in its tool's own way, inside the language of the program.

## The principle of this chapter

**A claim can be written for every input of one kind, such as every list of up to ten numbers; Testoor makes hundreds of such lists, and when the claim is false for one of them, it shrinks that list, step by step, to a smaller list for which the claim is still false, because a small one is easier for a person to understand.**

::: figure ch28-shrink
Testoor tries a claim on lists that it makes; when it is false on one, it shrinks that list step by step to a small one.
:::

## Before the first command

Chapter 9 prepares the working folder, Haro's folder `spike` with this book's examples, and installs Haro and Testoor. Three of its folders serve here: `changed`, the colleague's program of chapter 14, whose `Largest()` starts from 0; `first-test`, the introduction's program, whose `Largest()` starts from the first price; and `testoor`, which holds Testoor's input file, `testoor_input.haro`. Each command goes after the sign `>`, typed without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## A claim for every list

Here is the colleague's `Largest()`, from the folder `changed`. `nMax` starts at 0, and the loop keeps each price larger than the largest so far.

```file changed/prices.haro 13-22
```

What must be true of the largest price of any list that holds at least one price? It must be one of the list's own prices. That claim does not name a list: it is true of every list, or `Largest()` is wrong. A test that makes it needs a list that it did not choose. Testoor gives it one at each run, and the test reads it with `TestoorInput()`, from Testoor's input file.

```file testoor/testoor_input.haro 22-35
```

`func` begins the function and `end` closes it. `TestoorInputText()` reads the input that Testoor gave this run: a text written in JSON, a format of text for data (chapter 16), held in an environment variable, `TESTOOR_INPUT`, a named value that a program passes to the programs it starts. `TestoorJsonRead()`, further down in the same file, turns that text into Haro values: a list of pairs, each a name and a value, the file calling each named input a dimension. The loop returns the value whose name the test asked for, and `Raise()` stops the run with a message when there is none.

Save the test, in a new folder `many` of the working folder. `load` brings in the code of another file, its path read from the folder of the file that holds it, so `../changed` is the folder `changed` beside `many`: here the colleague's program, the functions that write a test, and the input file. `vPrices = TestoorInput("xs")` is the list that Testoor gave; the loop asks, for each price, whether it is the largest that `Largest()` gave, and `bIn` becomes `true` when one is. `Scenario` opens one part of the test, and `Then` makes the claim: its text, the result that the test computed, and the result expected.

```save many/largest_property.haro
load "../changed/prices.haro"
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
Scenario("The largest of a list of prices")
Then("it is one of the prices of the list", bIn, true)
```

## Two hundred lists

`testoor property` runs the test once for each input of a domain, the kind of input written after `--domain`. `"xs list 1..10 of int -20..20"` names one input, `xs`: a list of 1 to 10 items, each a whole number from -20 to 20, so price cuts as well as prices. `--tries 200` asks for 200 lists. Testoor makes them from a seed, a starting number, 5 unless `--seed` names another, so the same command makes the same lists again. It writes its record in JSON, and a line for a person; in what it prints, `…` stands for what the page leaves out.

```run err
> testoor property many/largest_property.haro --domain "xs list 1..10 of int -20..20" --tries 200
{"testoor":"property",…"tried":11,…"held":false,"counterexample":{"xs":[-1]},"shrinks":4},"found":{"xs":[-14]},"grade":null,"runs":20}
testoor property: largest_property did not hold: counterexample {"xs":[-1]}, the run's state diverged, after 4 shrink(s) from {"xs":[-14]}, the input 11 of those tried (…)
exit: 1
```

Read it part by part. `property` is a record inside the record: the `…` before `"tried"` hides where it opens, and the `}` after `"shrinks":4` closes it.

| The part | What it says |
|---|---|
| `"tried":11` | the claim held, Testoor's word for true, on 10 lists, and its result was different on the eleventh; Testoor takes no more lists after the first that fails |
| `"held":false` | the claim is not true of every list |
| `"counterexample":{"xs":[-1]}` | the list on which Testoor ended: one price cut, -1 |
| `"shrinks":4` | from the eleventh list, four steps, each to a simpler list that still fails |
| `"found":{"xs":[-14]}` | the eleventh list, as Testoor found it, before the four steps |
| `"grade":null` | no grade: the claim is not true of every list tried |
| `"runs":20` | 11 runs on the lists made from the seed, and 9 on simpler lists: a step can cost more than one run, one for each simpler list tried |
| `the run's state diverged` | on that list, the program ran to the claim and gave another result; it did not stop with an error |
| `exit: 1` | the exit code that Testoor gives when a claim did not hold (chapter 16) |

The colleague's `Largest()` starts from 0, and on the list `[-1]` no price is larger than 0, so it gives 0, which is not in the list. It is chapter 14's mistake, found with no list written by hand.

## The smallest list that fails

Testoor found `[-14]`, one price cut far from 0, and shrank it. It tries simpler lists, its candidates, in an order fixed by Testoor's core, the main part of its program: shorter lists first, then each number moved toward 0, first to 0 itself, then halfway, then a quarter of the way, and so on. It keeps the first candidate that still fails, then tries the candidates of that one, and so on, until none fails. The record gives the first list and the last; the steps between follow from that order.

| From | It tries | And keeps |
|---|---|---|
| `[-14]` | `[0]`, which passes; `[-7]`, which fails | `[-7]` |
| `[-7]` | `[0]`, which passes; `[-4]`, which fails | `[-4]` |
| `[-4]` | `[0]`, which passes; `[-2]`, which fails | `[-2]` |
| `[-2]` | `[0]`, which passes; `[-1]`, which fails | `[-1]` |
| `[-1]` | `[0]`, which passes | nothing: it ends |

Four steps, `"shrinks":4`, and nine runs: 20 in all, less the 11 on the lists from the seed. The list `[]` is no candidate, since the domain asks for at least one item; and `[0]` passes, since its largest, 0, is in it. A person reads `[-1]` and sees the mistake at once.

Testoor stops at a list none of whose candidates fails. That list is small, and in general it need not be the smallest list of the domain that fails (Testoor's protocol, the document that describes its records, version 3, section 4.3). Here it is the smallest: `[0]`, the only list of the domain simpler than `[-1]`, passes.

Run it with another seed, 42.

```run err
> testoor property many/largest_property.haro --domain "xs list 1..10 of int -20..20" --tries 200 --seed 42
{"testoor":"property",…"seed":42,"tried":13,…"held":false,"counterexample":{"xs":[-1]},"shrinks":4},"found":{"xs":[-5,-4,-1,-18]},"grade":null,"runs":21}
testoor property: largest_property did not hold: counterexample {"xs":[-1]}, the run's state diverged, after 4 shrink(s) from {"xs":[-5,-4,-1,-18]}, the input 13 of those tried (…)
exit: 1
```

The first list that fails is another, the thirteenth, `[-5, -4, -1, -18]`, and the shrink ends on `[-1]` again. A list that fails holds only price cuts, since one price of 0 or more makes the colleague's largest right; removing price cuts, and moving them toward 0, keeps it failing, down to one price cut of -1.

## The claim on the other program

Now the same claim on the introduction's `Largest()`, from the folder `first-test`. `nMax` starts at the first price, `vPrices[1]`, so the largest is always one of the list's prices.

```file first-test/prices.haro 12-21
```

Save the test as a second file, with its first line changed.

```save many/largest_first_property.haro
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
Scenario("The largest of a list of prices")
Then("it is one of the prices of the list", bIn, true)
```

```run err
> testoor property many/largest_first_property.haro --domain "xs list 1..10 of int -20..20" --tries 200
{"testoor":"property",…"tried":200,"exhaustive":false,"held":true},"grade":"generalised","runs":200}
testoor property: largest_first_property held on 200 inputs, seed 5: grade 3, generalised (…)
```

The claim held on all 200 lists: grade 3, which Testoor's record calls `generalised` (chapter 27). `"exhaustive":false` says that Testoor did not try every list of the domain. Grade 3 says that no list among the 200 refuted the claim, and no more: the domain holds about 14,000,000,000,000,000 lists, too many for Testoor to count, so its record gives no `"of"`.

## The choices of the design

Testoor does not report the first list that failed as the result for a person to read. The eleventh list was `[-14]`; with the seed 42, the thirteenth was a list of four price cuts. Testoor shrinks each to `[-1]`, which holds the mistake and nothing else, and keeps both in its record, with the seed, so the same command makes the same lists and ends on the same list again.

The shrinking is the same in every programming language. The candidates come from Testoor's core, in its order, whatever language the test is written in: a test written in Haro that loads nothing of Softanza's library gets the same inputs and the same shrink as a test that loads it (Testoor's protocol, version 3, section 4.7).

## The tests behind this chapter

Testoor's own tests check what this chapter says of it. The tests of Testoor's core check how a claim over many inputs is run, among them "a property that fails on one list is refuted by it, and no simpler list fails" and "a refuted property keeps the input as it was found, before the shrink, beside the counterexample"; others check the order of the candidates of a shrink, list by list and number by number. All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. The input file has a test of its own in the same library, `base/test/testoor/testoor_input_narrated.haro`, which reads numbers, texts, lists within lists and the signs of a text: its 14 claims were all true on 2 December 2026, at commit 7566bfd38.

## Where the usual way is better

QuickCheck, Hypothesis and jqwik run every input inside one run of the program, where `testoor property` starts the program once for each: 200 lists took 3.7 seconds on 2 December 2026 (Testoor's protocol, version 3, section 4.7). And their shrinks know every kind of value of the language; Testoor's know the kinds of its domain, `int`, `list`, `text` and a few more, and a list of values of a kind that the program defines is outside them.

## What is built, what is designed

`testoor property`, which every run above used, is built: it runs a test once for each input of a domain, which it makes from a seed, and shrinks the first input on which the claim did not hold, step by step, to an input none of whose simpler candidates fails, keeping both in its record. A test written in Haro reads its input with `TestoorInput()`, from Testoor's input file. In Softanza's library, a test that loads the library checks a claim over many inputs in a single run, with `TestoorProperty`.

Designed means that a document describes a thing before its code is written. In Haro, a claim whose inputs come from a language declared in Haro (chapter 4) is designed: Testoor would make the language's sentences from its declaration, and texts that differ from one of them by a little, and try the claim on each. It is the third step of the plan for Testoor on Haro, `base/testoor/TESTOOR_ON_HARO.md` in Softanza's library.

The grade of `testoor property`, taken by `testoor walk` into its list of grades beside the functions that the claim is about, comes next.

## Try it yourself

Write the claim that chapter 14's correction makes true: the largest of a list is one of its prices, and the largest of an empty list is 0. Save chapter 14's correction, `changed/prices_corrected.haro`, if your folder `changed` does not hold it. Copy `many/largest_property.haro` to `many/largest_corrected_property.haro`; make its first line `load "../changed/prices_corrected.haro"`; and after the line `nLen = Len(vPrices)`, add the empty list's case: `if nLen = 0`, and inside it `if nLargest = 0` with `bIn = true`, each `if` closed by its `end`. Run it on the domain `"xs list 0..10 of int -20..20"`, which allows the empty list. What grade does it earn?

Then a question for you: the claim "the largest is one of the prices" held on the introduction's `Largest()` for 200 lists. Name a list of the domain on which it could still be false, or say why there is none.

The next chapter tries every input inside a limit, and every pair of steps at which two interruptions can happen.
