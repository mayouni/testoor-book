---
id: testoor-in-your-team
part: 11
number: 50
title: Testoor in your team
subject: how a team that has tests already begins to use Testoor
says: "On the first day a team runs the tests it has as tours; in the following weeks it chooses the grade that it requires, makes Testoor run at each change to the program, and asks for a higher grade on the code where a mistake would cost most, such as the code that handles money."
stage:
  built: "testoor run starts a test that prints none of Testoor's lines and records how it ended, without a claim or broken; a manifest names the tests that a run leaves out, and the record lists them; a manifest states the evidence that a run must give, a number of claims kept and a grade for each function that a change reaches, and the run gives back 1 when it is not met; testoor impact --diff reads a change as Git prints it and writes what the change reaches; testoor run --impact gives that record to the run (Testoor's protocol, version 2, section 6, and version 3, sections 5 and 6.7); every run of this chapter"
  designed: "for a run started from a manifest, the floor chosen by Testoor from who proposed the change and how much a mistake would cost, where the team writes the floor itself today (Testoor's protocol, version 2, section 11)"
  next: "an option --out on testoor run, so that a server's script writes the record into a file without the sign > of its command window (Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter follows a team that has a program and its tests, and begins to use Testoor. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs; this part of the book uses it on programs written without Softanza. Testoor calls one run of a test a tour. A claim is a result that a test says must come. Testoor gives each function of a program a grade, which says how strong the evidence for that function is (chapter 27).

The team of this chapter writes Python, a programming language that was not made by Softanza. Its program is the shop of chapter 49: four functions on a list of prices. I follow the team from its first day to the day when its server, the computer that checks each change before the change joins the program, refuses a change.

## What is usually done

A team that takes a new testing tool usually writes its tests again for that tool. The work brings nothing until the last test is written again, so the team delays it. And a team that requires something of its tests usually requires one number for the whole program, such as eight lines of every ten run by a test. The same number is asked of the code that handles money and of the code that prints a greeting.

## The principle of this chapter

**On the first day a team runs the tests it has as tours; in the following weeks it chooses the grade that it requires, makes Testoor run at each change to the program, and asks for a higher grade on the code where a mistake would cost most, such as the code that handles money.**

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, with this book's examples copied into it, among them the folder `shop-python`. The chapter needs Testoor, which chapter 9 builds, and Python 3. It uses nothing of Haro, Softanza's programming language: any folder that holds `shop-python` serves as well. Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it; a sign `>` inside a command is typed, and sends what the command prints into the file named after it. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out, and, alone on a line, for lines left out.

## Day one: the tests that the team has

The team has three tests, written long before it heard of Testoor. Each is a small Python program. `assert` is Python's word for a check: when the check is false, Python halts the program with an error.

```file shop-python/check_receipt.py
```

The two others are written in the same way: `check_total.py` checks the total of three prices, and `check_empty.py` checks that the largest price of an empty list is 0. None prints a line of Testoor.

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
| `1 stops: 0 kept` and `unjudged  (the tour)` | Testoor's printed word for a part of a test is `stop`. A test that names no part of its own is counted as one, which Testoor calls `(the tour)`; no claim in it is true, since it makes none |
| `(… s)` | a time in seconds |
| `BROKE` | the test halted with an error. `seed …` is a number that Testoor draws for each run and gives to the test, for tests that make random choices; it prints the number when a test did not go well |
| `owned 3 tours, run 3` | three tests in the manifest, three tests started; Testoor prints the two numbers apart |
| `claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged` | the claims by verdict: true; with a result different from the one expected; not reached; not judged. There is no claim at all: these tests check, and print nothing of what they check |
| `tours: 2 finished, … 1 broke, …` | how the three tests ended; the other words count tests that ended in other ways, none here |
| `exit 1` | the exit code, the number that the command gives back when it ends: 1, since a test broke |

On its first day, with no test changed, the team has one record of all its tests, written in the same words as every record of this book. And it has a finding: `check_empty.py` broke. The program's `largest` halts with an error on an empty list. The team had this test before. What is new is a record that says `BROKE`, and a command that gives back 1.

The team must decide what the largest price of an empty list is, and that decision belongs to the people who know the shop. Until they decide, the team keeps the test and leaves it out of its runs by name, as the next manifests do: each record then says, on its last lines, which test was left out.

## The first weeks: one line, then claims

The team does not write its tests again in a week. It does two things, one test at a time.

The first is one line in a test. The file `testoor_lines.py`, which chapter 49 prints, holds a watcher: it prints the name of each function of the program that a test runs. A test that loads the file tells Testoor which functions it runs, though it makes no claim. Save `check_receipt.py` again with that line at its top.

```save shop-python/check_receipt.py
import testoor_lines
from shop import receipt

assert receipt([4, 10, 6]) == "total 20, largest 10"
print("receipt: fine")
```

The second is more work, and the team does it when it next changes a test: it writes the test's checks as claims. The folder holds two tests written so, `average_test.py`, which chapter 49 prints, and `largest_test.py`. The file `check_total.py` waits for its turn, unchanged.

Testoor also needs the program's graph, the record of the program's functions and of the calls between them. Chapter 49 makes it in two commands: a tool of the team, `graph_lines.py`, which chapter 49 prints, lists the functions and the calls, and Testoor writes its record of them.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which Testoor calls nodes, and three calls, which it calls edges. `complete` means that the graph holds every call of the program, on the statement of the team's tool (chapter 49).

## The grade that the team requires

A team that only reads records can forget to read them. So the team writes down what a run must give, and lets the run refuse. It writes it in the manifest, under the word `evidence`.

```file shop-python/required.json
```

| The part | What it says |
|---|---|
| `"by":"the team's server"` | who starts the run |
| `"posture":"trusted"` and `"tier":"2"` | two labels that the team writes and the record repeats; they change no verdict here. The posture says where a change comes from: `trusted`, the people of the team. The tier is the team's number for how much a mistake in this code would cost; chapter 44 uses both words in this way |
| `"floor"` | the least that the run must give |
| `"min_kept":2` | at least two claims kept |
| `"min_grade":"observed","over":"impact"` | each function that the change reaches must have the grade `observed` or a higher one |
| `"tours"` | the tests to start: the two that make claims, and two of the three old ones |
| `"skipped"` | the test left out by name: `check_empty.py`, which broke on day one |

For a program such as this one, Testoor gives three grades (chapter 49), from the lowest to the highest. `named`: no test told Testoor that it ran the function. `observed`: a test ran it. `exemplified`: a test ran it, and that test went well: it kept at least one claim, none of its claims was false or not reached, and it ran to its end.

## At each change

The floor is asked of the functions that a change reaches, so each run needs to know the change. Git, a program that keeps a program's files with the history of every change, prints a change as the lines removed and the lines added, a form called a diff. The team's server gets the diff of a change with the command `git diff`, sent into a file. Here is the file for a change to one line of `total`.

```file shop-python/total.diff
```

The line that begins with `-` is removed, and the line that begins with `+` is added; the other lines of the program are there to show where.

`testoor impact` reads the diff with the graph and writes what the change reaches (chapter 21). `--diff` names the file of the diff, `--tours` the folder of the tests, and `--suffix` the end of a test's file name.

```run err
> testoor impact shop-python.graph.json --diff shop-python/total.diff --tours shop-python --suffix _test.py > shop-python.impact.json
testoor impact: selected 2 of 3 tours; the change reaches 3 node(s) by calls the compiler bound, …
```

The change reaches three functions: `total`, and the two that call it, `average` and `receipt`. `by calls the compiler bound` is a phrase written for Haro; here it means the calls that the team's tool read in the program. `selected 2 of 3 tours` is the subject of chapter 49: of the three files of the folder whose names end in `_test.py`, two hold the name of a function that the change reaches.

Now the run. `--graph` gives it the graph, `--impact` the record of what the change reaches, and `--ladder` asks for the grades.

```run
> testoor run shop-python/required.json --graph shop-python.graph.json --impact shop-python.impact.json --ladder --prose
KEPT        shop-python/average_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/largest_test.py  1 stops: 1 kept  (… s)
UNJUDGED    shop-python/check_total.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
UNJUDGED    shop-python/check_receipt.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
owned 4 tours, run 4 (two figures, never summed)
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 4 reached (three figures, never summed)
  ladder: 3 exemplified, 1 observed, 0 named, of 4 owned
  evidence: met -- 2 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 0 of 3 nodes in the impact set below observed (posture trusted, tier 2)
…
  skipped by name: 1
    shop-python/check_empty.py
exit 0
```

`KEPT` says that a test ran to its end with its claims true. Read the four lines that are new.

| The line | What it says |
|---|---|
| `graph: 4 owned, 0 mentioned, 4 reached` | the graph has four functions, and the tests told Testoor that they ran all four; `mentioned` counts functions that a test's text names and no test runs |
| `ladder: 3 exemplified, 1 observed, 0 named` | the grades. Three functions were run by a test that went well. One was run, and by no such test: it is `receipt`, which only `check_receipt.py` runs, a test that makes no claim |
| `evidence: met -- …` | the run gave what the floor requires: two claims kept, and none of the three functions that the change reaches, which the line calls `nodes in the impact set`, is below `observed`. `routes walked` counts something that this chapter does not use |
| `skipped by name: 1` | the test left out, by its name: nobody can forget that it exists |

The command gives back 0.

These four commands are what the team's server runs at each change: the tool and `testoor graph` for the graph, `testoor impact` for what the change reaches, and `testoor run`. A server that checks changes can run commands and read the number that the last one gives back: 0 lets the change join the program, 1 refuses it.

## A higher grade for the code that handles money

`receipt` writes the total that a customer pays. For a change that reaches it, the team wants more than a test that ran. It wants a test that made a claim and kept it. It writes a second manifest for such changes, with a higher floor.

```file shop-python/money.json 1-2
```

`"tier":"3"` is the team's number for the code where a mistake would cost most, and the floor asks for `exemplified`. The rest of the manifest is the same: the same four tests, and the same test left out. The team's server uses this manifest when the record of the change names `receipt` in its `reach`, and the first one for every other change; that rule is the team's, written in its server's own script.

Run it for the same change.

```run
> testoor run shop-python/money.json --graph shop-python.graph.json --impact shop-python.impact.json --prose
…
  evidence: NOT MET -- receipt is observed, below the floor's min_grade exemplified; 2 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 1 of 3 nodes in the impact set below exemplified (posture trusted, tier 3)
…
exit 1
```

`NOT MET`, and the reason first: `receipt is observed, below the floor's min_grade exemplified`. Every test ended as before and no claim is false. The command gives back 1 all the same, and the server refuses the change: the change reaches the code that handles money, and the only test that runs that code makes no claim.

What the team does now is the work that it had delayed: it writes the old test's check as a claim. Save the test a third time, under the same name. `plan` prints the number of claims that the test will make, `stop` opens a part of the test with a title, and `check` prints a claim, with its words, as true or not (chapter 49).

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
UNJUDGED    shop-python/check_total.py  1 stops: 0 kept  (… s)
    unjudged  (the tour)  (… s)
KEPT        shop-python/check_receipt.py  1 stops: 1 kept  (… s)
…
  evidence: met -- 3 kept, 0 diverged, 0 unreached, 0 unjudged, 0 routes walked, 0 of 3 nodes in the impact set below exemplified (posture trusted, tier 3)
…
exit 0
```

Three claims kept, no function of the reach below `exemplified`, and the command gives back 0. A rule written in a document asks a person to remember it. The floor named the function, said what was missing, and refused the change until a person wrote the claim.

## What I chose not to do

I refused to ask a team to write its tests again before its first run. A test that prints none of Testoor's lines is started, and recorded by how it ended.

I refused to call such a test passed. `UNJUDGED` is the true word for it: it ended without an error, and Testoor judged nothing.

I refused one number for a whole program. The floor is asked of the functions that a change reaches, and a team writes a higher one for the code where a mistake would cost most.

I refused to let a test leave a run without a trace. A test left out is left out by name, and each record prints the name.

I refused to let a floor be met without looking. A floor that asks for a grade, given to a run that carries no record of what the change reaches, is not met.

## The tests behind this chapter

Testoor keeps earlier runs with the output that a person once checked as right, and must print that output again each time its own tests run (chapter 33). Among them are runs with a floor: one that is met, one that is not met because too few claims are kept, and two that ask for a grade over what a change reaches, one of them with a function below the grade. Tests of Testoor's core, the main part of its program, check the rest: a false claim refuses every floor, and a floor that asks for a grade is not met when the run carries no record of the change. The core's 210 tests passed on 20 December 2026, at commit 9656277c5 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

One number for the whole program is easy to explain and easy to compare from month to month. A floor for each kind of code asks the team to decide which code handles money, and to keep that decision true as the program changes. For a small program in which a mistake costs the same in every function, one manifest and one floor are enough.

## What is built, what is designed

Everything that this chapter runs is built: a test with none of Testoor's lines recorded by how it ended; a test left out by name; a floor in a manifest, with a number of claims kept and a grade over what a change reaches; the reach of a change read from a diff; and the option `--impact`, which gives that record to a run, so that a team's server needs no program of its own between the two commands.

One thing is designed, which means that Testoor's documents describe it and that it is not built. The team of this chapter chooses its floor by writing one manifest or the other. For a refinement, a change proposed to a value that a program written in Haro reads, Testoor's gate chooses what to require from who proposed the change and what the change touches (chapter 44). The same choice for a run started from a manifest is the designed thing.

What is built next is an option `--out` on `testoor run`, which names the file to write the record into, as `testoor graph` has: a server's script then needs no sign `>`.

## Try it yourself

Put the first text of `check_receipt.py` back, the one that this page prints under "Day one", with no line of Testoor. Before you run `shop-python/required.json` with the graph and the record of the change, as above, write down the grade of `receipt` and the first words of the line `evidence`. Then run it, and read the exit code.

Then a question for you: your team has a hundred old tests, and an hour to spend. Which does more for the next change to the code that handles money: the watcher's line in each of the hundred, or claims in the five tests that run that code?

The next chapter puts Testoor beside the testing tools that a team keeps.
