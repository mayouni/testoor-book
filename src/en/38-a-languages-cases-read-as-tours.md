---
id: a-languages-cases-read-as-tours
part: 9
number: 38
title: A language's cases, read as tours
subject: the file of cases beside a language declared in Haro, read by Testoor as tours
says: "Haro keeps, beside each language that it makes, a file of cases, each a sentence with the verdict that its court must give; Testoor reads each case as a step and each thing that the case states as a claim, without changing the file, and Haro's ten files named court_cases.json give 134 cases and 349 claims, all true."
stage:
  built: "testoor cases reads a language's file of cases as it is and runs each case as Haro's own guard runs it: each case a step, each thing it states a claim, judged from the court's lines and its machine form; testoor walk --cases finds every file named court_cases.json under a folder and judges them in one run, writing nothing in the language's folder (Testoor's protocol, version 3, section 6.18); every run of this chapter"
  designed: "the declaration of a language given as data beside its grammar, its kinds, its seats and its codes, which the plan for Testoor on Haro reads in its third phase"
  next: "Haro's files of cases of other shapes read by testoor cases, beside the court_cases.json files of this chapter (Testoor's protocol, version 3, section 6.18)"
status: draft
---

This chapter is about the tests of a language, as Haro keeps them and as Testoor reads them. Haro, Softanza's programming language, declares a language in its own text and makes from the declaration the language's court, the program that accepts or refuses the language's sentences; a sentence is a text written in the language, here a whole file (chapter 37). Beside each language, Haro keeps a file of cases: sentences of the language, each with the verdict, acceptance or refusal, that its court must give. Testoor, this book's testing framework, calls one run of a test a tour, each part of a tour a step, and each result that a test says the program must give a claim. I show the file of cases of the ledger, chapter 37's language for a bank's accounts, how Testoor reads it as a tour without changing a byte of it, and one run over the ten files of cases of that kind in Haro's folder.

## What is usually done

A project that keeps examples with their expected output writes its own program to run them, as chapter 37 says of compilers. Each such program reports in its own form, one with a dot for each test, another with a line for each file, and a team reads each report apart from the tests of its other programs.

## The principle of this chapter

**Haro keeps, beside each language that it makes, a file of cases, each a sentence with the verdict that its court must give; Testoor reads each case as a step and each thing that the case states as a claim, without changing the file, and Haro's ten files named court_cases.json give 134 cases and 349 claims, all true.**

::: figure ch38-cases
Each case of a language's file is read by Testoor as a step, and each thing it states as a claim, without changing the file.
:::

## Before the first command

This chapter's commands start from the folder that chapter 9 sets up, Haro's folder `spike` with this book's examples in it. The ledger's file of cases is `v23/court_cases.json`, the file that the ledger's declaration names (chapter 37), in a folder named for the version of Haro that first made the ledger, 0.23; the courts stand in `spike` itself, the folder above. Open a command window in `spike` and type each command shown after the sign `>`, leaving the sign out. Each run on the page carries the day it was made and the commit of Haro's files, the saved state of them, that it used. Where the page leaves lines out of what a command printed, `…` stands alone on a line; inside a line, `…` stands for a part that changes from one run to the next, such as a time.

## A file of cases

The file holds a name, a comment and a list of cases, in JSON, a format of text for data (chapter 16). Read the ledger's first case.

```file v23/court_cases.json 5-12
```

`id` and `name` name the case; `verb` is the court's verb to run, `check`; `args` the sentence to give it, its path read from the folder of the courts; and the rest is what the court's output must be: `first`, its first line holds `ok`, and `counts`, its lines `count` say 2 accounts and 1 limit. Chapter 37 shows that output in full, eight lines for this sentence. Read the sixth case.

```file v23/court_cases.json 43-49
```

Case L6 runs `diagnose`, the verb that gives a refusal in the court's machine form, on the ledger of two limits on one account. Its key `diagnose` states the refusal that must come: its name, `ONE_LIMIT`, and its cites, the rules that it names, here `right:one-limit-per-account`, a rule written in the ledger's declaration (chapter 37). The case's name says the same in Haro's words: the constraint written by the language's maker refuses under its `CODE` and names what its `CITES` gives, and the words in brackets record that `CITES` on a constraint was built in the version of Haro that made the ledger.

## One file, one tour

`testoor cases` reads a file of cases, and runs each case from the folder that holds the courts, as Haro's guard, Haro's own test program, runs it. Each case is a step of the tour, and each thing that a case states is a claim. Testoor reads the language's name in the declaration that one case of the file names, here case L2's `ledger_v23.haro`, whose first declaration is `DEFINE LANGUAGE ledger`; the court is that name followed by `_court.haro`. It prints its steps and claims in the form that Testoor's protocol sets for its lines (chapter 17): `[testoor stop ...]` opens a step, `stop` being Testoor's printed word for a step, and `[testoor ok ...]` or `[testoor fail ...]` gives a claim and whether it held.

```run err
> testoor cases v23/court_cases.json
[testoor plan 26]
[testoor stop (the language) ledger]
[testoor ok its court ledger_court.haro is in .]
[testoor stop L1 the clean ledger is a sentence: two accounts, one limit]
[testoor ok the first line holds 'ok']
[testoor ok the sentence holds 2 ACCOUNT]
[testoor ok the sentence holds 1 LIMIT]
…
[testoor stop L6 a maker's own CONSTRAINT refuses under its CODE and cites what it CITES (CITES on CONSTRAINT, built here)]
[testoor ok refused as ONE_LIMIT, citing right:one-limit-per-account]
…
```

| The line | What it says |
|---|---|
| `[testoor plan 26]` | the tour holds 26 claims |
| `[testoor stop (the language) ledger]` | a first step, which Testoor adds: the language, read from the declaration that case L2 names |
| `its court ledger_court.haro is in .` | a claim of Testoor's own: the language's court stands in the folder of the courts, written `.`, the folder in which the command runs |
| `[testoor stop L1 …]` | the case L1, as a step, named by its `id` and its `name` |
| `the first line holds 'ok'`, `the sentence holds 2 ACCOUNT` | the case's `first` and `counts`, each a claim |
| `refused as ONE_LIMIT, citing right:one-limit-per-account` | the key `diagnose` of case L6, a claim judged from the court's machine form |

These lines are written for a program to read, and carry no summary. The report for a person comes from `testoor walk`, below. Testoor read the file as Haro wrote it: it reads files of cases and runs courts, and writes nothing in the language's folder.

## Ten files, one run

`testoor walk` runs every test of a folder (chapter 27); with `--cases`, it finds every file named `court_cases.json` under the folder and runs each through `testoor cases`. Each file is one tour, with one step for its language and one for each of its cases. `--prose` asks for Testoor's report of the run, as text for a person, which ends with the exit code that Testoor gives back, the number a command returns when it ends: `exit 0` when every claim held.

```run
> testoor walk . --cases --prose
KEPT        ./v23/court_cases.json  11 stops: 26 kept  (… s)
KEPT        ./v24/court_cases.json  11 stops: 31 kept  (… s)
KEPT        ./v25/court_cases.json  9 stops: 22 kept  (… s)
KEPT        ./v26/court_cases.json  17 stops: 53 kept  (… s)
KEPT        ./v27/court_cases.json  12 stops: 34 kept  (… s)
KEPT        ./v28/court_cases.json  15 stops: 29 kept  (… s)
KEPT        ./v32/court_cases.json  17 stops: 42 kept  (… s)
KEPT        ./v33/court_cases.json  19 stops: 42 kept  (… s)
KEPT        ./v35/court_cases.json  25 stops: 59 kept  (… s)
KEPT        ./v40/court_cases.json  8 stops: 11 kept  (… s)
owned 10 tours, run 10 (two figures, never summed)
  claims: 349 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

The word at the head of each line is the tour's verdict: `KEPT`, every claim of the tour held, `kept` being Testoor's word for a claim that held (chapter 13). The ten files belong to nine languages, each named, as above, in its first step:

| Folder | Language |
|---|---|
| `v23` | `ledger`, chapter 37's language |
| `v24` | `bank`, another language for a bank's accounts |
| `v25` | `clinic` |
| `v26`, `v27` | `z`, a tontine, a savings group whose members pay in turn, in two files |
| `v28` | `notice` |
| `v32` | `grants` |
| `v33` | `medium` |
| `v35` | `panel` |
| `v40` | `door` |

Each folder is named for the version of Haro that first made its language; the folders between them hold other files of Haro's. The ten tours have 144 steps: ten for the languages and 134 for the cases. All 349 claims were kept: 339 are what the cases state, and 10 are Testoor's own, one for each language's court. `owned` counts the tours that the walk found and `run` the tours that it ran, two figures that Testoor keeps apart (chapter 13), so that a tour found and not run is seen. Chapter 39 shows a claim that fails.

## The choices of the design

No file of cases is changed to make Testoor read it. The files are Haro's, written, as their comments say, before their court's code, with any case added later named as such; Testoor reads each case as it stands, and a case written for Haro's guard is a test for Testoor without a line changed.

Testoor does not judge a case by rules of its own. A first line, a count, a word, a refusal's name: each claim reads the court's output by the rules by which Haro's guard reads it, so the two judge a case alike.

## The tests behind this chapter

Among the tests of Testoor's core, the main part of its program, one checks how it reads a file of cases, "a case file is read: its cases, their steps, what each states", and others how it judges an accepted sentence and a refusal. The core's 195 tests, these among them, passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document that describes its records, records in its version 3, section 6.18, a walk of 2 December 2026 on an earlier commit of Haro's files, 31ffd05, whose ten files of cases are the same: the same 134 cases, and Haro's folder unchanged by the run.

## Where the usual way is better

A project's own runner knows its project: it can run the cases in parallel, update an expected output with one command, or skip a case on one system. Testoor runs the cases one after another, as Haro's guard does, and changes no file.

## What is built, what is designed

`testoor cases` and `testoor walk --cases`, run above, are built: a language's file of cases read as it is, each case a step and each thing it states a claim, judged by the rules of Haro's own guard, and every file named `court_cases.json` under a folder judged in one run.

The plan for Testoor on Haro, a document of Softanza's library that orders that work in numbered phases, reads in its third phase the declaration of a language given as data: its grammar, its kinds, the account and the limit of chapter 37, their seats, the parts that each fills, and the codes of its refusals. Haro would give that data beside each language; it is designed.

To build next: Haro's files of cases of other shapes, which Haro keeps beside some of its languages, read by `testoor cases` as the files of this chapter are. Today Testoor names such a file for what it is:

```run err
> testoor cases v12/forms_cases.json
testoor cases: v12/forms_cases.json is not a case file: a cases list, each with an id and a verb
exit: 2
```

## Try it yourself

Open `v12/forms_cases.json` beside `v23/court_cases.json`. Chapter 37 names five things that a case can state about a sentence: it is accepted, it holds so many declarations of a kind, it is refused, the court says these words, and it is refused under a name with its cites. Which of the five does the file of `v12` state, and under which keys? Write down what `testoor cases` would need to learn to read it: that is the next thing to build.

Then a question for you: Testoor added a first step to each tour, and a claim that the language's court is there. What would a file of cases test if its court were missing, and why is that a claim of its own?

The next chapter expects a refusal to come under a given name, and shows a sentence refused under another.
