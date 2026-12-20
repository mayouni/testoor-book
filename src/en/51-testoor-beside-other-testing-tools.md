---
id: testoor-beside-other-testing-tools
part: 11
number: 51
title: Testoor beside other testing tools
subject: what Testoor does for each part of a usual testing tool, and how it works beside a tool that a team keeps
says: "Testing tools that programmers use every day, such as JUnit for programs written in Java and pytest for programs written in Python, Java and Python being two programming languages, have the same few parts: one runs the tests, one compares results, one measures how much of the code ran; this chapter says what Testoor does for each part, and shows Testoor working beside a tool that a team keeps."
stage:
  built: "testoor run starts a team's own testing tool as one test of a manifest, and judges the lines that 25 lines of the team print from that tool's results: each test of the tool becomes a claim, kept or not, in the same record as tests written for Testoor; a function run only by a test whose claim is false gets the grade observed, not exemplified (Testoor's protocol, version 1, sections 2 to 6, and version 3, section 2); every run of this chapter, on unittest, the testing tool that comes with Python"
  designed: "the same lines printed from the results of pytest and of JUnit, in the place that each tool gives for code of the team that receives each test's result"
  next: "for a test of the team's tool that fails, the two values that its comparison found, kept in Testoor's record beside the claim (chapter 14 shows it for a test written in Haro)"
status: draft
---

This chapter puts Testoor beside the testing tools that a team already uses. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs; this part of the book uses it on programs written in other languages than Haro, Softanza's programming language. Testoor calls one run of a test a tour, a part of a tour a step, and a result that a test says must come a claim.

A team that writes Python has a testing tool before it has Testoor. Chapter 50 ran such a team's oldest tests, which used no tool at all. This chapter takes a team whose tests are written for unittest, the testing tool that comes with Python, and keeps every one of them.

## What is usually done

The testing tools that programmers use every day are alike. JUnit serves programs written in Java, and pytest and unittest serve programs written in Python; Java and Python are two programming languages. Each tool has the same few parts.

| The part | What it does |
|---|---|
| A runner | finds the tests of a folder, starts each one, and counts those that passed and those that failed |
| Comparisons | functions that a test calls to compare a result with the one expected, such as `assertEqual` |
| A measure of the code that ran | often a second tool, which marks each line of the program that a test ran and gives a percentage |

A team that changes its tool rewrites its tests for the new one. And each tool reports in its own words, so a team with two tools reads two reports.

## The principle of this chapter

**Testing tools that programmers use every day, such as JUnit for programs written in Java and pytest for programs written in Python, Java and Python being two programming languages, have the same few parts: one runs the tests, one compares results, one measures how much of the code ran; this chapter says what Testoor does for each part, and shows Testoor working beside a tool that a team keeps.**

## Before the first command

This chapter needs Testoor, which chapter 9 builds, and Python 3, which brings unittest with it; it needs nothing of Haro. Its files are in the folder `shop-python` of this book's examples, in the working folder of the book that chapter 9 makes. Type each command in a command window opened in that working folder, without the sign `>` that the page puts before it. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out, and, alone on a line, for lines left out.

## The team's tests, in the team's tool

The program is the shop of chapter 49: `total`, `largest`, `average` and `receipt`, four functions on a list of prices. Its tests are written for unittest.

```file shop-python/shop_test.py
```

In unittest, a test is a function whose name begins with `test_`, written inside a class, a group of functions with a name. `assertEqual` is one of unittest's comparisons: it compares two values, and the test fails when they are different. There are four tests in two classes, `Totals` and `Largest`.

Run them with the tool that they were written for. `-m unittest` asks Python to run unittest, `discover` asks unittest to find the tests, `-s` names the folder and `-p` the file of tests.

```run err
> python -m unittest discover -s shop-python -p "shop_test.py"
…
ERROR: test_largest_of_no_price (shop_test.Largest.test_largest_of_no_price)
…
ValueError: max() iterable argument is empty
…
Ran 4 tests in …
…
FAILED (errors=1)
exit: 1
```

Four tests ran, and one ended with an error: the largest price of an empty list, the same mistake as in chapters 48 and 50. This is unittest's report, in unittest's words, and the team reads it every day.

## What Testoor does for each part

**The runner.** Testoor starts tests and counts them, as a runner does, and it starts any program that a manifest lists (chapter 48). So it can start the team's runner itself, as one test among others. The team's runner keeps finding the tests and starting each one.

**The comparisons.** Testoor has no comparison functions for Python. It reads lines: a claim, with its words, was true or was not. The team's tool goes on comparing, and each of its results becomes one such line.

**The measure of the code that ran.** Testoor does not count lines. It counts functions, on the program's graph, and gives each one a grade (chapter 49): no test ran it, a test ran it, or a test that kept its claims ran it. A percentage of lines says how much of the program ran. A grade says, function by function, whether the test that ran it checked anything and found it right.

## Twenty-five lines between the two

To make each result of unittest a line of Testoor, the team writes one small file. unittest gives a place for it: a class of the team's, which unittest calls at the start of each test and with each test's result.

```file shop-python/testoor_unittest.py
```

The file uses the three functions of chapter 49's `testoor_lines.py`, which print Testoor's lines: `plan` for the number of claims, `stop` for a step, `check` for a claim that is true or not. Each class of tests becomes a step, and each test a claim whose words are the test's name. A test that unittest found right is a claim that is true. A test whose comparison failed, or that stopped with an error, is a claim that is not. Bringing in `testoor_lines.py` also starts its watcher, which prints the name of each function of the program that a test runs.

The manifest lists one test: the team's tool, started through this file.

```file shop-python/unittest.json
```

`argv` is the command that starts it: `python testoor_unittest.py shop_test`, in the folder `shop-python`.

## The same tests, in Testoor's record

First the graph of the program, in the two commands of chapter 49: a tool of the team prints the functions and the calls, and Testoor writes its record of them.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Then the run. `--graph` gives it the graph, `--ladder` asks for the grades, and `--prose` asks for the record as text for a person.

```run
> testoor run shop-python/unittest.json --graph shop-python.graph.json --ladder --prose
DIVERGED    shop-python/shop_test.py  2 stops: 3 kept, 1 diverged  seed …  (… s)
    diverged  Largest  (… s)
        diverged  test_largest_of_no_price
owned 1 tours, run 1 (two figures, never summed)
  claims: 3 kept, 1 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 3 reached (three figures, never summed)
  ladder: 0 exemplified, 3 observed, 1 named, of 4 owned
…
exit 1
```

| The line | What it says |
|---|---|
| `DIVERGED` | the tour ran to its end, and one of its claims is false |
| `2 stops: 3 kept, 1 diverged` | two steps, the two classes; three claims true and one false: the four tests of unittest |
| `diverged  Largest` and `diverged  test_largest_of_no_price` | the step and the claim that is false, by the names that the team gave them |
| `graph: … 3 reached` | the tests ran three of the program's four functions |
| `ladder: 0 exemplified, 3 observed, 1 named` | the grades: three functions were run, by a tour with a false claim, so none is `exemplified`; `receipt` was run by no test |
| `exit 1` | the number that the command gives back: 1, since a claim is false |

In chapter 48, the same mistake ended the test, and Testoor recorded the tour as broken with a claim not reached. Here unittest caught the error and went on to the next test, so the tour ran to its end, and the test with the error is a claim that is false. The verdict follows what happened in the run.

Read the line `ladder` once more. Three functions ran, and a tool that counts lines would mark them as run. Testoor gives them `observed` and not `exemplified`: the tour that ran them holds a false claim, and a function is `exemplified` only by a tour that kept every claim and ran to its end.

## One record for two ways of writing a test

The team writes its new tests with Testoor's lines, as chapters 48 and 49 do, and keeps its old ones in unittest. One manifest lists both kinds.

```file shop-python/both.json
```

```run
> testoor run shop-python/both.json --graph shop-python.graph.json --ladder --prose
KEPT        shop-python/average_test.py  1 stops: 1 kept  (… s)
KEPT        shop-python/largest_test.py  1 stops: 1 kept  (… s)
DIVERGED    shop-python/shop_test.py  2 stops: 3 kept, 1 diverged  seed …  (… s)
    diverged  Largest  (… s)
        diverged  test_largest_of_no_price
owned 3 tours, run 3 (two figures, never summed)
  claims: 5 kept, 1 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 3 reached (three figures, never summed)
  ladder: 3 exemplified, 0 observed, 1 named, of 4 owned
…
exit 1
```

Three tours, six claims, one record. The grades changed: the two tests written with Testoor's lines kept their claims, and they run `total`, `average` and `largest`, so the three functions are `exemplified`. The false claim is still there, and the command still gives back 1. A team that requires a grade (chapter 50) asks it of this one record, whichever tool each test was written for.

## What I chose not to do

I refused to ask a team to leave its tool. Its tests stay in the tool that they were written for, with that tool's comparisons and that tool's report.

I refused to write comparison functions for other languages. A language's own tools compare its values best; Testoor reads whether the comparison held.

I refused to measure lines. A line that ran is not a line that a test checked, and a percentage hides which function no test ran.

## The tests behind this chapter

Among the tests of Testoor's core, the main part of its program, several give it a tour that prints its own lines, as the 25 lines above make unittest do, and check each verdict; the stored cases hold such tours with the verdicts that a person decided for them (chapter 33), and others hold the grades, among them a function run only by a tour whose claim is false. The core's 207 tests passed on 20 December 2026, at commit bfb469ef6 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

unittest's own report shows what Testoor's record leaves out here: the line of the test that failed, the error's text, and for a comparison that failed, the two values. A person who repairs the mistake opens that report. And a count of lines finds a part of a function that no test runs, a branch of an `if`, where a grade for the whole function says only that the function ran.

## What is built, what is designed

Everything that this chapter runs is built, on unittest: the team's tool started from a manifest, each of its tests a claim in Testoor's record, the grades of the functions that its tests run, and one record for tests written two ways.

pytest and JUnit each give a place for code of the team that receives each test's result, as unittest does. The same lines printed from there are designed: this book runs them on unittest only.

For a test written in Haro, Testoor's record keeps the two values of a claim that was false (chapter 14). What is built next is the same for a test of the team's tool: the two values that its comparison found, printed by the team's file and kept beside the claim.

## Try it yourself

Change `shop.py` in your working folder so that the largest price of an empty list is 0, as chapter 48 does: `return max(prices, default=0)`. Before you run `shop-python/both.json` again, write down the first word of each of the three lines of tours, the count of claims, and the grades. Then run it, and read the number that the command gives back.

Then a question for you: the 25 lines make each test of unittest one claim. A test with three comparisons is then one claim, not three. What does the team lose by that, and what would it have to write to keep the three?

The next chapter reads the page that Testoor writes for the people who decide.
