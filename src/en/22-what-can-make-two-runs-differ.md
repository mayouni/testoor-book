---
id: what-can-make-two-runs-differ
part: 5
number: 22
title: What can make two runs differ, found in the code
subject: the functions whose result can change from one run to the next
says: "Haro's checker marks each function that, in its own lines, reads the time, chooses at random, reads a file, reads what a person types with Input(), starts another program or loads more code while it runs; Testoor follows the calls on the graph and lists every function that can make two runs differ, by what, and through which calls: in Aicha, Softanza's AI agent, a program of 189 functions written in Haro, 52 can."
stage:
  built: "Haro's checker marks each function that, in its own lines, reads the time, chooses at random, reads a file, reads what a person types with Input(), starts another program or loads more code while it runs (haro check --facts); Testoor follows the calls on the graph and lists every function that can make two runs differ, by what and through which calls (testoor varies); every run of this chapter"
  designed: "in Testoor, a model's reply, the text that an AI model gives back to a program, as one more thing that can make two runs differ, written in the test as the clock and the seed are (the plan for Testoor on Haro, phase 8)"
  next: "every fact of a function in Haro's checker, where the checker gives only the first one that it meets"
status: draft
---

This chapter is about the functions whose result can change from one run of a program to the next. I show how Haro, the programming language of Softanza, the platform of this book's programs, marks such a function by reading its code, and how Testoor, this book's testing framework, follows the calls of the program to list every function that can make two runs differ. The program of this chapter throws two dice: its function `Die()`, a named piece of its code that gives a result, chooses a number at random, and its function `Throw()` asks `Die()` for two of them, which is to call it. A test, a small program that checks the results of another, cannot claim a throw that changes at every run: which functions can change it? Two tools answer: Haro's checker, the part of Haro that reads a program without running it, and the graph, Testoor's record of which function calls which (chapter 18).

## What is usually done

Programmers find out that a test depends on the time, or on chance, when it fails once and passes the next time. Teams call such a test flaky. Many testing tools run a test that failed again, a few times: pytest, a testing tool for programs written in the programming language Python, does it with the addition pytest-rerunfailures, and Maven Surefire, which runs the tests of programs written in Java, with its option to rerun failing tests. Surefire then reports a test that failed and passed on a second run as flaky.

A rerun finds a flaky test after it has failed. The reason, the time or chance or a file, is then searched for by a person, in the code.

## The principle of this chapter

**Haro's checker marks each function that, in its own lines, reads the time, chooses at random, reads a file, reads what a person types with Input(), starts another program or loads more code while it runs; Testoor follows the calls on the graph and lists every function that can make two runs differ, by what, and through which calls: in Aicha, Softanza's AI agent, a program of 189 functions written in Haro, 52 can.**

::: figure ch22-varies
Haro's checker marks the functions that read outside sources; Testoor follows the calls and lists every function that can make two runs differ.
:::

## Before the first command

Work in the folder of chapter 9: Haro's folder `spike`, with this book's examples copied into it, and Haro and Testoor installed as that chapter shows. This chapter uses two of the examples: the folder `dice`, with a program of four functions, and the folder `testoor`, which holds Testoor's clock file, `testoor_clock.haro`: a file of Haro with the functions that a test calls to set the time and the random choices that a program reads (chapters 23 and 24). Open a command window there, and type each command that follows the sign `>`, without the sign. The note under each run gives its day and the commit, one saved state of Haro's files, that it used.

## Two dice and a clock

The program of the folder `dice` throws two dice at random and writes down the time of the throw.

```file dice/dice.haro
```

`#` begins a note that the computer ignores, and `load` brings in the code of another file, here Testoor's clock file. `func` begins a function and `end` closes it; `return` ends the function and gives its result. `Random(5)` is Haro's own function that chooses at random a whole number from 0 to 5, so `1 + Random(5)` is a number from 1 to 6, as on a die. `Die()` throws one die, `Throw()` two, and adds them. `Stamp()` writes a throw as a line of text, with `String()`, which writes a number as text, and `+`, which joins texts; the time comes from `ClockNow()`, the clock file's function that gives the time in milliseconds, thousandths of a second. `Turn()` throws and writes the line.

Which functions can give another result at the next run? Read the code, and decide before you run anything.

## What Haro's checker marks

Haro's checker reads a program without running it. `haro check --facts` asks it for its facts about each function, in JSON, a format of text for data. In what Haro prints, `…` stands for a part of a line left out, or, alone on a line, for lines left out.

```run
> haro check --facts dice/dice.haro
…
"impurity": "direct only: a function that writes a $global, prints with see, or calls random, clock, date, time, epochtime, read, write, fopen, fwrite, fread, remove, system, eval, loadlib, loadlibfile or input, in its own lines; calls are not followed",
"functions": [
  {"file": 0, "name": "Die", …"impure": {"why": "calls Random()", "line": 7}, "calls_static": [], …},
  {"file": 0, "name": "Throw", …"calls_static": ["Die"], …},
  {"file": 0, "name": "Stamp", …"calls_static": ["ClockNow"], …},
  {"file": 0, "name": "Turn", …"calls_static": ["Stamp", "Throw"], …},
…
  {"file": 1, "name": "ClockNow", …"impure": {"why": "calls Clock()", "line": 131}, "calls_static": [], …},
…
```

Read it line by line.

| The line | What it says |
|---|---|
| `"impurity": "direct only: …"` | the rule: a function is marked impure, Haro's word for a function that touches more than its own values, when its own lines write a value that the whole program shares, a global, print, or call one of the functions named: random choices, the clock, files, another program, more code, or what a person types; `calls are not followed` |
| `"name": "Die", … "impure": {"why": "calls Random()", "line": 7}` | `Die()` calls `Random()` on line 7, so it is marked |
| `"name": "Throw", … "calls_static": ["Die"]` | `Throw()` calls `Die()`, and is not marked: its own lines call no `Random()` |
| `"name": "Stamp", … "calls_static": ["ClockNow"]` | `Stamp()` calls `ClockNow()`, and is not marked either |
| `"name": "Turn", …` | nor is `Turn()` |
| `"file": 1, "name": "ClockNow", … "calls Clock()"` | in the second file, the clock file, `ClockNow()` calls Haro's `Clock()`, which counts the time since the program started, and is marked |

The checker marks one of the four functions of the program, `Die()`, and, in the clock file, `ClockNow()` and seven others. But `Throw()` gives another sum when `Die()` does, and `Turn()` another line. The checker looks at each function alone; the calls are the graph's (chapter 18).

## What Testoor follows

`testoor varies` asks Haro for the checker's facts and for the graph of the program, its functions and their calls (chapter 18), and follows each call, back from a marked function to every function that calls it, directly or through others. It writes its record in JSON, and a line for a person.

```run err
> testoor varies dice/dice.haro
{"testoor":"varies",…"functions":17,"vary":5,…"by_kind":{"chance":3,"the clock":3},"listed":[{"id":"Die","ways":[{"kind":"chance",…"why":"calls Random()",…"chain":["Die"]}],…},{"id":"Throw","ways":[{"kind":"chance",…"chain":["Throw","Die"]}],…},{"id":"Stamp","ways":[{"kind":"the clock",…"why":"calls Clock()",…"chain":["Stamp","ClockNow"]}],…},{"id":"Turn","ways":[{"kind":"chance",…"chain":["Turn","Throw","Die"]},{"kind":"the clock",…"chain":["Turn","Stamp","ClockNow"]}],…
testoor varies: 5 of 17 functions can make two runs differ (3 by chance, 3 by the clock); 7 may, the facts giving one reason; …
```

Read the record of `Turn()`, the last of the program's four functions in it.

| The part | What it says |
|---|---|
| `"kind":"chance"`, `"chain":["Turn","Throw","Die"]` | `Turn()` can vary by chance: it calls `Throw()`, which calls `Die()`, which calls `Random()` |
| `"kind":"the clock"`, `"chain":["Turn","Stamp","ClockNow"]` | and by the clock: it calls `Stamp()`, which calls `ClockNow()`, which reads Haro's clock |

The chain is the path of calls from the function to the line that the checker marked, the shortest one. The line for a person counts the whole: 17 functions, the program's four and the clock file's thirteen, since the program loads the clock file; 5 can make two runs differ, 3 by chance and 3 by the clock. `Turn` counts in both, and one of the five is the clock file's: `ClockNow`, by the clock. `7 may` counts seven functions of the clock file whose first fact is that they write a global, a value that the whole program shares: another function reads it at its next call, so writing it can change a later result. The checker gives one fact for each function, the first that it meets, so such a function may also read the time or a file: Testoor counts it apart, as one that may vary, and claims no more.

## In a program of 189 functions

Testoor's protocol, the document that describes its records, gives the same command run on Aicha, Softanza's AI agent, a program written in Haro, on 2 December 2026 (version 3, section 6.19; Aicha at its commit 91c45df, Haro at its commit 31ffd05). 52 of Aicha's 189 functions can make two runs differ: 43 by a file, 19 by the clock, 22 by code loaded while it runs, and none by chance; a function can vary in more than one way, so the three counts add up to more than 52. The longest chain has eight calls, from the function that replies to a person, `Talk`, to `LoadEngine`, which loads more code while Aicha runs. 51 more may vary: their first fact is that they write a global or print, and among them `ReadKnowFile` reads a file that the facts do not name.

A person who reads those 189 functions one by one would have to follow every call of each. On that day, Testoor followed them in half a second.

## The choices of the design

Testoor does not mark a function as safe because the checker did not mark it. The checker looks at each function's own lines; a function that calls a marked one varies as much as it does, and Testoor names it, with the chain that shows why.

Testoor claims no more than the facts give. The checker gives one reason for each function, the first that it meets. A function whose first reason is that it writes a global may also read a file; Testoor counts it as one that may vary, apart from those that can.

## The tests behind this chapter

What this chapter says of Testoor is checked by Testoor's own tests. A test of Testoor's core, the main part of its program, checks the following of the calls: "the facts followed on the graph: every caller varies, by what, through which chain". All 188 tests of the core passed on 2 December 2026, at commit b707d1d8e of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's clock file in Haro has a test of its own in the same library, `base/test/testoor/testoor_clock_face_narrated.haro`: 25 claims, all true, at commit cf49a1eca.

## Where the usual way is better

A rerun finds a flaky test in any language, with no checker and no graph. Testoor's list needs both, and it holds what Haro's checker marks, within the two bounds that its record names: one fact for each function, and no call followed when its function's name is built while the program runs (chapter 20). For a program in another language, Testoor needs a checker of that language to mark its functions.

And a list of what can vary is not a list of what did vary. `Turn()` can give another line at every run; a test that sets the clock and the seed, the starting number of the random choices, makes it give the same one, as the next two chapters show.

## What is built, what is designed

Two things are built, and this chapter's runs use them: Haro's checker marks, with `haro check --facts`, the functions whose own lines touch the time, chance, a file, a person's typing, another program or more code; and Testoor follows the calls, with `testoor varies`, to every function that can make two runs differ.

Designed means that a document describes a thing before its code is written. In Testoor, a model's reply, the text that an AI model gives back to a program, is designed as one more thing that can make two runs differ, written in the test as the clock and the seed are: it is the eighth step of the plan for Testoor on Haro, a document of Softanza's library on what Testoor takes from Haro.

Every fact of a function in Haro's checker, where the checker gives only the first one that it meets, is the next thing to build.

## Try it yourself

Add to `dice/dice.haro` a function `Rules()` that reads a file, `return Read("rules.txt")`, and a function `Game()` that calls `Turn()` and `Rules()`. Before you run anything, write down the chain that `testoor varies` will give for `Game()`, and the kind. Run it and compare.

Then something to decide. `Seed()` and `ClockTo()` are functions of the clock file, and Testoor lists them among those that may vary, since they write globals. A test calls them to make a run the same. Should a function that a test calls to control a run be listed with those that make it vary? Write down your answer and why.

The next chapter shows how a test sets the time that a program reads.
