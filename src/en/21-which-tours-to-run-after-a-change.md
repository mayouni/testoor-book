---
id: which-tours-to-run-after-a-change
part: 4
number: 21
title: Which tours to run after a change
subject: the tests that a change concerns
says: "When a programmer or an AI agent changes a function, the graph gives the tours whose paths pass through that function; those are the tours to run again, so a team does not run every tour after every change."
stage:
  built: "Testoor lists the tours that a change to a function concerns: each tour whose code names that function or a function that calls it, directly or through others, and every tour when the graph is not complete (testoor impact), from the functions named or from a change as Git prints it; or, from the record of a run, the tours that ran the function (testoor impact --logbook; Testoor's protocol, version 3, section 6.25); every run of this chapter, which chooses by the graph"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "a walk that runs only the tours of Testoor's list, given the record of a change; in Haro, the gate's stage of evidence fed by Testoor's record (chapter 2; the plan for Testoor on Haro, phase 6)"
status: draft
---

This chapter is about the tests that a change concerns. I show how Testoor, this book's testing framework, uses the graph of a program, its functions drawn as dots and its calls as lines (chapter 18), to list the tests to run again after a change, a test being a small program that checks another program's results, and what it does when the graph does not show every call (chapter 20). A function, a named piece of a program's code, calls another when it asks it for its result: `Receipt()` asks `Largest()` for the largest of a list of prices. So a change to `Largest()` can change what `Receipt()` gives, and a test of `Receipt()` must run again. Testoor calls a test a tour while it runs it, and the calls that a tour makes are its path on the graph. The change may come from a programmer or from an AI agent, a program that writes code when a person asks it to. Testoor takes the graph from Haro's reading of the code, without running it, so the graph cannot hold a call whose function's name is made only while the program runs. The program and its tests are written in Haro, the programming language of Softanza, the platform with which this book's programs are built.

## What is usually done

Many teams of programmers run every test after every change, on a computer that checks each change before it is added to the files that the team shares. On a large program, running every test can take hours, and the teams that need it faster choose the tests to run. Jest, a testing tool for programs written in the programming language JavaScript, can run only the tests that are related to the files changed since the last commit, a commit being one saved state of the program's files; it finds them from the files that each test loads. Bazel, a tool that builds large programs, that is, turns their code into programs that a computer runs, runs again only the tests whose files, or the files that they depend on, have changed. pytest-testmon, an addition to pytest, a testing tool for programs written in the language Python, notes which code each test ran, and runs again the tests whose code changed.

## The principle of this chapter

**When a programmer or an AI agent changes a function, the graph gives the tours whose paths pass through that function; those are the tours to run again, so a team does not run every tour after every change.**

::: figure ch21-impact
A change reaches a function and its callers; the tours whose paths pass there are run again, the others left out, unless the graph is not complete.
:::

## Before the first command

The commands run, as in chapters 18 to 20, in the working folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as chapter 9 shows. Two of its folders serve here: `shop`, with its program and two tests, and `asked`, the same program with `Ask()`, which calls a function by a name built while the program runs, and two tests. Type each command after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit that it used.

## Three tests of the program

The program in the folder `shop` has four functions: `Total()` gives the total of a list of prices, `Largest()` the largest price, `Average()` their average, which it asks `Total()` for, and `Receipt()` a line of text with the total and the largest price, which it asks `Total()` and `Largest()` for. Its folder holds a test of `Average()` and a test of `Largest()`. Save a third, the test of `Receipt()` that chapter 19 asks you to write.

```save shop/receipt_narrated.haro
load "prices.haro"
load "../first-test/narrated.haro"

Scenario("A receipt of three prices")
Then("the receipt of 4, 10 and 6 is total 20, largest 10", Receipt([4, 10, 6]), "total 20, largest 10")
```

`load` brings in the code of another file: here the program, `prices.haro`, and `narrated.haro`, the file of the functions that write a test, from the folder `first-test`. `Scenario` opens a step of the test, and `Then` makes a claim, a statement of the result that the program must give: its text, the result that the program gives, and the result expected.

Then write Testoor's record of the program's graph. `--out` is an option, a word that begins with `--` and changes what a command does: it names the file to write.

```run err
> testoor graph shop/prices.haro --out shop.graph.json
testoor graph: 4 nodes, 3 edges, complete
```

Four dots, which the record calls nodes, and three lines, which it calls edges; and `complete`: the record holds every call of this program.

::: plate The graph of the program in the folder `shop`
```graph shop.graph.json
```
:::

## A change to `Largest()`

Suppose that a colleague changes `Largest()`. Which of the three tours must run again? Read the graph first: `Receipt()` calls `Largest()`, and nothing calls `Receipt()`. So a change to `Largest()` can change the result of `Largest()` and of `Receipt()`, and it concerns the tours that run either of them.

`testoor impact` asks Testoor the same question. `--changed Largest` names the function changed, and `--tours shop` the folder of the tours to choose from. Testoor writes its record in JSON, a format of text for data (chapter 16), and a line for a person. The record begins by saying what it is: `"kind":"impact"`, a record of what a change reaches. On this page, `…` stands for a part of a line that the book leaves out.

```run err
> testoor impact shop.graph.json --changed Largest --tours shop
{"testoor":"logbook","kind":"impact",…"changed":["Largest"],…"complete":true,…"names":["largest","receipt"],"selected":["largest_narrated.haro","receipt_narrated.haro"],"skipped":["average_narrated.haro"],"reach":["Largest","Receipt"],…}
testoor impact: selected 2 of 3 tours; the change reaches 2 node(s) by calls the compiler bound, …
```

Read the record part by part.

| The part | What it says |
|---|---|
| `"changed":["Largest"]` | the function changed |
| `"complete":true` | the graph holds every call of this program, so Testoor can choose from it |
| `"reach":["Largest","Receipt"]` | the reach of the change: the function changed, and every function that calls it, directly or through others; here `Receipt` |
| `"names":["largest","receipt"]` | the names of the reach, written in small letters: Testoor compares names without regard to capital letters |
| `"selected":[…]` | the tours whose code names one of them: a tour whose code calls `Receipt()` takes the path through `Largest()`, so the tour of `Largest()` and the tour of `Receipt()` |
| `"skipped":["average_narrated.haro"]` | the tour that the change does not concern: the tour of `Average()` |

And the line for a person: two tours of three, and a reach of two functions, found by the calls that Haro saw in the code, each to one function that Haro knows.

## A change to `Total()`

`Total()` has two callers. Which tours does a change to it concern?

```run err
> testoor impact shop.graph.json --changed Total --tours shop
{"testoor":"logbook","kind":"impact",…"names":["total","average","receipt"],"selected":["average_narrated.haro","receipt_narrated.haro"],"skipped":["largest_narrated.haro"],"reach":["Total","Average","Receipt"],…}
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

The reach holds `Total` and its two callers, and the list holds the tours of `Average()` and of `Receipt()`. The tour of `Largest()` does not run `Total()`, and is left out.

An AI agent that changes a program can give Testoor its change as Git prints it: Git, a program that keeps a program's files with the history of every change, prints a change as the lines removed and the lines added, a form called a diff. With `--diff` in place of `--changed`, Testoor finds the function in which each changed line stands, and the choice is the same.

## When the graph is not complete

The program of the folder `asked` has a fifth function, `Ask()`, which calls a function by a name built while the program runs: `Ask("Largest", [4, 10, 6])` calls `Largest()`, and Haro's reading of the code cannot see which function a call of `Ask()` reaches (chapter 20). Its folder holds two tests: one of `Ask()`, which asks for `Largest`, and one of `Average()`. Write the record of its graph.

```run err
> testoor graph asked/prices.haro --out asked.graph.json
testoor graph: 5 nodes, 3 edges, not complete: 1 node(s) dispatching by a name built at run time; the first: Ask (prices.haro)
```

The record is not complete, and says why: one dot, `Ask`, calls a function whose name is made while the program runs, which Testoor's record calls `dispatching by a name built at run time`; a dot whose calls the record cannot follow is called open. Now ask which tours a change to `Largest()` concerns, in this program.

```run err
> testoor impact asked.graph.json --changed Largest --tours asked
{"testoor":"logbook","kind":"impact",…"complete":false,…"selected":["ask_narrated.haro","average_narrated.haro"],"skipped":[],"reach":["Largest","Receipt","Ask"],"widened":["Ask"],…}
testoor impact: selected 2 of 2 tours; …; the record is not complete, so every tour is selected: 1 node(s) dispatching by a name built at run time; the first: Ask (prices.haro)
```

| The part | What it says |
|---|---|
| `"complete":false` | the graph does not hold every call |
| `"reach":["Largest","Receipt","Ask"]` | the reach holds `Ask` too: an open function may call the function changed by a call that no reading saw |
| `"widened":["Ask"]` | the open function added to the reach for that reason |
| `"selected":[…]`, `"skipped":[]` | every tour: the tour of `Ask()`, and the tour of `Average()` |

The test of `Average()` does not run `Largest()`, and Testoor selects it all the same. A graph that says it does not show every call cannot say which tours a change cannot affect, so Testoor lists them all: where the graph says that it cannot follow a call, Testoor never guesses.

## The choices of the design

Testoor leaves no tour out of the list on a graph that is not complete. A choice made from a graph that is missing calls could leave out the one tour that the change breaks. Testoor's record says that the graph is not complete, and the list then holds every tour.

Testoor does not choose the tours by the files that they bring in, as Jest does. Every tour of the folder `shop` brings in the same file, `prices.haro`, and a choice by files would run all three after any change to it. Testoor chooses by function.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Testoor keeps earlier runs with the output that a person once checked as right, and each time its program is built again from its code, it must print that output again exactly. Among them are five choices of tours: one by the names that a tour's code calls; one in which an open function makes the choice take every tour; one made from a change as Git prints it; one in which a changed line stands in no function, which takes every tour; and one in which a changed line that holds only a note changes nothing, while a line written like a note inside a text is code. A test of Testoor's core, the main part of its program, checks that "a complete graph selects by name; an incomplete one selects every tour". All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code.

The choice was also measured on Softanza's library itself, on 27 November 2026, with 47 of its tests and three mistakes put into copies of the library on purpose (Testoor's protocol, the document that describes its records, version 3, section 6.10). Counted mistake by mistake, the three changed the result of a tour 38 times. In 18 of the 38, the lines of the library's graph alone would have chosen that tour, and in the other 20 they would have left it out: a choice made from those lines alone would have missed 20 of the 38. The library's graph says that it is not complete, so Testoor chose every tour, and the 38 were among them.

## Where the usual way is better

Running every test after every change is simple to set up and never leaves a test out; on a program whose graph is not complete, such as Softanza's library today, Testoor's list holds every tour as well. And Haro's list of calls holds no call made when a program creates an object (chapter 18), so on a program written with objects, a graph that says `complete` can miss a tour that reaches the function changed through such a call; running every test leaves none out. A choice by files, as Jest makes it, works on any program written in JavaScript, with no graph of its functions.

## What is built, what is designed

Testoor lists the tours that a change to a function concerns, with `testoor impact`: each tour whose code names that function or a function that calls it, directly or through others, and every tour when the graph is not complete. It reads the change from the functions named or from a change as Git prints it. The runs of this chapter show it.

Testoor can also choose from the record of a run, which names the functions that each tour ran: `testoor impact` with the option `--logbook`, followed by the record's file. A tour that ran none of the functions changed does after the change what it did before it, so it need not run again. Testoor leaves a tour out in this way only when the tour's record says that every function it ran was noted; it chooses every other tour by its code as well. On click, a library written in Python with 20 files of tests, 158 changes were made one at a time and every test was run after each, on 23 December 2026: each file of tests whose results changed was among those that Testoor chose. That is a choice by what each test ran, as pytest-testmon makes it for Python, on a record that a tool of any language can write.

A gate is the check that a change to a program must pass before the change is kept (chapter 2). Designed means that a document describes a thing before its code is written. In Haro, one gate over every change is designed: it is Haro's tenth principle (chapter 2), and its stages check the change against the rules that the program's authors wrote for the value it changes. One more stage, which would read Testoor's record and refuse a change that its tests do not support, is the next thing to build: the plan for Testoor on Haro, a document of Softanza's library on what Testoor takes from Haro, gives it as its sixth step.

A run of `testoor walk`, the command that runs every tour of a folder, that runs only the tours of Testoor's list, given the record of a change, is the next thing to build as well.

## Try it yourself

Make the colleague's change of chapter 14 in a copy of the folder `shop`. Copy the folder with your computer's file manager, the program that shows your folders, and name the copy `shop-changed`. In `shop-changed/prices.haro`, `Largest()` begins with `nMax = vPrices[1]`, the first price, and `for nI = 2 to nLen`, a loop over the other prices; write instead `nMax = 0` and `for nI = 1 to nLen`. Write the graph of the copy with `testoor graph`, and ask `testoor impact` which tours a change to `Largest()` concerns, with `--tours shop-changed`. Then run the tours that it lists, each with `haro` and the name of its file, since a run of only the listed tours is the next thing to build. Do they find the mistake? Chapter 14 found it with three price cuts, -4, -10 and -6; read the claims of the listed tours, and write down why they pass or fail.

Then a question for you. The list holds the tours that run the function changed. Is a tour that runs it a tour that checks it? Read the claim of each listed tour, and say which of them would notice a wrong largest price.

The next part asks what can make two runs of the same tour differ, and how Testoor finds it in the code.
