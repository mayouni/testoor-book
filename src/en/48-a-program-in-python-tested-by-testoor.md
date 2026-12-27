---
id: a-program-in-python-tested-by-testoor
part: 11
number: 48
title: A program in Python, tested by Testoor
subject: a program written in another language than Haro, tested by Testoor
says: "A program of two functions written in Python, a programming language that was not made by Softanza, is tested by Testoor with four claims: three are true, and the fourth is never reached, because the program halts with an error on an empty list; Testoor points to the claim that was not reached and gives the number 1, since the tour did not run to its end."
stage:
  built: "testoor run starts each test that a manifest lists, in any language, and judges the lines that the test prints: a step, a claim that is true or not, the number of claims planned; a test that ends with an error is recorded with the word BROKE, and the claims that its plan announced and that it did not print are counted as not reached; a test still running at its deadline is ended and recorded with the word HUNG (Testoor's protocol, version 1, sections 2 to 6, and version 3, section 6.5); every run of this chapter"
  designed: "a reader for a language that Softanza did not make, such as Python, which finds a test's claims before the test runs, so that a claim not reached is named by its words (Testoor's protocol, version 1, section 9, and version 3, section 6.23)"
  next: "the small files that a team writes for Python kept with Testoor as its examples for that language, and run against Testoor's stored cases (the plan for Testoor, its eighth phase; Testoor's protocol, version 3, section 6.23)"
status: draft
---

This chapter is about a program that has no part of Softanza in it. Softanza is the platform of this book's programs, Haro is its programming language, and Testoor, this book's testing framework, was made for both. Almost every program that the book has tested was written in Haro. The program of this chapter is written in Python, a programming language made by other people, for other purposes. Testoor calls one run of a test a tour. This book calls each part of a tour a step, and Testoor prints the word `stop` for it. A claim is a result that a test says must come. A record is what Testoor writes about a run, as a text for a person or as a file.

Chapter 17 ran this Python test, to show that one program judges tests in two languages. Here it is the first test of a team that writes Python and has one program from Softanza: Testoor. I show what such a test must print, what Testoor records when the program halts with an error, the same test after the program is corrected, and a test that never ends.

## What is usually done

Each programming language has its own testing tools, and a team takes the one that most people use for its language. A team with programs in three languages runs three tools, reads three kinds of report, and writes three sets of rules for the computer that checks its changes. What "passed" means is decided three times, by three programs.

## The principle of this chapter

**A program of two functions written in Python, a programming language that was not made by Softanza, is tested by Testoor with four claims: three are true, and the fourth is never reached, because the program halts with an error on an empty list; Testoor points to the claim that was not reached and gives the number 1, since the tour did not run to its end.**

The number 1 is the command's exit code, the number that a command gives back when it ends: 0 when all went well, another number when something did not.

::: figure ch48-python
A Python test prints Testoor's lines; Testoor judges them: three claims true, one not reached, and the number 1.
:::

## Before the first command

This chapter needs two programs on your computer: Testoor, which chapter 9 builds, and Python 3, the program that runs programs written in Python. The runs on this page used Python 3.13. The chapter uses nothing of Haro.

Its files are in the folder `prices-python` of this book's examples. The commands run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, the place where Haro's files are kept, with this book's examples copied into it. Any other folder that holds `prices-python` can be used in the same way. Type each command in a command window opened in the working folder, without the sign `>` that the page puts before it.

Under each run, the page gives its day, and the commit of Haro's files that the working folder holds, a commit being one saved state of them. In what Testoor prints, `…` stands for a part that changes from one run to the next, such as a time. Alone on a line, `…` stands for lines that the page leaves out and that you will see on your screen.

## The program and its test

The program has two functions. `def` begins a function in Python; `sum` and `max` are functions of Python that give the total and the largest of a list.

```file prices-python/prices.py
```

Its test is a Python program too.

```file prices-python/prices_test.py
```

Line 1 loads the two functions of the program. Lines 3 and 4 are everything that the test needs from Testoor: two small functions that print a line each. `stop()` prints `[testoor stop ...]` with a title: it opens a step. `check()` prints `[testoor ok ...]` with the words of a claim when its check is true, and `[testoor fail ...]` when it is not. Line 6 prints `[testoor plan 4]`: the test will make four claims. These three kinds of line are what Testoor reads. A test in any language that can print a line can print them.

The test loads no file of Softanza. Testoor is told how to start it by a manifest, a list of tests written in JSON, a format of text for data.

```file prices-python/manifest.json
```

`by` names who starts the run, and `root` and `topic` the folder and the subject of the tests; the record repeats the three. Four words describe the one test. `file` names it. `argv` is the command that starts it, `python prices_test.py`. `cwd` is the folder in which to start it, counted from the folder where you type the command. `"readable": 1` says that the test can be started. If Python 3 is named `python3` on your computer, write `python3` in `argv`.

## Three claims true, one not reached

Run the manifest. `testoor run` starts each test of a manifest, and `--prose` asks for the record of the run as text for a person.

```run
> testoor run prices-python/manifest.json --prose
BROKE       prices-python/prices_test.py  2 stops: 3 kept, 1 unreached  seed …  (… s)
    unreached  An empty list  (… s)
        unreached  (planned claim 4)
owned 1 tours, run 1 (two figures, never summed)
  claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged
…
exit 1
```

| The line | What it says |
|---|---|
| `BROKE` | how the tour ended: the test halted with an error before its end |
| `2 stops: 3 kept, 1 unreached` | two steps; three claims are true, which Testoor prints as `kept`, and one was not reached |
| `seed …` | a number that Testoor chooses at random for each run and gives to the test, for tests that make random choices; this test makes none. Testoor prints it when a tour did not run well, so that the run can be made again with the same number |
| `(… s)` | a time in seconds: of the tour on the first line, of a step on the second |
| `unreached  An empty list` | the step in which the test halted |
| `unreached  (planned claim 4)` | the claim not reached. The test announced four claims and printed three, so Testoor knows that a fourth exists, and names it by its number |
| `owned 1 tours, run 1` | one test in the manifest, one test started. Testoor writes that the two numbers are never added: one counts the tests listed, the other the tests started |
| `claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged` | the claims by verdict, a verdict being what Testoor decides about a claim: `diverged` counts claims whose result was different from the one expected, and `unjudged` claims that Testoor could not judge from what the test printed |
| `exit 1` | the exit code. Testoor prints it as the last line of this text: 1, since a tour did not run to its end |

The fourth claim asks for the largest price of an empty list. Python's `max` halts the program with an error on an empty list, and the test halts with it. Testoor did not need to understand Python's error. It read the lines printed before it, saw that the plan announced one claim more, and saw that Python ended with an exit code other than 0. That is enough to say three true, one not reached, and to give back 1.

Python's own message about the error is not in this text. To read it, start the test yourself: `python prices_test.py`, in the folder `prices-python`.

## The program corrected

The team decides that the largest price of no price is 0. Write the corrected program and its test in a folder of your own, `my-prices`, made in the working folder beside `prices-python`: three files.

```save my-prices/prices.py
def total(prices):
    return sum(prices)

def largest(prices):
    return max(prices, default=0)
```

`default=0` tells `max` what to give for an empty list. The test has the same thirteen lines as before.

```save my-prices/prices_test.py
from prices import total, largest

def stop(title):  print("[testoor stop %s]" % title)
def check(text, cond):  print("[testoor %s %s]" % ("ok" if cond else "fail", text))

print("[testoor plan 4]")
stop("Three prices")
prices = [4, 10, 6]
check("their total is 20", total(prices) == 20)
check("their largest is 10", largest(prices) == 10)
stop("An empty list")
check("its total is 0", total([]) == 0)
check("its largest is 0", largest([]) == 0)
```

```save my-prices/manifest.json
{"run":{"by":"a person","root":"my-prices","topic":"prices"},
 "tours":[{"file":"my-prices/prices_test.py","cwd":"my-prices","argv":["python","prices_test.py"],"readable":1}]}
```

```run
> testoor run my-prices/manifest.json --prose
KEPT        my-prices/prices_test.py  2 stops: 4 kept  (… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 4 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

`KEPT`: the tour ran to its end and its four claims are true. The exit code is 0. The words are those of every record in this book: a person who read the records of the Haro chapters reads this one without learning anything new.

## A test that never ends

A test can also fail by not ending. Save a test that waits without end, and a manifest for it.

```save my-prices/slow_test.py
print("[testoor plan 1]")
print("[testoor stop Waiting for a price]", flush=True)
while True:
    pass
```

`while True: pass` does nothing, again and again, without end. `flush=True` makes Python send the line immediately, where it would otherwise keep it for later.

```save my-prices/slow.json
{"run":{"by":"a person","root":"my-prices","topic":"prices"},
 "tours":[{"file":"my-prices/slow_test.py","cwd":"my-prices","argv":["python","slow_test.py"],"readable":1}]}
```

Run it with a deadline. `--timeout 2000` gives a test 2,000 milliseconds, two seconds, counted from the first line that it prints. Before that first line, the test has two seconds more to print it.

```run
> testoor run my-prices/slow.json --timeout 2000 --prose
HUNG        my-prices/slow_test.py  1 stops: 0 kept, 1 unreached  seed …  (… s)
    unreached  Waiting for a price  (… s)
        unreached  (planned claim 1)
owned 1 tours, run 1 (two figures, never summed)
  claims: 0 kept, 0 diverged, 1 unreached, 0 unjudged
…
exit 1
```

`HUNG`: the test was still running at its deadline. Testoor ended it, and recorded the step that it was in and the claim that it had planned. The command gives back 1. Without `--timeout`, a test started from a manifest has two minutes after its first line.

## The choices of the design

Python has no Testoor of its own. One program reads the lines of every test, in every language, and gives every verdict, so a claim means the same thing in a Python test and in a Haro test.

A test loads no library of Testoor, a library being a file of ready-made code. The test prints three kinds of line with the language's own `print`. A team can write the two functions of this chapter itself.

A test whose plan is not complete is never called passed. A test that announces four claims and prints three is never recorded as `KEPT`. When it ended with an error or at its deadline, the missing claim is `unreached` and the command gives back 1. When it ended without an error, the missing claim is `unjudged`: Testoor says that it could not judge it.

## The tests behind this chapter

Among the tests of Testoor's core, the main part of its program, several give it a tour that prints its own lines, as this Python test does, and check each verdict. Testoor's stored cases are earlier runs kept with the output that a person checked (chapter 33). They hold such a tour: a test written in Python (chapter 17). The core's 215 tests passed on 23 December 2026, on the code of Testoor 3.7.1, commit 664c800 of Testoor's repository, the place where its files are kept with their history. Chapter 34 prints Testoor's record of its run of this whole book, in which each chapter is a tour started from a manifest, as this test is.

## Where the usual way is better

Python's own testing tools know Python: they find the tests of a folder without a list, show the two values of a comparison that failed, and can pause the program at the line where it failed. Testoor reads lines.

A team that tests only Python programs, and is satisfied with its tool's report, gains from Testoor what chapters 49 to 52 show. Chapter 49 draws the program's graph, a drawing in which each function is a dot and each call a line, and gives each function a grade, which says how strong the evidence for it is. It also chooses the tests to run after a change. Chapter 52 reads Testoor's report. A team with programs in several languages gains one more thing: one record for all of them.

## What is built, what is designed

`testoor run`, used above, is built: it starts each test that a manifest lists, in any language, and judges the lines that the test prints. A test that ends with an error is recorded as `BROKE`, and the claims that its plan announced and that it did not print are counted as not reached. A test still running at its deadline is ended and recorded as `HUNG`.

One thing is designed, which means that Testoor's documents describe it and that it is not built. For a test written in Haro, Testoor reads the test's file before it runs it, and names a claim not reached by its words (chapter 8). Testoor's protocol, the document that describes its lines and its records, names the same reading for another language: a reader, a small program that finds a test's claims before the test runs. The reader for Python is the designed thing.

Built next: the small files that a team writes, such as the two functions of this chapter and the files of the next three chapters, kept with Testoor as its examples for Python, and run against its stored cases.

## Try it yourself

Add a fifth claim at the end of `my-prices/prices_test.py`, one that is wrong on purpose: the total of 4, 10 and 6 is 21. Change the plan to 5. Before you run the manifest, write down the count of each verdict that you expect, and the exit code. Then run it. The first word of Testoor's line is a new one: read it, and compare it with `BROKE`.

Then a question for you: the test of this chapter prints `[testoor plan 4]` before its first claim. What would Testoor record for the first program, the one that halts on the empty list, if the test did not print its plan? Take the line out of a copy of the test, and run it.

The next chapter lists what Testoor does for a program in any language, and what it does more for a program written in Haro.
