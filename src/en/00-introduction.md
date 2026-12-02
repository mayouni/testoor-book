---
id: introduction
part: 0
number: 0
title: Testing in the agentic era
subject: testing
says: "This book is about testing programs at a time when AI agents write much of them; its introduction explains the words, shows one test run from start to finish, says what Refinement-Oriented Programming, Haro and Testoor are, whom the book is for, and gives the map of its eleven parts."
status: draft
---

Testing programs at a time when AI agents write much of them: that is what this book teaches. Four words of that sentence need explaining, and I begin with them.

**A program** is a text, called code, that a computer follows. Following it is called running the program. Software is another word for programs.

**A test** is a second, small program that runs the first one and checks its results. It says, for example: give the program the prices 4, 10 and 6, and it must answer that their total is 20.

**An AI agent** is a program that writes code when a person asks it to in ordinary words. AI is short for artificial intelligence. Such agents now write a large part of the code of many programs, and the time in which they do is called the agentic era.

**Testing in the agentic era** has one difficulty that this book is about: no person can read every line that an agent writes. Something other than a person's reading must say whether a program still works. That something is its tests, and this book is about tests that a person and an AI agent can both trust.

In this introduction I show one test, run from start to finish. I say what Refinement-Oriented Programming is, the way of programming that the book serves, and what Haro is, the language in which it is written. I say what Testoor is, and its seven principles. And I give the map of the eleven parts, so that you know where you are at every page.

## One test, to begin

Here is a small program, written in Haro. It holds two functions: a function is a named piece of code that is given values and gives back a result. `Total()` adds a list of prices, and `Largest()` finds the largest of them.

```file first-test/prices.haro
```

Here is its test. It is written in the way that Softanza's library writes most of its tests: `Scenario` names a situation, `Given` says what is given, `When` says what is done, and `Then` says what must follow, with the result the program gave beside the result expected. These four are functions too, and they are in a file of their own, `narrated.haro`, beside the test.

```file first-test/prices_narrated.haro
```

Each `Then` line is a claim: a statement of the result that the program must give. This test makes four claims, in two situations.

To run the test, I type one line at the keyboard. Such a line is called a command. In this book a command is printed after the sign `>`, and what the program answers is printed under it.

::: plate A test of two functions, run by Testoor
```run
> testoor walk first-test --prose
BROKE       first-test/prices_narrated.haro  2 stops: 3 kept, 1 unreached  seed …  (… s)
    unreached  No price at all  (… s)
        unreached  its largest is 0
owned 1 tours, run 1 (two figures, never summed)
  claims: 3 kept, 0 diverged, 1 unreached, 0 unjudged
  tours: 0 finished, 0 finished-timed, 0 not-started, 1 broke, 0 hung, 0 unreadable
…
exit 1
```
In words: Testoor runs every test of the folder `first-test`. Three claims are true. The fourth was never reached, because the program stopped before it, and Testoor names that claim and gives the number 1.
:::

Read it line by line.

The command first. `testoor` is the name of the program. `walk` asks it to run every test in a folder, here the folder `first-test`. `--prose` asks for the result as text for a person.

The first line of the answer says how the run of the test ended: `BROKE`, which means that the test stopped before its end. It names the file, then counts: 2 stops, which is Testoor's word for the steps of a test, here its two scenarios; 3 claims `kept`, which is Testoor's word for a claim that was true; and 1 claim `unreached`, a claim that the run never reached.

The next two lines say which. In the scenario "No price at all", the claim "its largest is 0" was not reached. The program stopped on the line before it: an empty list has no first price, and `Largest()` asks for the first price of the list.

The line `owned 1 tours, run 1` gives two numbers: how many tests the folder holds, and how many ran. Testoor gives them side by side, and never adds them together. The lines under it count the claims and the ways in which the tests ended.

The last line, `exit 1`, is a number that Testoor gives at the end of every run. It is 0 when no claim was false and every test ran to its end. Here it is 1.

Most testing tools would say of this run that one test failed. Testoor says more, and says it exactly: three claims were true, one was never reached, and here is which one. That difference is the subject of Part III.

## The record, for a program

Run the same command without `--prose`, and Testoor gives the same result as data, for another program or for an AI agent to read. It is one line, long, in a format called JSON, which programs read easily. Its beginning:

```run
> testoor walk first-test
{"testoor":"logbook","kind":"run","by":"testoor","root":"first-test",…
```

The line holds every claim, with its text, its verdict and the line of the test where it is written. A person, another program and an AI agent read the same record, each in its own form.

## The way of programming that this book serves

The book serves a way of programming, which is also called a paradigm. It is Softanza's, and its name is Refinement-Oriented Programming.

**Softanza** is a platform: software that other programs are built with. It holds a programming language, a large library of ready-made code, and the tools around them. A programming language is the words and rules in which a program is written.

**Refinement-Oriented Programming** answers the difficulty of the agentic era. Every change to a program is made as a refinement: a change written down with what it changes, its new value and who proposes it, a person or an AI agent. And a refinement is kept only if it passes a gate: a check that a program makes before the change is kept. The gate can also undo the change later. Part I says why the agentic era needs this, and how a gate works.

A gate needs evidence that the program still works after the change. That evidence comes from tests, and this book is about those tests.

## Haro

**Haro** is Softanza's programming language, and Softanza's programs are written in it. In Haro, the paradigm is a rule of the language: a refinement is a short text, and Haro checks it before the change is kept.

Haro does one more thing. It lets a person make a new language for one subject, such as the accounts of a bank, and it checks every text written in that new language. For that reason Haro is called a language of languages. Chapters 3 and 4 show both.

## Testoor

**Testoor** is Softanza's testing framework: a program that runs tests, with the rules for writing them and for reading their results. You met it in the example above.

It was made for the gate of Refinement-Oriented Programming, and it was made by asking again, from the start, what a test is, what it shows, and what a person may believe when it passes. The answers are seven principles, one for each of Parts II to VIII:

| Principle | Part |
|---|---|
| Read the tests, do not rewrite them. | II |
| Say exactly what happened. | III |
| See the program as a graph. | IV |
| Write down what changes between two runs. | V |
| Grade the evidence. | VI |
| Test the tests. | VII |
| Keep a person's verdict. | VIII |

Two words of the book come from Testoor. A **tour** is a test as Testoor reads it and runs it: a list of steps through the program, with a claim at each step. And a **graph** is a drawing of dots joined by lines: Testoor sees a program as a graph, each function a dot, and each line a function asking another to do part of its work.

**What Testoor does for any program, and what it does with Haro.** For a program written in any language, Testoor runs its tests, judges their claims, and writes the record that you read above. For a program written in Haro it does all that this book shows, because it uses what Haro knows about the program. So the examples of this book are written in Haro, except in Part XI, which tests a program written in another language.

## Who this book is for

The book has three kinds of readers, and each has a way through it.

| If you are | You want to know | Start with |
|---|---|---|
| The person who writes programs | How to write tests that Testoor runs, and what its record tells you | Every part, in order, with Haro and Testoor beside the book |
| The person who checks programs, or the code that an AI agent wrote | What a passing test proves, and what it does not | This introduction, Parts III, VI and VII, then Part X |
| The person who decides whether a program is given to the people who use it | What evidence a team can show, and at which grade | This introduction, Part I, Part VI, then chapter 52 |

There is a fourth reader: an AI agent. Programs read books to learn from them, and this book is written so that an agent reads it as easily as a person does. Every claim is a full sentence, and every example was run.

## The map

The book has eleven parts. Read their eleven lines one after the other, and you have read the book once.

| Part | What it gives you |
|---|---|
| I · Refinement-Oriented Programming, Haro, and the evidence a gate needs | Why the agentic era needs a gate on every change, what Haro is, and why the gate needs tests. |
| II · Read the tests, do not rewrite them | How Testoor reads the tests that exist, as tours, and changes none of them. |
| III · Say exactly what happened | Five verdicts on a claim, and one record of every run. |
| IV · See the program as a graph | The paths that the tours take through a program, and which tours to run after a change. |
| V · Write down what changes between two runs | What can make two runs differ, found in the code, and set by the test. |
| VI · Grade the evidence | Six grades, from a function that is only listed to a claim that is proved. |
| VII · Test the tests | Mistakes put into a program on purpose, to see whether the tests find them. |
| VIII · Keep a person's verdict | What only a person can judge, by listening or looking, and how the record keeps it. |
| IX · A language made in Haro, tested by its own cases | The principles applied to a whole language. |
| X · Testoor at the gate | How a refinement is kept or refused on the evidence of its tours. |
| XI · Any software: Testoor outside Softanza | Testoor on a program in another language, in a team, and beside other testing tools. |

## How to read it

Every command printed in this book was given to the program on the day the book was made, and what you read under it is what the program printed. A part of a line that changes from one run to the next, such as a time, is printed as `…`.

The commands are run in one folder: the folder `spike` of Haro's own files, where Haro keeps its languages and their tests, with the examples of this book copied into it. Haro is one download for Windows or Linux, from its page of releases, `https://github.com/mayouni/haro/releases`. Testoor is one program, built from Softanza's library; chapter 9 shows how to get it and how to run your first test with it.

Every chapter is built the same way, so that you always know where you are.

| Section | What it holds |
|---|---|
| What is usually done | How the subject is handled today, by programmers, by the teams that test software, or by the makers of testing tools. I describe it from my own experience, and I cite no book or article for it. |
| The principle of this chapter | The idea of the chapter, in one sentence. The programs at work follow it, under titles of their own. |
| What I chose not to do | The choices I did not make when I designed Testoor, and why. |
| The tests behind this chapter | The tests that keep true what the chapter says about the programs. |
| Where the usual way is better | What other ways of testing do better, said plainly. |
| What is built, what is designed | What runs today, and what is planned. |
| Try it yourself | An exercise. Do it before you turn the page. |

The first part begins with the difficulty itself: an agent that proposes changes faster than any person can read them.
