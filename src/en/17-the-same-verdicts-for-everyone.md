---
id: the-same-verdicts-for-everyone
part: 3
number: 17
title: The same verdicts for a person, a program and an agent
subject: one record for every reader
says: "The verdicts are given by one small program, the same whatever language the tested program is written in; a person at a keyboard, another program and an AI agent all start it in the same way and read the same record, so each can trust what the others were told."
stage:
  built: "Testoor is one program, which judges a test written in Haro and a test in any language that prints its claims in Testoor's form, and writes the same record whoever starts it; every run of this chapter; in Softanza's library, a gate that reads the same record for a change proposed by a person or by an AI agent, and asks more of a change proposed below the highest level of trust"
  designed: "in Haro, the gate that asks for Testoor's record as one of its stages: the stage of evidence moved to Haro's own points (Testoor on Haro, rung 6; Haro's tenth principle)"
  next: "a way for testoor walk to name who started the run, as a manifest names it"
status: draft
---

This chapter is about who reads the verdicts of Testoor, this book's testing framework. A test is a small program that runs another program and checks its results; a claim is a result that the test expects; and a verdict is Testoor's judgement of a claim. Three kinds of readers read the verdicts. The first is a person at a keyboard. The second is a program that checks each change that a team makes to its program, and lets the change in only when the tests allow it. The third is an AI agent, a program that writes and changes code for a person. Testoor gives all three one program to start and one record to read.

I show the program of the introduction written in two programming languages, Haro, the language of Softanza, the platform that this book's programs are built with, and Python. One Testoor judges both. Then I show the record as a person reads it, as a program reads it, and as it reads when an AI agent starts the run.

## What is usually done

Programmers use a testing tool for each language: pytest for programs written in Python, JUnit for programs written in Java, and many others. Each tool writes its own report, in its own words, and a team that writes programs in two languages reads two kinds of report.

A program that reads those reports, such as a program that checks each change, needs a reader for each kind. Many tools can also write a report in one common form, which such programs read: a form named after JUnit, written in XML, a way of writing data as text. And an AI agent that runs a team's tests often reads the text that the tool printed for a person, and decides for itself what that text means.

## The principle of this chapter

**The verdicts are given by one small program, the same whatever language the tested program is written in; a person at a keyboard, another program and an AI agent all start it in the same way and read the same record, so each can trust what the others were told.**

Whatever the language, the test either is written in Haro, which Testoor reads before it runs it, or prints its claims in Testoor's own form, lines of text that any language can print. Testoor is one program, `testoor`. On Windows, built from commit 336b660ce of Softanza's library on 2 December 2026, it is one file of 1,976,320 bytes, under two megabytes. Softanza's library is the collection of ready-made code that holds Testoor's own code.

## Before the first command

The commands of this chapter run in the working folder that chapter 9 prepares: the folder `spike` of Haro's repository, where Haro keeps its examples, with this book's examples copied into it. Among them are the folder `first-test`, with the introduction's program and its test, and the folder `prices-python`, with the same program in Python. Haro and Testoor must be on your computer (chapter 9), and, for the runs of the Python test, Python 3, the program that runs programs written in Python; the runs on this page used Python 3.13.15. Open a command window in the working folder, and type each command that follows the sign `>`, without the sign. Under each run, the page gives the day of the run and the commit of Haro's files that it used: a commit is one saved state of a collection of files.

## One program, two languages

Here is the program of the introduction, in Haro, in the folder `first-test`. It has two functions, named pieces of code: `Total()` gives the total of a list of prices, and `Largest()` the largest price. `Largest()` begins with the first price of the list, so on an empty list, which has no first price, the program stops with an error.

```file first-test/prices.haro
```

And here is its test. `load` brings in the code of another file: the program, and `narrated.haro`, the file of the functions that write a test (chapter 9). `Scenario` opens a step, `Given` and `When` say what is given and what is done, and `Then` makes a claim: its text, the result that the program gives, and the result expected. Its last claim is on the largest price of an empty list, where the program stops: the runs below show how Testoor records a test that stops.

```file first-test/prices_narrated.haro
```

Here is the same program written in Python, in the folder `prices-python`. `def` begins a function, and `sum` and `max` are functions of Python that give the total and the largest of a list. `max` of an empty list stops the program with an error, as `Largest()` does in Haro.

```file prices-python/prices.py
```

And here is its test.

```file prices-python/prices_test.py
```

Line 1 brings in the two functions of `prices.py`. `print` prints a line, `%s` marks a place in a text, and `%` puts a value in that place. Line 6 prints `[testoor plan 4]`: the test will make four claims. The function `stop()` prints `[testoor stop ...]`, which opens a step with its title: stop is the record's word for a step, and not for a test that stopped. The function `check()` prints `[testoor ok ...]` in front of the text of a claim when its check is true, and `[testoor fail ...]` when it is not: `"ok" if cond else "fail"` gives `ok` or `fail` by the check. `==` asks whether two values are equal.

Testoor reads a test written in Haro as text before it runs it, and finds its claims there (chapter 8). It does not read a Python test before it runs it. It is told how to start the test by a manifest, a list of tests written in JSON, a way of writing data as text that programs read easily (chapter 16).

```file prices-python/manifest.json
```

`by` names who starts the run; `root` and `topic` name its folder and its topic. `argv` is the command that starts the test, `python prices_test.py`, and `cwd` the folder in which to start it; `"readable": 1` says that the test can be read and started.

Now run both tests. `testoor walk` runs the Haro tests of a folder; `testoor run` runs the tests of a manifest; `--prose` asks for the record, Testoor's account of the run, as text for a person. In what Testoor prints, `seed …` is a starting number for random choices, which chapter 24 explains and these tests do not use; `(… s)` is a time in seconds; and `…` stands for what changes from one run to the next, or, alone on a line, for lines left out.

::: plate The same program in two languages, judged by one Testoor
```run
> testoor walk first-test --prose
BROKE       first-test/prices_narrated.haro  2 stops: 3 kept, 1 unreached  seed …  (… s)
    unreached  No price at all  (… s)
        unreached  its largest is 0
owned 1 tours, run 1 (two figures, never summed)
  claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged
…
exit 1
```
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
In words: in both languages, three claims were true, the test stopped on the empty list, and its last claim was not reached; both runs end with the number 1.
:::

Read the two records line by line: they use the same words.

| The line | What it says |
|---|---|
| `BROKE ... 2 stops: 3 kept, 1 unreached` | the test stopped because the program stopped with an error; it has two steps, and of its claims three were true and one was not reached (chapter 13) |
| `unreached No price at all`, `unreached An empty list` | the step in which the test stopped, as each test's author titled it |
| `unreached its largest is 0`, `unreached (planned claim 4)` | the claim that the run did not reach |
| `owned 1 tours, run 1` | the tests in the run's scope, and the tests that Testoor started: a tour is the record's word for a test; the two numbers count different things, and are never added (chapter 16) |
| `claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged` | the claims of the run, by verdict: no claim had a different result, and every claim could be judged; the fifth count, unperceived, is printed only when a claim waits for a person |
| `exit 1` | the number that Testoor gives at the end: 0 when no claim had a different result and every test ran to its end, 1 otherwise, and 2 when Testoor could not run (chapter 16) |

Besides the file and the title of the second step, the two records differ in how they name the claim not reached. Testoor read the Haro test before the run, so it names the claim by its text, "its largest is 0". The Python test announced four claims and printed three, so Testoor names the fourth by its number, "(planned claim 4)": it knows that the claim exists, and not what it says. It knows that the Python test stopped with an error because Python ended with an exit code other than 0.

## One record, two forms

A person reads text. A program reads data. Run the Python test again, with `--json`; here is the beginning of the record, with `…` for the parts left out.

```run
> testoor run prices-python/manifest.json --json
{"testoor":"logbook","kind":"run","by":"a person","root":"prices-python",…"exit":1,"owned":1,"run":1,…"claims":{"kept":3,"diverged":0,"unreached":1,"unjudged":0},…"tours":[{"file":"prices-python/prices_test.py","dialect":"protocol","state":"unreached","end":"broke",…
```

The same counts, as data. Logbook is Testoor's name for the record of a run, and `"kind":"run"` says that this is the record of a whole run. A program reads `"exit":1` and `"claims"` without reading a sentence. For the test, `"state":"unreached"` is its verdict and `"end":"broke"` how it ended. `"dialect":"protocol"` says that the test printed its claims in Testoor's form, and `"by":"a person"` names who started the run, as the manifest says.

When a command gives neither `--prose` nor `--json`, Testoor chooses: text when it prints on a screen, where a person reads, and JSON otherwise, when what it prints goes to a file or to another program.

## A run started by an agent

An AI agent starts Testoor with the same command, and its manifest says who it is. Save a copy of the manifest whose `by` names an agent.

```save prices-python/agent.json
{"run":{"by":"an AI agent","root":"prices-python","topic":"prices"},
 "tours":[{"file":"prices-python/prices_test.py","cwd":"prices-python","argv":["python","prices_test.py"],"readable":1}]}
```

::: plate The same verdicts, for a run that an agent started
```run
> testoor run prices-python/agent.json --prose
BROKE       prices-python/prices_test.py  2 stops: 3 kept, 1 unreached  seed …  (… s)
…
  claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged
…
  wall: … s, by an AI agent
…
exit 1
```
In words: the same three claims true and one not reached, the same number at the end, and one line that names the agent as the one who started the run.
:::

The line `wall:` gives the time of the whole run and who started it. Everything else is what the person's run printed.

## Why one program matters

A person reads `3 kept, 1 unreached`; a program that checks changes reads `"exit":1`; an AI agent reads `"claims"`. All three read one judgement, made once by one program: the text names each claim that was not true, the JSON holds every claim, and both give the same counts and the same number.

So each can check what the others were told. When an AI agent tells a person "the tests of my change pass", the person can read the record that the agent read, if the agent kept it, or run the same command and read the same record. And the program that checks the change reads the same number from the same record.

## What I chose not to do

I refused to write a Testoor for each language. A test in any language prints its claims in Testoor's form, and the one program judges it; for a test written in Haro, Testoor does more, because it reads the test before the run.

I refused to give an AI agent a record of its own. An agent reads the record that a person reads, as data, and a person can read what the agent was told.

I refused to make the text the only form of the record, or the JSON the only form. A person should not have to read data, and a program should not have to read sentences.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. Its stored verdicts are runs whose right verdicts a person decided once, and which each new build of Testoor, each new version of its program, must write again exactly; among them is a test written in Python that prints its claims in Testoor's form. A test of Testoor's core, the main part of its program, checks that "a self-describing tour is walked and judged end to end, with the exit the runner owns". In plain words: a test that describes its own claims, as the Python test does, is run from its first line to its last and judged, and the part of Testoor that starts the tests, its runner, gives the run its number. Testoor's stored records hold each run in both forms, the text and the JSON. All 187 tests of the core passed on 2 December 2026, at commit 336b660ce of Softanza's library.

## Where the usual way is better

A testing tool made for one language knows that language. pytest shows the two values of a comparison that failed without the test printing them, and names each test by its function. A Python test written for Testoor prints each of its lines itself, and Testoor knows what it printed.

And the XML report named after JUnit is read by most programs that check changes. Testoor's record is read by programs written to read it.

## What is built, what is designed

Testoor is one program, which judges a test written in Haro and a test in any language that prints its claims in Testoor's form, and writes the same record, as text or as JSON, whoever starts it. The runs of this chapter show it.

A gate is the check that a change to a program must pass before it is kept (chapter 2). Softanza's library has one, and it reads the same record for a change proposed by a person or by an AI agent. It asks more of a change proposed at a lower level of trust, such as an agent's (chapter 3): when the change touches a value that the program's authors marked as risky, a claim that was not reached, or that could not be judged, makes the gate refuse it. Part X shows this gate at work. In Haro, one gate over every change of a program is designed: it is Haro's tenth principle, one of the principles that Haro is designed on (chapter 2).

A way for `testoor walk` to name who started the run, as a manifest names it, is the next thing to build: a run of `testoor walk` is recorded as started by `testoor`.

## Try it yourself

Write the test of the introduction in a third language that you know, printing its claims in Testoor's form, as the Python test does. Write its manifest, run it with `testoor run`, and compare its record with the records of this chapter.

Then decide this question for yourself: should a test that prints its claims in Testoor's form, which Testoor knows only by what it printed, count as much at a gate as a Haro test that Testoor read before the run? Answer it, and say what a gate should ask of each.

Part IV is about the program itself rather than the record of a run: its functions and their calls, drawn as a graph.
