---
id: testoor-in-your-team
part: 11
number: 50
title: Testoor in your team
subject: how a team that has tests already begins to use Testoor
says: "On the first day a team runs the tests it has as tours; in the following weeks it chooses the grade that it requires, makes Testoor run at each change to the program, and asks for a higher grade on the code where a mistake would cost most, such as the code that handles money."
stage:
  built: "testoor run starts a test that prints none of Testoor's lines and records how it ended, finished without a claim or broken; a manifest states the evidence that a run must give, a number of claims kept and a grade for each function that a change reaches, and the run gives back 1 when it is not met; testoor impact --diff reads a change as Git prints it and writes what the change reaches; testoor run --impact gives that record to the run (Testoor's protocol, version 2, section 6, and version 3, sections 5 and 6.7); every run of this chapter"
  designed: "the evidence that a team requires chosen by Testoor from who proposed the change and what the change touches, where the team writes it in a manifest today (Testoor's protocol, version 3, section 6.22)"
  next: "a team's rules for its evidence written once, in a small language declared in Haro, and read by every run (chapter 44)"
status: draft
---

This chapter follows a team that has a program and its tests, and begins to use Testoor. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs; this part of the book uses it on programs that owe nothing to Softanza. Testoor calls one run of a test a tour, and a result that a test says must come a claim. It gives each function of a program a grade, which says how strong the evidence for that function is (chapter 27).

The team of this chapter writes Python, a programming language that was not made by Softanza. Its program is the shop of chapter 49: four functions on a list of prices. I follow the team from its first day to the day when its server, the computer that checks each change before the change joins the program, refuses a change.

## What is usually done

A team that takes a new testing tool usually rewrites its tests for it, and puts the day of the change far away, since the rewriting pays nothing until it ends. And a team that requires something of its tests usually requires one number for the whole program, such as eight lines of ten run by a test. The code that handles money and the code that prints a greeting are held to the same number.

## The principle of this chapter

**On the first day a team runs the tests it has as tours; in the following weeks it chooses the grade that it requires, makes Testoor run at each change to the program, and asks for a higher grade on the code where a mistake would cost most, such as the code that handles money.**

## Before the first command

This chapter needs Testoor, which chapter 9 builds, and Python 3; it needs nothing of Haro, Softanza's programming language. Its files are in the folder `shop-python` of this book's examples, in the working folder of the book that chapter 9 makes. Type each command in a command window opened in that working folder, without the sign `>` that the page puts before it. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out, and, alone on a line, for lines left out.

## Day one: the tests that the team has

The team has three tests, written long before it heard of Testoor. Each is a small Python program. `assert` is Python's word for a check: when the check is false, Python stops the program with an error.

```file shop-python/check_receipt.py
```

The two others are alike: `check_total.py` checks the total of three prices, and `check_empty.py` checks that the largest price of an empty list is 0. None prints a line of Testoor.

On the first day, the team changes none of them. It writes a manifest, a list of tests in JSON, a format of text for data: for each test, its file, the command that starts it, `argv`, and the folder in which to start it, `cwd` (chapter 48).

```file shop-python/day1.json
```

`testoor run` starts each test of a manifest; `--prose` asks for the record as text for a person.

```run
> testoor run shop-python/day1.json --prose
UNJUDGED    shop-python/check_total.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
UNJUDGED    shop-python/check_receipt.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
BROKE       shop-python/check_empty.py  1 stops: 0 kept  seed …  (… s)
    unjudged  (the tour)  (… s)
owned 3 tours, run 3 (two figures, never summed)
  claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged
  tours: 2 finished, 0 finished-timed, 0 not-started, 1 broke, 0 hung, 0 unreadable
…
exit 1
```

| The line | What it says |
|---|---|
| `UNJUDGED` | the test ran to its end without an error, and made no claim that Testoor can read. Testoor does not call it passed: it did not judge it |
| `BROKE` | the test stopped with an error. `seed …` is the number that Testoor drew for the run (chapter 24) |
| `claims: 0 kept, …` | no claim at all: these tests check, and say nothing of what they check |
| `tours: 2 finished, … 1 broke` | how the three tests ended |
| `exit 1` | the number that the command gives back when it ends: 1, since a test broke |

On its first day, with no test changed, the team has one record of all its tests, in the words of every record in this book. And it has a finding: `check_empty.py` broke. The program's `largest` stops with an error on an empty list, as in chapter 48. The team had this test before; what is new is a record that says `BROKE` and a command that gives back 1.

## The first weeks: one line, then claims

The team does not rewrite its tests in a week. It does two things, a test at a time.

The first costs one line. The file `testoor_lines.py` of chapter 49 holds a watcher, which prints the name of each function of the program that a test runs. A test that brings the file in tells Testoor which functions it runs, though it makes no claim. Save `check_receipt.py` with that line at its top.

```save shop-python/check_receipt.py
import testoor_lines
from shop import receipt

assert receipt([4, 10, 6]) == "total 20, largest 10"
print("receipt: fine")
```

The second costs more, and the team does it when it next works on a test: it writes the test's checks as claims. The folder holds two tests written so, `average_test.py` and `largest_test.py`, which chapter 49 reads.

Testoor also needs the program's graph, the drawing in which each function is a dot and each call a line. Chapter 49 makes it in two commands: a tool of the team prints the functions and the calls, and Testoor writes its record of them.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

## The grade that the team requires

A team that only reads records can forget to read them. So the team writes down what a run must give, and lets the run refuse. It writes it in the manifest, under the word `evidence`.

```file shop-python/required.json
```

| The part | What it says |
|---|---|
| `"by":"the team's server"` | who starts the run |
| `"posture":"human"` and `"tier":"normal"` | two labels that the team writes and the record repeats: who proposed the change, here a person, and how much a mistake in this code would cost, here the ordinary amount |
| `"floor"` | the least that the run must give |
| `"min_kept":2` | at least two claims kept |
| `"min_grade":"observed","over":"impact"` | each function that the change reaches must have the grade `observed` or a higher one: a test ran it |

For a program in another language than Haro, Testoor gives three grades (chapter 49). `named`: no test ran the function. `observed`: a test ran it. `exemplified`: a test that kept its claims and ran to its end ran it.

## At each change

The floor speaks of the functions that a change reaches, so each run needs to know the change. Git, a program that keeps a program's files with the history of every change, prints a change as the lines removed and the lines added, a form called a diff. Here is a change to `total`, as Git prints it.

```file shop-python/total.diff
```

`testoor impact` reads the diff with the graph and writes what the change reaches (chapter 21). `--diff` names the file of the diff, `--tours` the folder of the tests and `--suffix` the end of a test's file name. The sign `>` near the end sends the record into a file.

```run err
> testoor impact shop-python.graph.json --diff shop-python/total.diff --tours shop-python --suffix _test.py > shop-python.impact.json
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

The change reaches three functions: `total`, and its two callers, `average` and `receipt`. Now the run. `--graph` gives it the graph, `--impact` the record of what the change reaches, and `--ladder` asks for the grades.

```run
> testoor run shop-python/required.json --graph shop-python.graph.json --impact shop-python.impact.json --ladder --prose
KEPT        shop-python/average_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/largest_test.py  1 stops: 1 kept  (… s)
UNJUDGED    shop-python/check_receipt.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
owned 3 tours, run 3 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 4 reached (three figures, never summed)
  ladder: 3 exemplified, 1 observed, 0 named, of 4 owned
  evidence: met -- 2 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 0 of 3 nodes in the impact set below observed (posture human, tier normal)
…
exit 0
```

Read the line `evidence`. `met`: the run gave what the floor requires. Two claims are kept, and of the three functions that the change reaches, which the line calls `nodes in the impact set`, none is below `observed`. The line `ladder` says where each function stands: three are `exemplified`, and one, `receipt`, is `observed`, since the old test that runs it makes no claim. The command gives back 0.

These three commands, the graph, the reach of the change and the run, are what the team's server runs at each change. A server that checks changes can run a command and read the number that it gives back: 0 lets the change join the program, 1 refuses it. The record of the reach also lists, under `selected`, the files of tests whose text names a function that the change reaches, among the files whose names end in `_test.py`; a team whose tests take an hour runs those first.

## A higher grade for the code that handles money

`receipt` writes the total that a customer pays. For a change that reaches it, the team wants more than a test that ran: it wants a claim that held. It writes a second manifest for such changes, with a higher floor.

```file shop-python/money.json 1-2
```

`"tier":"critical"` is the team's label for code where a mistake costs most, and the floor asks for `exemplified`. The tests are the same three. Run it for the same change.

```run
> testoor run shop-python/money.json --graph shop-python.graph.json --impact shop-python.impact.json --prose
…
  evidence: NOT MET -- receipt is observed, below the floor's min_grade exemplified; 2 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 1 of 3 nodes in the impact set below exemplified (posture human, tier critical)
…
exit 1
```

`NOT MET`, and the reason first: `receipt is observed, below the floor's min_grade exemplified`. Every test ended well and no claim is false. The run gives back 1 all the same, and the server refuses the change: the change reaches the code that handles money, and no claim was ever made about that code.

The answer is the work that the team had put off: write the old test's check as a claim. Save the test again, under the same name.

```save shop-python/check_receipt.py
from testoor_lines import plan, stop, check
from shop import receipt

plan(1)
stop("Three prices")
check("their receipt is total 20, largest 10", receipt([4, 10, 6]) == "total 20, largest 10")
```

```run
> testoor run shop-python/money.json --graph shop-python.graph.json --impact shop-python.impact.json --prose
KEPT        shop-python/average_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/largest_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/check_receipt.py  1 stops: 1 kept  (… s)
…
  evidence: met -- 3 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 0 of 3 nodes in the impact set below exemplified (posture human, tier critical)
…
exit 0
```

Three claims kept, no function of the reach below `exemplified`, and 0. The floor did what a rule in a document does not: it named the function, said what was missing, and refused until a person wrote the claim.

## What I chose not to do

I refused to ask a team to rewrite its tests before its first run. A test that prints none of Testoor's lines is started, and recorded by how it ended.

I refused to call such a test passed. `UNJUDGED` says the truth of it: it ended without an error, and Testoor judged nothing.

I refused one number for a whole program. The floor is asked of the functions that a change reaches, and a team writes a higher one for the code where a mistake would cost most.

I refused to let a floor be met without looking. A floor that asks for a grade, given to a run that carries no record of what the change reaches, is not met, and the line says so.

## The tests behind this chapter

Testoor keeps earlier runs with the output that a person once checked as right, and must print that output again each time its program is built from its code (chapter 33). Among them are runs with a floor: one met, one not met for a claim that was false, and those that ask for a grade over what a change reaches, with a function below the grade and a function that no grade above `exemplified` can be claimed for. The 207 tests of Testoor's core, the main part of its program, passed on 20 December 2026, at commit bfb469ef6 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

One number for the whole program is easy to explain and easy to compare from month to month. A floor for each kind of code asks the team to decide which code handles money, and to keep that decision true as the program changes. For a small program whose every function matters as much as the next, one manifest and one floor are enough.

## What is built, what is designed

Everything that this chapter runs is built: a test with none of Testoor's lines recorded by how it ended; a floor in a manifest, with a number of claims kept and a grade over what a change reaches; the reach of a change read from a diff; and the option `--impact`, which gives that record to a run. I added this option while I wrote this chapter, so that a team's server needs no program of its own between the two commands.

The team of this chapter chooses its floor by writing one manifest or the other. Part X shows what is built for a refinement, a change proposed to a value that a program reads, in a program written in Haro: Testoor's gate chooses what to require from who proposed the change and what the change touches (chapter 44). The same choice for a run started from a manifest is designed.

What is built next is the team's rules written once, in a small language declared in Haro, and read by every run (chapter 44).

## Try it yourself

Run `shop-python/required.json` with the graph and the record of the change before you save the first `check_receipt.py`, the one with the watcher's line. Before you run it, write down the grade of `receipt` and the first words of the line `evidence`. Then run it.

Then a question for you: your team has a hundred old tests, and an hour to spend. Which does more for the next change to the code that handles money: the watcher's line in each of the hundred, or claims in the five tests that run that code?

The next chapter puts Testoor beside the testing tools that a team keeps.
