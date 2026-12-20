---
id: checking-the-graph-against-a-run
part: 4
number: 20
title: Checking the graph against a run
subject: a call that a reading of the code cannot see
says: "A program sometimes builds the name of the function to call while it runs, from words that it reads, so a reading of the code cannot see that call; during a run, Testoor notes each function that is called, compares these notes with the graph, and lists each function that a tour ran beyond what the graph says it can reach, entered by a call that the graph did not show."
stage:
  built: "Haro marks each function that calls by a name built while the program runs, and Testoor's record of the graph then says that it is not complete, and why (haro graph, testoor graph); after a run of a copy with its probes, Testoor lists each function that a tour ran beyond what the graph says it can reach, entered by a call that the graph did not show (testoor recall); every run of this chapter"
  designed: "in Haro, a refinement cannot change the code inside a function that calls by a name built while the program runs, and Haro's court says so (Haro's design of the code graph, section 3.5)"
  next: "each call that the graph did not show written with the function that made it, from a probe that writes the function that called as well as the function called"
status: draft
---

This chapter is about a call that Haro's reading of the code, without running it, cannot see. I show how Haro, the programming language of Softanza, the platform with which this book's programs are built, and Testoor, this book's testing framework, which runs tests as tours, say that such a call exists, and how a run of the tests, watched function by function, shows the function that it reached. The graph of a program draws its functions, its named pieces of code, as dots, and its calls, one function asking another for its result, as lines (chapter 18). Haro finds the calls by reading the code. But a program can build the name of the function to call while it runs, and then the code holds no name to read. The graph misses that call, and the graph is what chooses the tests, the small programs that check a program, to run after a change (chapter 21): a test left out because of a missed call is a test that the change concerns and that nobody runs.

## What is usually done

Programs in many languages call a function by a name built while they run. A program written in Python, a programming language, can call `getattr(obj, name)()`, where `obj` is an object, a value that holds its own functions, and `name` the text that names one of them; one written in JavaScript, `obj[name]()`; one written in Java uses reflection, the part of Java with which a program finds a function by its name while it runs. In each, the name of the function is a text, and its value is known only while the program runs. A tool that draws the calls by reading the code cannot see those calls.

Another kind of tool notes the calls while a program runs. A profiler, which programmers use to find where a program spends its time, notes each function that ran and the function that called it: cProfile, the profiler that comes with Python, writes both. The two kinds of tool serve two purposes, the first for the person who reads the code, the second for the person who makes it faster, and programmers use them apart.

## The principle of this chapter

**A program sometimes builds the name of the function to call while it runs, from words that it reads, so a reading of the code cannot see that call; during a run, Testoor notes each function that is called, compares these notes with the graph, and lists each function that a tour ran beyond what the graph says it can reach, entered by a call that the graph did not show.**

::: figure ch20-recall
The graph misses a call by a name built at run time; Testoor compares the graph with a run and names the function entered by the unseen call.
:::

## Before the first command

The commands run in the working folder of chapter 9, Haro's folder `spike` with this book's examples, with Haro and Testoor installed as chapter 9 shows. This chapter uses the folder `asked`: the program of chapter 18 with a fifth function, and two tests. Type each command after the sign `>`, without the sign, in a command window opened in the working folder; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## A function asked for by name

The program in the folder `asked` holds the four functions of chapter 18: `Total()` gives the total of a list of prices, `Largest()` the largest price, `Average()` their average, and `Receipt()` a line of text with the total and the largest price. A fifth function, `Ask()`, calls one of them by its name.

```file asked/prices.haro 32-34
```

`func` begins the function, and `end` closes it. `Ask()` takes two values: `tWhat`, a text, since the first letter of a name says what it holds (`t` a text, `v` a list), and `vPrices`, a list of prices. `call tWhat(vPrices)` calls the function whose name is the text `tWhat`, with the prices; `return` gives its result. So `Ask("Largest", [4, 10, 6])` calls `Largest([4, 10, 6])`, the largest of the three prices of the list written between brackets, and gives 10. The text could come from a word that a person types, or from a file: the code of `Ask()` does not say which function it calls.

## What the reading sees

`haro graph` asks Haro to read the program without running it, and to list its functions and its calls (chapter 18). In what a program prints on this page, `…` alone on a line stands for lines left out.

```run err
> haro graph asked/prices.haro
FILE|asked/prices.haro
FUNC|Total|4
FUNC|Largest|13
FUNC|Average|24
FUNC|Receipt|28
FUNC|Ask|32
CALL|Ask|*|late|1
CALL|Average|Total|static
CALL|Receipt|Largest|static
CALL|Receipt|Total|static
graph: 1 call(s) by a name built or a text run (Eval) when the program runs, in 1 function(s)
…
```

Each line of the list holds its parts separated by the sign `|`. `FUNC|Total|4` is a function, `Total`, which begins on line 4 of the file; `CALL|Average|Total|static` is a call, `Average` calls `Total`, which the code writes with the function's name, `static`, so Haro sees it without running the program. Five functions, the three calls of chapter 18, and two new lines of the list.

| The line | What it says |
|---|---|
| `CALL|Ask|*|late|1` | `Ask` makes a call, to a function that Haro cannot name, `*`; `late` says that the name is known late, while the program runs; `1`, one such call |
| `graph: 1 call(s) by a name built or a text run (Eval) when the program runs, in 1 function(s)` | the count of such calls, and of the functions that make them; `Eval()`, which runs a text as code, makes calls of the same kind |

Now ask Testoor for its record of the graph. `--out` is an option, a word that begins with `--` and changes what a command does: it names the file to write.

```run err
> testoor graph asked/prices.haro --out asked.graph.json
testoor graph: 5 nodes, 3 edges, not complete: 1 node(s) dispatching by a name built at run time; the first: Ask (prices.haro)
```

Five dots, which the record calls nodes, and three lines, which it calls edges. And `not complete`: the record says that it does not hold every call that the program can make, and why. One dot, `Ask`, calls a function whose name is made while the program runs, which Testoor's record calls `dispatching by a name built at run time`. A dot whose calls the record cannot follow is called open.

::: plate The graph of the program in the folder `asked`
```graph asked.graph.json
```
:::

No full line leaves `Ask`, since Haro's reading found no name to draw a line to. This book draws, instead, a dashed line from `Ask` that leads to a question mark: a call whose function the reading could not name.

## The tests, with a probe

The folder `asked` holds two tests: a copy of the test of `Average()` of chapter 19, and a test of `Ask()`. Before you run them, read the graph: which functions will the test of `Ask()` run, and which of them can the graph see?

```file asked/ask_narrated.haro
```

`load` brings in the code of another file: here the program and `narrated.haro`, the file of the functions that write a test, from the folder `first-test`; `..` means the folder that holds this one. `Scenario` opens a step of the test, and `Then` makes a claim: its text, the result that the program gives, and the result expected. The name `Largest` is in the test, but inside a text, between quotation marks: as code, the test names `Ask` only.

Run the two tests on a new copy of the program with a probe in each function, as chapter 19 does. A probe is a call placed at the start of a function, which writes the function's name in a file the first time that the function runs. `--into asked-probed` asks Testoor to make the copy, and `--out` names the file of the copy's graph.

```run err
> testoor probe asked --into asked-probed --out asked-probed.graph.json
testoor probe: asked copied into asked-probed, 3 file(s)
testoor probe: 3 file(s), 5 function(s) and method(s) probed; the record holds 5 node(s), not complete: 1 node(s) dispatching by a name built at run time; the first: Ask (prices.haro)
```

Then run the tests of the copy with its graph. `testoor walk` runs every test of a folder, `--graph` gives the run the record of the graph, `--ladder` gives each function a grade, the subject of Part VI, and `--prose` asks for Testoor's account of the run as text for a person. In what Testoor prints, `(… s)` is a time in seconds, and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

```run
> testoor walk asked-probed --graph asked-probed.graph.json --ladder --prose
KEPT        asked-probed/ask_narrated.haro  1 stops: 1 kept  (… s)
KEPT        asked-probed/average_narrated.haro  1 stops: 1 kept  (… s)
owned 2 tours, run 2 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 5 owned, 0 mentioned, 4 reached (three figures, never summed)
  graph incomplete: 1 node(s) dispatching by a name built at run time; the first: Ask (prices.haro); a selection from it takes every tour
  ladder: 4 exemplified, 0 observed, 1 named, of 5 owned
…
```

Both tours, Testoor's name for a test while it runs it, are `KEPT`: each ran to its end with its claim true. Read the two lines that begin with `graph`. The probes saw four of the five functions run: `owned` counts the functions of the graph, `reached` those that the probes saw run, and `mentioned` those that a tour's code names and no tour runs. `graph incomplete` repeats what the record of the graph says, and what follows from it: a choice of tours made from this graph takes every tour (chapter 21). The other lines, which chapter 19 reads one by one, count the tests and their claims, and give each function a grade.

## The graph, checked against the run

Write Testoor's account of the run into a file, for the next command. `--json` asks for the record in JSON, a format of text for data (chapter 16). The sign `>` has two uses in this command: at the start of the line, it is the sign before a command, which you do not type; near the end, `> asked-probed.run.json`, it sends what Testoor prints into the file named after it, so the screen shows nothing.

```run
> testoor walk asked-probed --graph asked-probed.graph.json --ladder --json > asked-probed.run.json
```

`testoor recall` compares the two records: the functions that each tour ran, as the probes saw them, and the functions that the graph says the tour can reach. A tour can reach the functions that its code names, and every function that those call, on the graph. It writes its own record in JSON, which names itself at its start: a record of Testoor, which Testoor calls a logbook, of the kind `recall`. And it writes a line for a person. In what it prints, `…` stands for parts of the line left out.

```run err
> testoor recall asked-probed.run.json --graph asked-probed.graph.json
{"testoor":"logbook","kind":"recall",…"entries":[{"id":"Largest","callers":1,"tours":1}],"tours":[{"file":"asked-probed/ask_narrated.haro","ran":2,"bound":1,"open_ran":1,"entries":["Largest"],"missed":["Largest"]},{"file":"asked-probed/average_narrated.haro","ran":2,"bound":2,"open_ran":0,"entries":[],"missed":[]}]}
testoor recall: 2 tour(s) ran 4 function(s) of the graph's 5, …; the graph is not complete, so impact selects every tour whatever these say: …
```

Read the record of the test of `Ask()`, the first tour.

| The part | What it says |
|---|---|
| `"ran":2` | the tour ran two functions: `Ask` and `Largest` |
| `"bound":1` | one of them, `Ask`, is among the functions that the graph says the tour can reach |
| `"open_ran":1` | the tour ran one open function, `Ask`, whose calls the graph cannot follow |
| `"missed":["Largest"]` | the tour ran `Largest`, which the graph does not reach from what the tour names |
| `"entries":["Largest"]` | and the run went into `Largest` by a call that the graph does not hold: none of `Largest`'s callers on the graph ran in this tour. This is the call that the graph did not show |

The second tour, the test of `Average()`, ran two functions, and the graph reaches both: `Average`, which its code names, and `Total`, which `Average` calls. Nothing is missed.

At the top, `entries` gives the same function for the whole run: `Largest`, which one function of the graph calls, `Receipt` (`"callers":1`), and which one tour entered by a call that the graph did not show (`"tours":1`). And the line for a person ends on what this means for a choice of tours. `impact` is the command of Testoor that chooses the tours that a change concerns (chapter 21): since the graph is not complete, it chooses every tour, whatever the comparison says.

What is the comparison for, then? It names two functions: `Ask`, where the graph cannot see, and `Largest`, which the run reached through it. A team that reads them can write the call with the function's name, as `Receipt()` does, and the graph is complete again; the choice of tours after a change then narrows again.

## The choices of the design

Testoor does not guess which function a name built while the program runs calls. A guess could leave out the one function that it got wrong, and a choice of tours made from it would leave out a tour with it. Testoor's record of the graph says that it is not complete, and why, and every choice made from it takes every tour (chapter 21).

Testoor does not take the run as the graph. A run shows the calls that one run made, with its inputs: `Ask("Total", …)` calls another function than `Ask("Largest", …)`. Testoor keeps the two records apart, and compares them.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Testoor keeps earlier runs with the output that a person once checked as right, and each time its program is built again from its code, it must print that output again exactly. Among them are two graphs in which a function calls by a name built while the program runs and is left open, and a comparison of a run with its graph in which a tour ran beyond what its names reach. A test of Testoor's core, the main part of its program, checks the comparison: "A TOUR RUNS WHAT ITS NAMES REACH, AND WHAT IT RAN BEYOND THAT IS MISSED: the entry is the one no ran caller calls". All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code.

The comparison was also run on Softanza's library itself, on 27 November 2026, with 47 of its tests (Testoor's protocol, the document that describes its records, version 3, section 6.10). Of the pairs of a tour and a function that it ran, 839 went through a call that the library's graph does not hold: in each, a function was called by a name built while the library ran, or by the name of a method that the graph cannot follow. So the library's graph says that it is not complete.

## Where the usual way is better

A profiler such as cProfile notes every call that a run makes, the function that called with the function called, and the time spent in each function; Testoor's probe notes that a function ran, once, and not who called it. And a profiler runs on the program as it is, where Testoor's probe needs a copy and a second run of the tests.

## What is built, what is designed

Haro marks each function that calls by a name built while the program runs, with `haro graph`, and Testoor's record of the graph then says that it is not complete, and why, with `testoor graph`. After a run of a copy with its probes, Testoor lists each function that a tour ran beyond what the graph says it can reach, entered by a call that the graph did not show, with `testoor recall`. The runs of this chapter show it.

Designed means that a document describes a thing before its code is written. In Haro, a rule on such a function is designed: a refinement, a change proposed to a program (chapter 2), may not change the code inside a function that calls by a name built while the program runs, and Haro's court, the program in Haro that checks a proposed change, says so when it refuses one (Haro's design of the code graph, section 3.5).

Each call that the graph did not show, written with the function that made it, is the next thing to build: a probe that writes the function that called as well as the function called.

## Try it yourself

Add to the folder `asked` a test of `Ask()` that asks for `"Average"`, with the prices 4, 10 and 7. Before you run it, read the graph and say which functions the tour will run, and which of them `recall` will list as entries. Probe a new copy, with `--into asked-probed-2`, run it, and compare.

Then something that the record leaves to you, and which is the next thing to build. `recall` names the function that a run entered, and not the function that called it. In your new test, the run enters `Average`; read the code of `Ask()` and of your test, and write down which function made that call.

The next chapter uses the graph to choose the tours that a change concerns, and shows what an open function does to that choice.
