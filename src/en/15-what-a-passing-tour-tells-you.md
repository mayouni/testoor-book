---
id: what-a-passing-tour-tells-you
part: 3
number: 15
title: What a passing tour tells you
subject: a test whose claims were all true
says: "A tour passes when every one of its claims was true on the day it ran; it tells you nothing about the parts of the program that it did not run, or about the values, called inputs, that it did not give to the program."
stage:
  built: "Testoor writes KEPT for a test that ran to its end with each of its claims true, and a test that judged no claim is never KEPT; every run of this chapter; in Softanza's library, a gate that refuses a change proposed below the highest level of trust, on a value marked as risky, when no test runs that value"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "a line under each Haro test that passed, naming the functions of the program that it did not run, without a graph given to the run"
status: draft
---

This chapter is about a test whose claims were all true. A test is a small program that runs another program and checks its results, and a claim is a statement of the result that the program must give. Testoor, this book's testing framework, calls a test as it runs it a tour, and writes `KEPT` on the line of a tour that ran to its end with each of its claims true. This book says that the tour passed. Programmers often read that word as "the program works". I show one test, written in Haro, the programming language of Softanza, the platform that this book's programs are built with. It passes on two programs that differ, and each of the two has a mistake. Then I show what a passing tour tells you, and what it does not.

## What is usually done

Teams of programmers read a test that passes as a sign that their program is right, and a run in which every test passes as a sign that a change to the program can be kept. Many teams also measure coverage: the share of the lines of the program that the tests ran, often printed as a percentage. Some refuse a change when that share falls below a figure they chose.

A test that passes says that its claims were true. A line counted as covered ran at least once, in some test, on some value.

## The principle of this chapter

**A tour passes when every one of its claims was true on the day it ran; it tells you nothing about the parts of the program that it did not run, or about the values, called inputs, that it did not give to the program.**

::: figure ch15-passing
A passing tour says that its claims were true on the inputs it gave and the parts it ran, and nothing about the rest.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, where Haro keeps its examples, with this book's examples copied into it. Among them are the folder `first-test`, with the introduction's program and its test, and the folder `changed`, with a colleague's change to that program. Haro and Testoor must be on your computer (chapter 9). Open a command window in the working folder, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's files that it used: a commit is one saved state of a collection of files.

## Two versions of one function

The program of the introduction has two functions, named pieces of code: `Total()` gives the total of a list of prices, and `Largest()` the largest price. Here is its `Largest()`, in the folder `first-test`.

```file first-test/prices.haro 12-21
```

`func` begins the function, and the last `end` closes it; `return` ends the function and gives its result. `vPrices` is the list of prices, and `vPrices[1]` its first price: the first letter of each name says what it holds, `v` a list and `n` a number. `Len()` gives the number of prices in a list. So `nMax = vPrices[1]` starts from the first price. `for` then looks at each other price in turn, and `if vPrices[nI] > nMax` asks whether that price is larger than the largest found so far. On an empty list, which has no first price, the program stops with an error.

And here is `Largest()` as a colleague changed it in chapter 14, in the folder `changed`.

```file changed/prices.haro 13-22
```

It starts from 0 instead, `nMax = 0`. On an empty list it gives 0, which is the result that the test of chapter 14 expected. A list of prices can also hold changes of price, such as price cuts: a price that drops by 4 has changed by -4. On three price cuts, -4, -10 and -6, the colleague's `Largest()` also gives 0, where the largest is -4. That is the mistake that chapter 14 found.

So each version has a mistake of its own: the introduction's stops on an empty list, and the colleague's gives 0 for price cuts.

## One test, two programs

Save the first two claims of the introduction's test twice, in a folder `passing`. The two files differ in their first line only. `load` brings in the code of another file: `first_narrated.haro` loads the introduction's program, and `changed_narrated.haro` the colleague's. Both then load `narrated.haro`, the file of the functions that write a test (chapter 9); `..` means the folder that holds this one. `Scenario` opens a step, and `Then` makes a claim: its text, the result that the program gives, and the result expected.

```save passing/first_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)
```

```save passing/changed_narrated.haro
load "../changed/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)
```

Will the test tell the two programs apart? Run the folder: `testoor walk passing` runs every test of the folder `passing`, and `--prose` asks for the record, Testoor's account of the run, as text for a person. In what Testoor prints, `(… s)` is a time in seconds, and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

::: plate One test, passing on two programs that differ
```run
> testoor walk passing --prose
KEPT        passing/changed_narrated.haro  1 stops: 2 kept  (… s)
KEPT        passing/first_narrated.haro  1 stops: 2 kept  (… s)
owned 2 tours, run 2 (two figures, never summed)
  claims: 4 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```
In words: the same two claims were true on both programs, and Testoor ends with the number 0.
:::

Two programs that differ, and the same record. Read it line by line.

| The line | What it says |
|---|---|
| `KEPT passing/changed_narrated.haro 1 stops: 2 kept` | the test of the colleague's program ran to its end, and its two claims were true; its one step is a stop, in the record's words |
| `KEPT passing/first_narrated.haro 1 stops: 2 kept` | the same for the test of the introduction's program |
| `owned 2 tours, run 2` | the tests in the run's scope, here the two tests of the folder, and the tests that Testoor started; a tour is a test |
| `claims: 4 kept, 0 diverged, 0 unreached, 0 unjudged` | the claims of the whole run, by verdict (chapter 13): all four were true; the fifth count, unperceived, is printed only when a claim waits for a person |
| `exit 0` | the number at the end: 0 when no claim had a different result and every test ran to its end, 1 otherwise, and 2 when Testoor could not run (chapter 16) |

Both versions have a mistake, and the test passed on both. It gave them none of the values on which they go wrong: neither a list of price cuts nor an empty list. On 4, 10 and 6, starting from 0 and starting from the first price give the same result.

## The inputs a test gives

The values that a test gives to a program are its inputs. The test above gives one input, the list 4, 10 and 6. Add two inputs to both files: three price cuts, and a list with no price at all.

```save passing/first_narrated.haro
load "../first-test/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)

Scenario("Three price cuts")
Then("the largest of -4, -10 and -6 is -4", Largest([-4, -10, -6]), -4)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
```

```save passing/changed_narrated.haro
load "../changed/prices.haro"
load "../first-test/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)

Scenario("Three price cuts")
Then("the largest of -4, -10 and -6 is -4", Largest([-4, -10, -6]), -4)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
```

Run the folder again. In what Testoor prints, `seed …` is a starting number for random choices, which chapter 24 explains and these tests do not use.

::: plate Two more inputs, and the two records differ
```run
> testoor walk passing --prose
DIVERGED    passing/changed_narrated.haro  3 stops: 3 kept, 1 diverged  seed …  (… s)
    diverged  Three price cuts  (… s)
        diverged  the largest of -4, -10 and -6 is -4
BROKE       passing/first_narrated.haro  3 stops: 3 kept, 1 unreached  seed …  (… s)
    unreached  No price at all  (… s)
        unreached  its largest is 0
…
exit 1
```
In words: on the colleague's program, the claim on the price cuts had a different result; on the introduction's, the test stopped on the empty list, and its last claim was not reached. Testoor ends with the number 1.
:::

Read the two new words. On the line of `changed_narrated.haro`, `DIVERGED` says that one of its claims had a different result, and `diverged` names that claim. On the line of `first_narrated.haro`, `BROKE` says that the test stopped because the program stopped with an error, and `unreached` names the claim that the run did not reach.

Now the two records differ, and each shows the mistake of its program. Neither mistake is new: each program had it when the two-claim test passed.

## The parts a test does not run

The same holds for the parts of a program. The program of the introduction has two functions, and a test that computes only totals, such as the test `my-test/my_narrated.haro` of chapter 9, never runs `Largest()`. When it passes, it tells you nothing about `Largest()`. Part IV shows how Testoor lists the functions of a program and, for each, the tests that ran it.

And a test that passed says what was true on the day it ran, of the program as it was that day. After a change, only a new run says whether its claims still hold.

## The choices of the design

Testoor's record holds no word "success", and no word about the program as a whole. Testoor writes `KEPT`, the verdict of a test's claims: it says that the claims were true, and nothing more.

Testoor does not sum up the tests of a program as a share of its lines. The first run of this chapter ran every line of both programs, and each has a mistake: a share of lines run would have been the same for both. Part IV gives, instead, the functions that the tests ran and those that they did not, by name.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Its stored verdicts and stored records are runs whose right verdicts a person decided once, and which each new build of Testoor, each new version of its program, must write again exactly. Among them are a test whose claims were all true and a run in which every test passed. A test of Testoor's core, the main part of its program, checks that a test which judged no claim is never `KEPT`: "A TOUR WITH NO CLAIM JUDGED NOTHING: it is unjudged whether it broke or finished, and a break still fails the run". All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

A share of lines run is one number, easy to follow from one week to the next, and a team can choose a lowest share and refuse a change below it. The lists of functions that Part IV gives are longer to read.

And a test that passes still tells you something of value: its claims were true, on the inputs that it gave. It tells you nothing about the inputs that it did not give.

## What is built, what is designed

Testoor writes `KEPT` for a test that ran to its end with each of its claims true, and a test that judged no claim is never `KEPT`. The runs of this chapter show it.

A gate is the check that a change to a program must pass before it is kept (chapter 2). Softanza's library has one, and it asks which tests ran the part of the program that a change touches. A change proposed at a lower level of trust, such as a change proposed by an AI agent (chapter 3), is refused when it touches a value that the program's authors marked as risky and no test runs that value. Part X shows this gate at work. In Haro, one gate over every change of a program is designed: it is Haro's tenth principle (chapter 2).

A line under each Haro test that passed, naming the functions of the program that it did not run, without a graph of the program given to the run, is the next thing to build; Part IV says what that graph is.

## Try it yourself

This book has shown four versions of `Largest()`: the introduction's; the copy of a library that a team made in chapter 12, in the folder `my-shelf`; the colleague's change; and its correction in chapter 14. Write the shortest list of inputs that tells the four apart: for any two of the four versions, at least one input must give them different results. Write it as a test with one step for each input. Run it on each version by changing the first `load` line of the test, and count the inputs you needed.

Then a question for you: is there a list of inputs that would show every mistake that a version of `Largest()` could have? Part VI gives part of Testoor's answer; answer it yourself first.

The next chapter reads the record of a run as a whole: what it counts, what it lists, and the number that it gives to the program that started Testoor.
