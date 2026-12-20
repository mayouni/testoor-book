---
id: softanza-needed-it-first
part: 1
number: 6
title: Softanza needed it first for its own code
subject: Softanza's library
says: "On 5 October 2026, the library of Softanza, a large collection of ready-made code, held 5,267 test files in 153 folders and five programs to run them; its programmers needed four things that their tools did not give them together: tests read as they are, one program to run them whose results a person and an AI agent can both trust, the list of the code that no test ran, and a failing test that fails again in the same way; these are also the four things that a gate needs."
stage:
  built: "Testoor reads the library's tests as they are written, those written in Haro among them, and runs them with one program, which writes one record for a person and for a program; a run is repeated with the same seed, and a test whose verdicts differ from one run to the next is named flaky; every run of this chapter"
  designed: "all the library's tests run by Testoor at every change, with the record kept"
  next: "the library's whole tree of tests run by Testoor at every change, with its record kept"
status: draft
---

This chapter tells where Testoor, the testing framework that this book is about, comes from. A test is a small program that runs another one and checks its results. Haro is Softanza's programming language, in which this book's examples are written and run. Testoor was made because the library of Softanza, the platform that this book's programs are built with, had thousands of tests, and its programmers needed four things that their tools did not give them together. A gate is the check that a program makes on every change before it is kept (chapter 2), and the same four things are what a gate needs. I give the figures of that library on the day Testoor began, the four needs, and why the same four are what a gate needs. As in the introduction, a command is typed in a command window, after the sign `>`.

## What is usually done

A large program gathers its tests over years. Different programmers write them in different ways, and small programs are written to run each part of them. Each of these programs prints its own summary, in its own words.

When a team decides to adopt a testing tool, such as JUnit for programs written in Java or pytest for programs written in Python, Java and Python being two programming languages, it usually rewrites its tests in the way that the tool expects. The rewriting takes months on a large program, and while it lasts, the old tests and the new ones run side by side.

And to say how much of the program its tests run, most teams use a coverage tool, which gives one percentage: the share of the lines of code that ran during the tests.

## The principle of this chapter

**On 5 October 2026, the library of Softanza, a large collection of ready-made code, held 5,267 test files in 153 folders and five programs to run them; its programmers needed four things that their tools did not give them together: tests read as they are, one program to run them whose results a person and an AI agent can both trust, the list of the code that no test ran, and a failing test that fails again in the same way; these are also the four things that a gate needs.**

::: figure ch06-four-needs
The library's tests asked for four things, which are also the four things that a gate needs.
:::

## The library, on 5 October 2026

Softanza's library is the large collection of ready-made code that Softanza's programs are built with. Here is what its tests were, on the day Testoor began, as Testoor's founding plan records them for the library's commit 044b9dcd2, a commit being one saved state of the library's code, named by a code of letters and digits:

| What | How many |
|---|---|
| test files | 5,267 |
| folders of tests, one for each subject of the library | 153 |
| files with expected results written in the code | 2,874 |
| programs that ran the tests: four printed a summary for a person, and the fifth wrote its findings into the test files | 5 |
| of those programs, the ones that also gave a number at the end, for another program to act on | 1 |

Read the last two lines again. No program wrote its whole result, claim by claim, as data that another program could read; one of the five gave a single number at the end. A program that ends by giving a number, 0 when all went well, can be started by another program, which reads the number and acts on it; one of the five did. And the code of the library that no test ran was named by none of them: that is the third need below.

## Four needs

From those figures came four needs, and each one became a part of this book.

| The need | What it asks | Where this book answers |
|---|---|---|
| Tests read as they are | the 5,267 files run without one line rewritten | Part II |
| One program whose results a person and an AI agent can trust | five programs become one, with one record for both | Part III |
| The list of the code that each test ran, which also tells which code no test ran and which tests a change concerns | named functions, the named pieces of code, not one percentage | Part IV |
| A failing test that fails again in the same way | whatever can change between two runs, written in the test | Part V |

You have already met the first two in the introduction: Testoor read a test written in the library's way, with Scenario, Given, When and Then, and wrote one record, the result of the run, with a verdict on each claim, as text for you and as data for a program. The third waits for Part IV. Here is the fourth, on the same test of the introduction, which tests a program of two functions on a list of prices and stops on an empty list. This test makes no random choice, so the seed changes nothing here; it shows how a run is repeated exactly when a test does make one. Run it three times, with the same seed: a test that makes random choices, such as one that tries prices chosen at random, computes them from a starting number, called a seed, which chapter 24 explains. `walk` runs every test of a folder, `--seed 7` gives the seed, and `--repeat 3` runs each test three times. The result is a long line of data, of which the page prints the beginning and three values:

::: plate The same test, three times, with one seed
```run
> testoor walk first-test --seed 7 --repeat 3
{"testoor":"logbook",…"seed":7,"repeat":3,"flaky":0,…
```
In words: Testoor runs the test three times with the seed 7, and records that its verdicts did not change from one run to the next.
:::

The record says `"repeat":3`: three runs. And it says `"flaky":0`: no test gave a different verdict from one run to another. Programmers call a test flaky when it passes once and fails the next time, with nothing changed. A flaky test cannot be trusted, and Part V is about making sure that a test is not one.

## The same four, at a gate

Now go back to the gate of chapter 2, which keeps or refuses every change to a program, and to chapter 5, where the gate needed tests. In the agentic era, the time in which AI agents write much of the code, changes to programs come faster than any person reads them, and the gate must decide on the evidence of tests. What does it need from those tests?

It needs the tests that exist, now. A gate cannot wait months for a team to rewrite its tests in a new tool's way. That is the first need.

It needs a result that a program can read, and that a person can read too, so that the person can see why the gate decided. That is the second.

It needs to know which tests concern a change, and which code no test covers. A change to code that no test runs has no evidence at all. That is the third, and Part IV turns it into the list of the tests to run after a change.

And it needs a run that gives the same verdict when it is run again. A gate that kept a change on a test that passed once, by chance, kept it on no evidence. That is the fourth.

So the four needs of Softanza's programmers, in October 2026, were already the four needs of a gate. Testoor was made for the needs of the library's programmers, and it serves the needs of the gate.

## The choices of the design

Testoor does not rewrite the library's tests. A file that Testoor cannot read is named in its record, by name, and stays as it is.

Testoor is not a sixth program with a summary of its own. Testoor is made to replace the five with one, and its record has one form for a person and one for a program, with the same content.

Testoor gives no single percentage in place of the list of what ran. A percentage says how much; a list says what, and a gate needs to know what.

## The tests behind this chapter

The figures of the library on 5 October 2026 are those of Testoor's founding plan, at the library's commit 044b9dcd2, which counts them.

The fourth need is held by two of Testoor's own tests: one checks that a test whose runs disagree is marked flaky, and that one whose runs agree is not; the other, that the same seed gives the same choice every time.

## Where the usual way is better

Rewriting every test in one tool's way gives a project one way of writing tests. A newcomer learns one way, and the tool's reports, its plugins and the tools that programmers use to edit code all understand it.

The tools that programmers use every day, such as JUnit and pytest, have been used by thousands of teams for years. Their mistakes have been found and corrected, and their documentation answers most questions.

And one percentage is a number that a manager understands at once, and that a team can watch rise from week to week. The list of Part IV takes longer to read.

## What is built, what is designed

Testoor reads the library's tests as they are written, those written in Haro among them, and runs them with one program, which writes one record, for a person and for a program. A run is repeated with the same seed, and a test whose verdicts differ from one run to the next is named flaky; the run of this chapter shows the repeat, on the book's own example.

The library's tests are moving to Haro, file by file, and that move is under way. Running all the library's tests, in all their folders, with Testoor at every change, with its record kept, is the next stage.

## Try it yourself

Take a program that you know, with its tests: yours, or a program whose code anyone may read, of your choice. Count the ways in which its tests are written, and the programs that run them. Then ask the four questions of this chapter.

Can its tests be run without one line rewritten? Does one program give a result that another program can read? Can it name the code that no test runs? And does a test that fails, fail again in the same way when it is run again?

Write down the answers, and keep them for the next chapter, which names six habits of testing that Testoor does not follow, and sends each one to the part that gives the reason.
