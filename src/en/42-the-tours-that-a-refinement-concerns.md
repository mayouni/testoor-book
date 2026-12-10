---
id: the-tours-that-a-refinement-concerns
part: 10
number: 42
title: The tours that a refinement concerns
subject: the cascade of a refinement, and the tours that the gate runs for it
says: "The functions that read the value that a refinement changes, which the program's authors list, and the functions that call them, are called the refinement's cascade; from the cascade, the graph gives the tours to run, as chapter 21 shows for any change, and the gate runs them on the program as the refinement would leave it."
stage:
  built: "testoor gate asks the court first and, when the court accepts, finds the refinement's cascade, the functions that a points file lists as reading the value and their callers in the program's graph, selects the tours whose source names a function of the cascade, and runs them on the sentence as the refinement leaves it, whose path it gives each tour in TESTOOR_SUBJECT; a graph that is not complete selects every tour (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "a refinement that states its cascade in its own text, as Haro's design allows, with the gate holding the stated cascade to the graph's (Testoor's protocol, version 3, section 6.22)"
  next: "for a refinement refused on its tours, the functions of the cascade listed first among the functions to suspect (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about which tests to run for one change. Chapter 5 showed a change that respects every rule of its language and breaks the program: no rule runs the program, only its tests do. A refinement is a change to one value of a sentence, a file written in a language made with Haro, Softanza's programming language; the court, the program that Haro makes for the language, checks the refinement against the language's rules, and the whole check is the gate (chapter 2). Testoor, this book's testing framework, calls one run of a test a tour, and each result that a test says must come a claim. I show a bank's program beside its ledger, the list in which its authors say which function reads which value, the graph of the program, and the command `testoor gate`, which asks the court and then runs the tours that the refinement concerns, and only those.

## What is usually done

Before a setting is changed, a careful team asks who uses it. Someone searches the code for the setting's name, reads what he finds, and decides which tests to run; or the team runs all its tests, to be sure, and waits. The first way depends on the search and on the reader. The second takes the same time for a change of one word as for a change of the whole program.

## The principle of this chapter

**The functions that read the value that a refinement changes, which the program's authors list, and the functions that call them, are called the refinement's cascade; from the cascade, the graph gives the tours to run, as chapter 21 shows for any change, and the gate runs them on the program as the refinement would leave it.**

## Before the first command

Work in Haro's folder `spike`, with this book's examples, as chapter 9 leaves it. This part's example is in the folder `gate`: the bank's program, `bank.haro`, two tests of it, and two small files of settings; the ledger and its refinements are Haro's, in the folder `ledger`, and the ledger's court is `ledger_court.haro` (chapter 37). Each command is shown after the sign `>` and typed without it, in a command window opened in `spike`. The page dates each run and names the commit of Haro's files, the saved state of them, that the run used. Testoor prints `exit 0` or `exit 1` itself at the end of a report: the exit code, the number that a command gives back when it ends. `…` stands for a part that changes from one run to the next, or, alone on a line, for lines left out.

## A program beside its ledger

The bank's program reads four values of the ledger: the ceiling of the first account, `main`, the most that its balance may hold; the daily limit; the limit's rule; and the words of its message. Each value is read by one function.

```file gate/bank.haro 45-60
```

`Ledger()` gives the text of the ledger, and `NumberAfter()` and `TextAfter()` find a value in it after its word. Other functions use these four. Two of them matter here.

```file gate/bank.haro 78-90
```

`BalanceAfterOneDay()` posts payments of one amount to an empty account, one after the other, while the limit's rule allows the day's total, a posting being an entry of money on an account; `RoomLeft()` gives the room that such a day leaves under the ceiling. So `RoomLeft()` depends on the ceiling without reading it itself: it calls `Ceiling()`.

The folder holds two tests, each written with the functions `Scenario`, `Given`, `When` and `Then` of chapter 10. One is about a day of payments.

```file gate/day_narrated.haro
```

The other, `message_narrated.haro`, is about the words of the limit's message, and calls `Refusal()`.

## Which function reads which value

Which function reads the ceiling? The program's authors say so, in a file of points, a point being Haro's word for a value that a refinement may change.

```file gate/points.json
```

Each line names a value by its seat, the word that the ledger writes before it; the functions that read it, `read_by`; and its tier, a number for what a mistake in that value would cost, which chapter 44 uses. Testoor does not guess this list. It is four lines that the people who wrote the four functions can write and check.

## From the readers to the tours

The readers are where the cascade starts. The graph of the program gives the rest: its functions as dots, and each call as a line (chapter 18). Ask Testoor for it.

```run err
> testoor graph gate/bank.haro --out gate.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

```graph gate.graph.json
```

Twelve functions, sixteen calls, and `complete`: the record holds every call of this program. Now ask which tours a change to `Ceiling()` concerns, as chapter 21 does for a change to any function.

```run err
> testoor impact gate.graph.json --changed Ceiling --tours gate
{"testoor":"logbook","kind":"impact",…"changed":["Ceiling"],…"selected":["day_narrated.haro"],"skipped":["message_narrated.haro"],"reach":["Ceiling","RoomLeft"],…}
testoor impact: selected 1 of 2 tours; the change reaches 2 node(s) by calls the compiler bound, …
```

| The part | What it says |
|---|---|
| `"changed":["Ceiling"]` | the function that reads the value changed |
| `"reach":["Ceiling","RoomLeft"]` | that function and every function that calls it, directly or through others: the cascade |
| `"selected":["day_narrated.haro"]` | the tours whose text names a function of the cascade: the test of a day calls `RoomLeft()` |
| `"skipped":["message_narrated.haro"]` | the test of the message names no function of the cascade, and is left out |

## The gate asks the court, then runs the tours

`testoor gate` does these steps in one command, for a refinement. Give it the court, the ledger and the refinement of chapter 2, which raises the ceiling of `main` from 5,000,000 to 9,000,000, with the folder of the tours, the graph and the points.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_external.rfn --tours gate --graph gate.graph.json --points gate/points.json
testoor gate: main.CEILING 5000000 -> 9000000, proposed by the-core-banking-system [external]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   CEILING is read by Ceiling; the change reaches Ceiling, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed …  (… s)
  policy    the default: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 3
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

| The line | What it says |
|---|---|
| `testoor gate: main.CEILING …` | what is proposed, by whom, and at which posture, the author's level of trust |
| `rules     admitted …` | the gate asked the court first: it accepted, in Haro's word admitted, through its five stages (chapter 2), and wrote the refined ledger to a new file, `ledger/bank.ledger.refined` |
| `cascade   …` | the seat of the value, its reader from the file of points, and the reach of that reader in the graph |
| `tours     1 of 2 concern it …` | the tours selected, and the tour left out |
| `evidence  2 kept …` | the two claims of the tour held, `kept` being Testoor's word for a claim that held |

The last three lines are the subject of chapters 43 and 44. Stay with the line `evidence`: on which ledger did the test run? The court never changes the ledger that it is given; it writes the refined ledger beside it. Testoor gives each tour the place of that refined file, in a variable named `TESTOOR_SUBJECT`, and the program reads it.

```file gate/bank.haro 3-11
```

`SysGet()` reads a variable that the command window, or the program that started this one, set. Under the gate, the program reads the ledger as the refinement would leave it, with a ceiling of 9,000,000; run alone, it reads the bank's own ledger.

A graph that says it is not complete cannot say which tours a change leaves alone (chapter 21): the gate then runs every tour of the folder.

## What I chose not to do

I refused to let Testoor guess which function reads a value. A search for the word `CEILING` in the code would find the function today and could miss it tomorrow, when someone builds the word from two pieces; the list of points is short, and its authors answer for it.

I refused to run every tour for every refinement. A gate that takes minutes for a change of one word teaches people to go around it; and a tour that has nothing to do with the value adds no evidence for the change.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, hold what this chapter shows of the gate: "the points: a target is found by its seat, without regard to case", and "the court's first line: an admitted refinement, its posture, its stages and its undo". All 204 tests of the core passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. The choice of the tours is the one of chapter 21, with its own tests. Testoor's protocol, the document of Softanza's library that describes its records, gives the gate's steps in its version 3, section 6.22, with the runs of this part, made on 4 and 10 December 2026.

## Where the usual way is better

Running every test needs no list and no graph, and it cannot leave out a test by mistake: a list of points that forgets a reader leaves out the tours of that reader. A team that keeps such a list gains minutes at each change, and owes the list the care that it gives its code.

## What is built, what is designed

`testoor gate`, run above, is built: it asks the court first and, when the court accepts, finds the cascade, the functions that the file of points lists as reading the value and their callers in the program's graph, selects the tours whose text names a function of the cascade, and runs them on the sentence as the refinement leaves it.

Haro's design lets a refinement state its cascade in its own text, where it becomes a claim. Testoor's protocol describes, in its section 6.22, the gate holding that stated cascade to the graph's. It is designed: described there, with its code to come.

To build next, from the same section: when the tours refuse a refinement, the functions of its cascade listed first among the functions to suspect (chapter 47).

## Try it yourself

Ask Testoor which tours a change to the limit's rule concerns: `testoor impact gate.graph.json --changed Rule --tours gate`. Before you run it, follow the lines of the graph from `Rule` upwards and write down the reach that you expect. Then do the same for `Message`.

Then a question for you: suppose a new function, `Fee()`, reads the ceiling directly, and nobody adds it to the file of points. Which tours does the gate leave out, and how would the team find out?

The next chapter reads the gate's verdict, and shows a refinement that the tours refuse.
