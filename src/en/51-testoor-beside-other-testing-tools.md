---
id: testoor-beside-other-testing-tools
part: 11
number: 51
title: Testoor beside other testing tools
subject: what Testoor does for each part of a usual testing tool, and how it works beside a tool that a team keeps
says: "Testing tools that programmers use every day, such as JUnit for programs written in Java and pytest for programs written in Python, Java and Python being two programming languages, have the same few parts: one runs the tests, one compares results, one measures how much of the code ran; this chapter says what Testoor does for each part, and shows Testoor working beside a tool that a team keeps."
stage:
  built: "testoor run starts a team's own testing tool as one test of a manifest, and judges the lines that a file of the team prints from that tool's results: each test of the tool that passed or failed becomes a claim, true or not, in the same record as tests written for Testoor; under a claim that is false, the record keeps what was expected and what the tool found (--values); a function run only by tours that hold a false claim gets the grade observed, not exemplified (Testoor's protocol, version 1, sections 2 to 6, version 2, section 3, and version 3, sections 2, 6.20 and 6.23); for pytest, pytest-testoor, an addition that Testoor's repository gives, prints these lines from a team's tests and notes each function that they run; every run of this chapter, on unittest, the testing tool that comes with Python"
  designed: "the same lines printed from the results of JUnit, in the place that it gives for code of the team that receives each test's result (Testoor's protocol, version 3, section 6.23)"
  next: "a line by which a test says that its tool skipped one of its planned claims, so that the record names it, where Testoor counts today a claim that it could not judge (Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter puts Testoor beside the testing tools that a team already uses. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs; this part of the book uses it on programs written in other languages than Haro, Softanza's programming language. A test is a small program that runs another program and checks its results. A function is a named piece of a program that does one thing. Testoor calls one run of a test a tour. This book calls a part of a tour a step, and Testoor prints the word `stop` for it. A claim is a result that a test says must come. A record is what Testoor writes about a run, as a text for a person or as a file.

A team that writes Python has a testing tool before it has Testoor. Chapter 50 ran such a team's oldest tests, which used no tool at all. This chapter takes a team whose tests are written for unittest, the testing tool that comes with Python, and keeps every one of them.

## What is usually done

The testing tools that programmers use every day have much in common. JUnit serves programs written in Java, and pytest and unittest serve programs written in Python; Java and Python are two programming languages. Each tool has the same few parts.

| The part | What it does |
|---|---|
| A runner | finds the tests of a folder, starts each one, and counts those that passed and those that failed |
| Comparisons | what a test writes to compare a result with the one expected: a function such as unittest's `assertEqual`, or Python's word `assert`, which pytest reads |
| A measure of the code that ran | often a second tool, which marks each line of the program that a test ran, gives a percentage, and lists the lines that no test ran |

Some of these tools run each other's tests: pytest runs tests written for unittest. Several can write their counts in one shared format, which a team's server adds up. What is added up is a count of tests: so many passed, so many failed.

## The principle of this chapter

**Testing tools that programmers use every day, such as JUnit for programs written in Java and pytest for programs written in Python, Java and Python being two programming languages, have the same few parts: one runs the tests, one compares results, one measures how much of the code ran; this chapter says what Testoor does for each part, and shows Testoor working beside a tool that a team keeps.**

::: figure ch51-beside
The three parts of a usual testing tool, each beside what Testoor does for it.
:::

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, the place where Haro's files are kept, with this book's examples copied into it. Among them is the folder `shop-python`. The chapter needs Testoor, which chapter 9 builds, and Python 3, which brings unittest with it. It uses nothing of Haro: any other folder that holds `shop-python` can be used in the same way.

Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it. A sign `>` inside a command is typed: it sends what the command prints into the file whose name follows. In what a command prints, `…` stands for a part that changes from one run to the next or that the page leaves out. Alone on a line, `…` stands for lines left out.

## The team's tests, the team's tool

The program is the shop of chapter 49: `total`, `largest`, `average` and `receipt`, four functions on a list of prices. Its tests are written for unittest.

```file shop-python/shop_test.py
```

In unittest, a test is a function whose name begins with `test`. It is written inside a class, a group of functions with a name, and the class is made from unittest's `TestCase`. `assertEqual` is one of unittest's comparisons: it compares two values, and the test fails when they are different. There are four tests in two classes, `Totals` and `Largest`.

Run them with the tool that they were written for. `-m unittest` asks Python to run unittest, `discover` asks unittest to find the tests, `-s` names the folder, and `-p` says which file names to take, here one name.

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

Four tests ran, and one ended with an error: the program's `largest` halts with an error on an empty list, the mistake that the team's oldest tests found in chapter 50. This is unittest's report, in unittest's words, and the team reads it every day. The words of the error are those of Python 3.13; an older Python words it differently.

The last line, `exit: 1`, is not printed by unittest. The page adds it to give the command's exit code, the number that a command gives back when it ends: 0 when all went well, 1 here.

## What Testoor does for each part

**The runner.** Testoor starts tests and counts them, as a runner does. It starts any program that a manifest lists, a manifest being the file that lists the tests to run and the command that starts each (chapter 48). So it can start the team's runner itself, as one test among others. The team's runner goes on finding the tests and starting each one.

**The comparisons.** Testoor has no comparison functions for Python. It reads lines that a test prints: a claim, with its words, was true or was not. The team's tool goes on comparing, and each of its results becomes one such line.

**The measure of the code that ran.** Testoor does not count lines. It counts functions, on the program's graph, the record of the program's functions and of the calls between them, and it gives each function a grade (chapter 49). A percentage of lines says how much of the program ran. A grade says, for each function, whether a test ran it, and whether that test ran well.

## A small file between the two

To make each result of unittest a line for Testoor, the team writes one small file. unittest gives a place for it, which it names `TestResult`: a class that unittest calls at the start of each test and with each test's result. The team writes its own.

```file shop-python/testoor_unittest.py
```

You do not need to read every line. The file uses the three functions of `testoor_lines.py`, the file of the team that chapter 49 prints. `plan` prints the number of claims that the test will make, `stop` opens a step, and `check` prints a claim, with its words, as true or not. Loading `testoor_lines.py` also starts its watcher, which prints the name of each function of the program that a test runs.

| What unittest reports | What the file prints for Testoor |
|---|---|
| a class of tests begins | a step, with the class's name |
| a test passed | a claim that is true, with the test's name |
| a comparison failed, the test halted with an error, or a part of the test failed | a claim that is false, and under it two lines: what was expected, and what unittest found |
| a test that its author marked as expected to fail did fail | a claim that is true |
| a test marked so passed | a claim that is false |
| an error before the tests of a class began | a step of its own, with a claim that is false |
| a test was skipped | nothing: the plan announced the claim, so Testoor counts a claim that it could not judge |

The manifest lists one test: the team's tool, started through this file.

```file shop-python/unittest.json
```

`argv` is the command that starts it: `python testoor_unittest.py shop_test`, in the folder `shop-python`. The four tests of unittest are, for Testoor, one tour: one command starts them all.

## The same tests, in Testoor's record

First the graph of the program, in the two commands of chapter 49: a tool of the team, `graph_lines.py`, prints the functions and the calls, and Testoor writes its record of them. `--lines` names the file of the tool's lines, and `--out` the file to write.

```run
> python shop-python/graph_lines.py shop-python/shop.py > shop-python.lines.txt
```

```run err
> testoor graph --lines shop-python.lines.txt --out shop-python.graph.json
testoor graph: 4 nodes, 3 edges, complete: the tool that wrote the lines says that it looked for calls by a name built at run time (python)
```

Four functions, which Testoor calls nodes, and three calls, which it calls edges. `complete` means that the graph holds every call of the program. The words after it say who says so: the team's tool, written for Python (chapter 49).

Then the run. `--graph` gives it the graph. `--ladder` asks for the grades, which Testoor prints on a line named `ladder`. `--values` asks for what was expected and what was found under a false claim. `--prose` asks for the record as text for a person. Before you run it: how many claims will Testoor count for the four tests of unittest, and how many of them false?

```run
> testoor run shop-python/unittest.json --graph shop-python.graph.json --ladder --values --prose
DIVERGED    shop-python/shop_test.py  2 stops: 3 kept, 1 diverged  seed …  (… s)
    diverged  Largest  (… s)
        diverged  test_largest_of_no_price
            expected: no error
            got:      ValueError: max() iterable argument is empty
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
| `2 stops: 3 kept, 1 diverged` | two steps, the two classes; three claims true, which Testoor prints as `kept`, and one false, `diverged`: the four tests of unittest |
| `seed …` and `(… s)` | a number that Testoor chooses at random for each run, for tests that make random choices, printed when a tour did not run well; and a time in seconds |
| `diverged  Largest` and `diverged  test_largest_of_no_price` | the step and the claim that is false, by the names that the team gave them |
| `expected:` and `got:` | the two lines that the team's file printed under the claim: the error that unittest reported |
| `owned 1 tours, run 1` | one test in the manifest, one test started. Testoor writes that the two numbers are never added: one counts what is listed, the other what was started |
| `claims: 3 kept, 1 diverged, 0 unreached, 0 unjudged` | the claims by verdict, a verdict being what Testoor decides about a claim; `unreached` counts claims that a run did not reach because it ended first, `unjudged` claims that Testoor could not judge |
| `graph: 4 owned, 0 mentioned, 3 reached` | the graph has four functions, and the tests ran three. `mentioned` counts functions whose name is in a test's text and that no test runs |
| `ladder: 0 exemplified, 3 observed, 1 named, of 4 owned` | the grades of the four functions, which the next paragraphs read |
| `exit 1` | the exit code. Testoor prints it as the last line of this text: 1, since a claim is false |

In chapter 48, the same mistake ended the test, and Testoor recorded the tour with the word `BROKE` and a claim not reached. Here unittest caught the error and went on to the next test, so the tour ran to its end, and the test with the error is a claim that is false. The verdict follows what happened in the run.

Read the line `ladder`. Testoor gives a function one of three grades here (chapter 49), from the lowest to the highest.

| The grade | What it says |
|---|---|
| `named` | the function has a name on the graph, and no test told Testoor that it ran it |
| `observed` | a test ran the function |
| `exemplified` | a test ran the function, and that test ran well: it kept at least one claim, none of its claims was false or not reached, it ran to its end, and its verdict was the same each time if the run started it more than once |

The four tests of unittest are one tour. That tour holds a false claim, so it did not run well, and the three functions that it ran are `observed` and not `exemplified`. A tool that counts lines would mark the lines of the three as run. `receipt` was run by no test: it is `named`.

A team with hundreds of tests does not list them as one tour. It lists each file of tests as a test of the manifest, each started by this same file: a false claim in one file then leaves at `observed` only the functions that no other file ran well.

## One record, two kinds of test

The team writes its new tests with Testoor's lines, as chapter 49 does, and keeps its old ones in unittest. One manifest lists both kinds: the two tests of chapter 49, `average_test.py` and `largest_test.py`, each with one claim, and the team's tool. This run does not ask for `--values`.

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

`KEPT` says that a tour ran to its end with every claim true. Three tours, six claims, one record.

The grades changed. `average_test.py` runs `average` and `total` and ran well; `largest_test.py` runs `largest` and ran well. So the three functions are `exemplified`.

Read the grade of `largest` again. `largest` is `exemplified`, and the false claim is about `largest`. Both are true. A grade says that a test that ran well ran the function. It does not say that the function is right for every input: `largest_test.py` asks for the largest of three prices and is right, and the unittest test asks for the largest of none and finds an error. The record keeps both facts, the grade on one line and the false claim on another, and the command gives back 1.

A team that requires a grade before it accepts a change (chapter 50) requires it of this one record, whichever tool each test was written for.

## The choices of the design

Testoor does not ask a team to leave its tool. Its tests stay in the tool that they were written for, with that tool's comparisons and that tool's report.

Testoor has no comparison functions for other languages. A language's own tools know how to compare its values; Testoor reads whether the comparison was true.

Testoor does not measure lines. A line that ran is not a line that a test checked.

## The tests behind this chapter

Among the tests of Testoor's core, the main part of its program, several give it a tour that prints its own lines, as the team's file makes unittest do, and check each verdict. Testoor's stored cases are earlier runs kept with the output that a person checked (chapter 33). They hold a tour written in Python that prints its own lines, and a function run only by a tour whose claim is false, which gets the grade `observed`. The core's 215 tests passed on 23 December 2026, on the code of Testoor 3.7.1, commit 664c800 of Testoor's repository, the place where its files are kept with their history; a commit is one saved state of those files.

## Where the usual way is better

unittest's own report shows what Testoor's record does not: the line of the test that failed, and the path that the program took to the error. A person who repairs the mistake opens that report.

A tool that counts lines lists the lines that no test ran. It finds a part of a function that no test runs, such as one of the two paths of an `if`. A grade for the whole function says only that the function ran.

And the team's file makes each test of unittest one claim: a test with three comparisons is one claim, not three.

## What is built, what is designed

Everything that this chapter runs is built, on unittest. The team's tool is started from a manifest. Each of its tests is a claim in Testoor's record, with what was expected and what was found under a false claim. The functions that its tests run are graded. And one record holds tests written two ways.

For pytest, a team writes no file of its own. pytest-testoor, in the folder `python` of Testoor's repository, `https://github.com/mayouni/testoor`, is an addition to pytest that prints the lines of this chapter from a team's tests as they are, and notes each function of the program that they run. The page of that folder shows how to install it and how to run a team's tests with it.

One thing is designed, which means that Testoor's documents describe it and that it is not built. JUnit gives a place for code of the team that receives each test's result, as unittest does: it calls a class of the team that it names a `TestExecutionListener`. The lines of this chapter, printed from that place, are the designed thing.

Built next: a line by which a test says that its tool skipped a claim, so that Testoor's record names the test that was skipped, where it counts today a claim that it could not judge.

## Try it yourself

Change `shop-python/shop.py` in your working folder so that the largest price of an empty list is 0: in `largest`, write `return max(prices, default=0)`. Before you run `shop-python/both.json` again, with the same options, write down the first word of each of the three lines of tours, the count of claims, the grades, and the exit code. Then run it. The graph does not change, so you do not need to make it again.

Then a question for you: the team's file prints nothing for a test that unittest skips. What does Testoor's record show for such a test, and why is that better than a claim counted as true?

The next chapter reads the page that Testoor writes for the people who decide.
