---
id: the-paths-that-a-tour-takes
part: 4
number: 19
title: The paths that a tour takes
subject: the functions that the tours ran
says: "Each step of a tour calls functions, which call others: these calls make a path on the graph; Testoor lists the functions on the paths that the tours took and names each function that no tour ran, where a measure of coverage usually gives a percentage, the share of the lines of code that ran."
stage:
  built: "Testoor makes a copy of a program with a probe in each function (testoor probe --into), runs the tours on the copy, lists for each tour the functions that it ran, and names each function that no tour ran, with the functions that call it (testoor walk --graph, testoor report); every run of this chapter"
  designed: "in Haro, one gate over every change of a program (Haro's tenth principle)"
  next: "each path written call by call, from the function that calls to the function called: the probe writes the first call to each function; in Haro, the gate's stage of evidence fed by Testoor's record (chapter 2; the plan for Testoor on Haro, phase 6)"
status: draft
---

This chapter is about the functions that a program's tests ran. I show how Testoor, this book's testing framework, lists the functions on the paths that the tests took, and names each function that no test ran. A test is a small program that runs another program and checks its results, and Testoor calls a test a tour while it runs it. A function is a named piece of a program's code, and one function calls another when it asks it for its result: `Average()` asks `Total()` for a total. So a tour of `Average()` runs `Average()`, then `Total()`: on the graph of the program, its functions drawn as dots and its calls as lines (chapter 18), these calls make a path. The program and its tests are written in Haro, the programming language of Softanza, the platform with which this book's programs are built.

## What is usually done

Teams of programmers measure what their tests ran with a coverage tool: it notes each line of the program that a test ran, and gives the share of the lines that ran, as a percentage. coverage.py, the coverage tool for programs written in the programming language Python, prints a table with one row for each file and a percentage on each row, and a total at the bottom; asked for it, it also prints the numbers of the lines that no test ran. A team can ask coverage.py to refuse a run whose total falls below a share that the team chose, such as 80 per cent.

The percentage is the number that such a rule names. It counts lines, and a function that no test ran shows as lines missing in the row of its file.

## The principle of this chapter

**Each step of a tour calls functions, which call others: these calls make a path on the graph; Testoor lists the functions on the paths that the tours took and names each function that no tour ran, where a measure of coverage usually gives a percentage, the share of the lines of code that ran.**

::: figure ch19-paths
A tour's calls make a path on the graph; Testoor lists the functions on the paths and names each function that no tour ran.
:::

## Before the first command

This chapter works where chapter 18 does: in the working folder of chapter 9, Haro's folder `spike` with this book's examples, where the folder `shop` holds the program of four functions and two tests of it. Haro and Testoor must be installed, as chapter 9 shows. In a command window opened there, type each command that follows the sign `>`, without the sign. The note under each run gives its day and the commit, one saved state of Haro's files, that it used.

## Two tests of the program

The program in the folder `shop` has four functions: `Total()` gives the total of a list of prices, `Largest()` the largest price, `Average()` their average, which it asks `Total()` for, and `Receipt()` a line of text with the total and the largest price, which it asks `Total()` and `Largest()` for. The folder holds two tests of it. Read them first.

```file shop/average_narrated.haro
```

```file shop/largest_narrated.haro
```

`load` brings in the code of another file: here the program, `prices.haro`, and `narrated.haro`, the file of the functions that write a test, from the folder `first-test`; `..` means the folder that holds this one. `Scenario` opens a step of the test, and `Then` makes a claim, a statement of the result that the program must give: its text, the result that the program gives, and the result expected.

Run them. `testoor walk shop` runs every test of the folder `shop`. `--prose` is an option, a word that begins with `--` and changes what a command does: it asks for Testoor's account of the run as text for a person. In what Testoor prints, `(… s)` is a time in seconds, and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

```run
> testoor walk shop --prose
KEPT        shop/average_narrated.haro  1 stops: 1 kept  (… s)
KEPT        shop/largest_narrated.haro  1 stops: 1 kept  (… s)
owned 2 tours, run 2 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
```

Both tests passed: `KEPT`, on the line of a tour, says that it ran to its end with each of its claims true, and each tour has one step, which Testoor's account calls a stop. `owned 2 tours, run 2` gives two counts, never added together: the tests that the run was asked to run, and the tests that Testoor started. The line `claims` counts the claims by verdict (chapter 13): two were true, and none had another result, `diverged`, none was left unreached by a run that stopped, `unreached`, and none could not be judged, `unjudged`.

Which functions did the tests run? Testoor's account does not say: it judges claims. The graph of chapter 18 lets you guess. To know, the run must be watched.

## A probe in each function

Testoor watches a run with a probe: a call placed at the start of each function, which writes the function's name in a file the first time that the function runs. A probe changes the program's files, so it belongs in a copy. Haro's working folder is a repository: a folder in which a program called Git keeps files with the history of every change. Testoor refuses to place probes in a repository, so that no probe enters a file that a team keeps; with `--into`, it makes the copy itself. `testoor probe shop` places the probes; `--into shop-probed` asks Testoor to copy the folder `shop` into a new folder, `shop-probed`, and to place the probes in the copy; `--out` names the file of the copy's graph.

```run err
> testoor probe shop --into shop-probed --out shop-probed.graph.json
testoor probe: shop copied into shop-probed, 3 file(s)
testoor probe: 3 file(s), 4 function(s) and method(s) probed; the record holds 4 node(s), complete
```

Testoor copied the three files of the folder, placed a probe in each of the four functions, and wrote the record of the copy's graph: four dots, which the record calls nodes, and a record that is complete, since it holds every call that the program can make (chapter 18). Here is the start of `Total()` in the copy.

```file shop-probed/prices.haro 3-5
```

`func Total(vPrices)` begins the function `Total()`; `nT = 0` gives its total a first value, 0, and `nLen = Len(vPrices)` gives the name `nLen` the number of prices, the first letter of a name saying what it holds, `n` a number and `v` a list. `TestoorProbeHit(1)` is the probe of `Total()`, the first function: it stands before the first line of the function's own work, on the same line, so that no line of the file moves and every line keeps its number. The file of the copy also gains a last line, which loads `_testoor_probe.haro`, the file that Testoor wrote into the copy and in which `TestoorProbeHit()` is written. Your folder `shop` is as it was.

## The functions that each tour ran

Now run the tests of the copy, with the copy's graph. `--graph` gives the run the record of the graph, so that Testoor joins what the probes wrote to the dots of the graph. `--ladder` asks Testoor to give each function a grade, which the next commands read.

```run
> testoor walk shop-probed --graph shop-probed.graph.json --ladder --prose
KEPT        shop-probed/average_narrated.haro  1 stops: 1 kept  (… s)
KEPT        shop-probed/largest_narrated.haro  1 stops: 1 kept  (… s)
owned 2 tours, run 2 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 3 reached (three figures, never summed)
  ladder: 3 exemplified, 0 observed, 1 named, of 4 owned
…
```

The same two lines, `KEPT` for each tour: the probes changed no result. And two lines more. Read them.

| The line | What it says |
|---|---|
| `graph: 4 owned` | the graph holds four functions |
| `0 mentioned` | a function is mentioned when a tour's code names it and no tour runs it; there is none here |
| `3 reached` | the probes saw three functions run: the tours reached them |
| `(three figures, never summed)` | three counts of different things, so they are not added together |
| `ladder: 3 exemplified, 0 observed, 1 named, of 4 owned` | a grade for each of the four functions, the subject of Part VI. `exemplified`: a tour that ran to its end with all its claims true ran it, three functions; `observed`: only tours whose claims were not all true ran it, none; `named`: no tour ran it, and the graph only names it, one function |

Three of the four. Which three, and which tour ran each? The account that Testoor writes for a program, in JSON, says which. Write it into a file: `--json` asks for the record in JSON, a format of text for data (chapter 16), and `>` at the end of the command sends what Testoor prints into the file named after it, so the screen shows nothing.

```run
> testoor walk shop-probed --graph shop-probed.graph.json --ladder --json > shop-probed.run.json
```

This book draws the graph with what the record of the run says.

::: plate The functions that the two tours ran
```graph shop-probed.graph.json shop-probed.run.json
```
:::

The path of the test of `Average()` goes from `Average` to `Total`: two dots, filled. The path of the test of `Largest()` is one dot, `Largest`. `Receipt` is empty: no tour ran it.

## What no tour ran

`testoor report` writes, from the record of the run and the record of the graph, a report for a person: what the tours ran, function by function. Its first section counts the functions at each grade; read its second and fourth sections here.

```run
> testoor report shop-probed.run.json --graph shop-probed.graph.json
# Evidence report: shop-probed
…
## 2. What no tour ran
…
| function | file | line | called by | owed or capped |
|---|---|---:|---|---|
| Receipt | prices.haro | 27 | no function of the graph | owed |
…
## 4. The tours
…
| tour | state | kept | diverged | unreached | unjudged | functions run |
|---|---|---:|---:|---:|---:|---:|
| shop-probed/average_narrated.haro | kept | 1 | 0 | 0 | 0 | 2 |
| shop-probed/largest_narrated.haro | kept | 1 | 0 | 0 | 0 | 1 |
…
```

The report is written in Markdown, a format of text in which `#` begins a title and `|` separates the columns of a table. Read its two tables.

| The row | What it says |
|---|---|
| `Receipt`, `prices.haro`, `27` | the function that no tour ran, its file, and the line on which it begins |
| `no function of the graph` | the functions that call it: none, so only a test of `Receipt()` itself runs it |
| `owed or capped`, `owed` | the graph holds every call that `Receipt()` makes, so a test of it can check it as far as its calls go: the report says that such a test is owed to it. A function is `capped` when its calls pass through a function whose calls the graph cannot follow, which chapter 20 shows |
| `average_narrated.haro`, `kept`, … `2` | the tour of `Average()`: its claim was true, and it ran two functions |
| `largest_narrated.haro`, `kept`, … `1` | the tour of `Largest()`: one function |

The report names `Receipt()`, the function that no tour ran, with its line and its callers. A percentage of the lines that ran would have given one number for the whole program, and `Receipt()` would have been in it as one line among the others.

## The choices of the design

Testoor gives no percentage of the program that the tours ran. A percentage says how much and not what: two runs that leave out two different functions can give the same number. Testoor names each function that no tour ran.

Testoor does not place the probes in a folder that Git keeps, where a team's own files are. A probe changes a file, and a change that a test makes to the program it tests must never reach the program that the team uses. Testoor refuses such a folder, such as Haro's (chapter 9), unless it makes the copy itself, with `--into`; a folder that no repository holds is probed where it stands, as a copy that its owner made.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Testoor keeps earlier runs with the output that a person once checked as right, and each time its program is built again from its code, it must print that output again exactly. Among them are a program with a probe placed in each function and no line moved, and two reports: one of a small program, and one with a function that no tour ran and others whose calls the graph cannot follow. A test of Testoor's core, the main part of its program, checks the copy that `--into` makes: every file but the history of a repository, never inside the folder that it copies, never over a folder that holds files. All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

A coverage tool counts the lines that ran inside each function: a function whose test runs one branch of an `if`, one of its two groups of lines, shows its other branch as lines that did not run. Testoor's probe notes that a function ran, and not which of its lines. And a percentage is one number, easy to follow from one week to the next.

## What is built, what is designed

Testoor makes a copy of a program with a probe in each function, with `testoor probe --into`, runs the tours on the copy, lists for each tour the functions that it ran, and names each function that no tour ran, with the functions that call it, with `testoor walk --graph` and `testoor report`. The runs of this chapter show it.

A gate is the check that a change to a program must pass before the change is kept (chapter 2). Designed means that a document describes a thing before its code is written. In Haro, one gate over every change is designed: it is Haro's tenth principle (chapter 2), and its stages check the change against the rules that the program's authors wrote for the value it changes. One more stage, which would read Testoor's record and refuse a change that its tests do not support, is the next thing to build: the plan for Testoor on Haro, a document of Softanza's library on what Testoor takes from Haro, gives it as its sixth step.

Each path written call by call, from the function that calls to the function called, is the next thing to build as well: the probe writes the first call to each function.

## Try it yourself

Write the test that the report asks for: a test of `Receipt()` in the folder `shop`, which claims that the receipt of 4, 10 and 6 is `"total 20, largest 10"`. Probe a new copy, with `--into shop-probed-2` and `--out shop-probed-2.graph.json`, run it, and write its report. How many functions does each tour run now, and what does the second section say?

Then a question that the report leaves open. `Receipt()` runs `Total()`, and the test of `Average()` runs it too. Is `Total()` tested twice as well? Write down what each tour claims of `Total()`'s result, and decide.

The next chapter shows a program whose graph cannot see one of its calls, and how a run shows the call that the graph missed.
