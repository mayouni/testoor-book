---
id: the-tours-that-a-refinement-concerns
part: 10
number: 42
title: The tours that a refinement concerns
subject: the cascade of a refinement, and the tours that the gate runs for it
says: "A refinement's cascade is the functions that read the value it changes, which the program's authors list, and the functions that call them, which the program's graph gives; the tests that name a function of the cascade are the tours to run, and the gate runs them on the program as the refinement would leave it."
stage:
  built: "testoor gate asks the court first and, when the court accepts, finds the refinement's cascade, the functions that a points file lists as reading the value and their callers in the program's graph, selects the tours whose text names a function of the cascade, and runs them on the sentence as the refinement leaves it, whose path it gives each tour in TESTOOR_SUBJECT; a graph that is not complete selects every tour (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "a refinement that states its cascade in its own text, as Haro's design allows, with the gate comparing the stated cascade with the graph's (Testoor's protocol, version 3, section 6.22)"
  next: "for a refinement refused on its tours, the functions of the cascade listed first among the functions to suspect (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about which tests to run for one change. Chapter 5 showed a change that respects every rule of its language and breaks the program: no rule runs the program, only its tests do.

Haro is the programming language of Softanza, the platform of this book's programs. Haro makes other languages, such as the one in which a bank writes its ledger. A whole file written in such a language is called a sentence: the bank's ledger is one. For each language, Haro also makes a program that checks what is written in it, the language's court.

A refinement is a change to one value of a sentence, with its author and its level of trust. Chapter 2 calls the court's check of a refinement a gate. This part adds the program's tests to that check: from here on, the gate is the command `testoor gate` of Testoor, this book's testing framework. Testoor calls one run of a test a tour, and each result that a test says must come is a claim. The graph of a program is the record of its functions and of the calls between them (chapter 18).

I show four things: a bank's program, which reads the ledger; the list in which the program's authors say which function reads which value; the graph of the program; and the command `testoor gate`, which asks the court and then runs the tests that the refinement concerns, and only those.

## What is usually done

Before a setting is changed, a careful team asks who uses it. Someone searches the code for the setting's name, reads what the search finds, and decides which tests to run; or the team runs all its tests, to be sure, and waits. The first way depends on the search and on the person who reads its results. The second takes the same time for a change of one word as for a change of the whole program.

## The principle of this chapter

**A refinement's cascade is the functions that read the value it changes, which the program's authors list, and the functions that call them, which the program's graph gives; the tests that name a function of the cascade are the tours to run, and the gate runs them on the program as the refinement would leave it.**

::: figure ch42-cascade
A refinement's cascade: the functions that read the value, listed by the authors, and their callers from the graph; the tests that name them are the tours to run.
:::

## Before the first command

The commands of this chapter start two programs, `haro` and `testoor`, in Haro's folder `spike`, with this book's examples in it. Chapter 9 installs both and sets up the folder. These are the files of this chapter.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | the bank's ledger, a file of Haro's |
| `ledger_court.haro` | the ledger's court, which Haro made from the declaration of the ledger's language, `ledger_v23.haro` |
| `ledger/ceiling_external.rfn` | a refinement: the ceiling of the first account raised to 9,000,000 (chapter 2) |
| `branch/bank.haro` | the program that the bank's branches run, an example of this book |
| `branch/day_narrated.haro`, `branch/message_narrated.haro` | two tests of that program |
| `branch/points.json` | the list of which function reads which value |

Each command is shown after the sign `>` and typed without it, in a command window opened in `spike`. The page dates each run and names the commit of Haro's files, the saved state of them, that the run used. `…` stands for a part that changes from one run to the next, or, alone on a line, for lines left out.

## A program beside its ledger

Read the bank's ledger.

```file ledger/bank.ledger
```

Two accounts, `main` and `petty`, each with its holder, its currency and its ceiling, the most that its balance may hold; and one daily limit on `main`, with its amount, `DAILY`, its rule and the words of its message. The bank's program reads five of these values. A refinement may change four of them: the ceiling of the first account, and the limit's daily amount, its rule and its message. Each of the four is read by one function. The fifth is the holder of the first account, which the function `Holder()` reads.

```file branch/bank.haro 45-60
```

`Ledger()` gives the text of the ledger, and `NumberAfter()` and `TextAfter()` find a value in it after its word. Other functions use these four. Two of them matter here.

```file branch/bank.haro 78-90
```

To post a payment is to write it into an account. `BalanceAfterOneDay()` posts payments of one amount to an empty account, one after the other, while the limit's rule allows the day's total; a function `Allowed()`, which chapter 45 shows, applies the rule. `RoomLeft()` gives the room that such a day leaves under the ceiling. So `RoomLeft()` depends on the ceiling without reading it itself: it calls `Ceiling()`.

The folder holds two tests, each written with the functions `Scenario`, `Given`, `When` and `Then` of chapter 9. One is about a day of payments.

```file branch/day_narrated.haro
```

`Then` makes a claim: its words, the result that the program gives, and the result expected. The first claim says that payments of 100,000, posted up to the daily limit of 1,000,000, come to 1,000,000: ten payments, which the claim checks by their total. The second says that the room left under the ceiling is not negative. The other test, `message_narrated.haro`, is about the words of the limit's message, and calls a function named `Refusal()`.

## Which function reads which value

Which function reads the ceiling? The program's authors say so, in a file of points. A point is Haro's word for a value that a refinement may change.

```file branch/points.json
```

Each line names a value by its seat, the word that the ledger writes before it; the functions that read it, `read_by`; and its tier, a number for what a mistake in that value would cost, which chapter 44 uses. A refinement names its value by the account or the limit, a dot and the seat, as in `main.CEILING`; that name is its target. The list goes by the seat alone: for the gate, a change to the ceiling of either account concerns the functions that read a ceiling. Testoor does not guess this list. It is four lines that the people who wrote the four functions can write and check.

## From the readers to the tours

The readers are where the cascade starts, and the graph gives the rest. Ask Testoor for the graph of the program.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

A node is the record's word for a function, and an edge its word for a call: twelve functions, sixteen calls. `complete` says that the record holds every call of this program.

```graph branch.graph.json
```

Each line of the graph goes from a function to a function that it calls. Now ask which tests a change to `Ceiling()` concerns, as chapter 21 does for a change to any function: `--changed` names the function, and `--tours` the folder of the tests.

```run err
> testoor impact branch.graph.json --changed Ceiling --tours branch
{"testoor":"logbook","kind":"impact",…"changed":["Ceiling"],…"selected":["day_narrated.haro"],"skipped":["message_narrated.haro"],"reach":["Ceiling","RoomLeft"],…}
testoor impact: selected 1 of 2 tours; the change reaches 2 node(s) by calls the compiler bound, …
```

| The part | What it says |
|---|---|
| `"changed":["Ceiling"]` | the function named after `--changed`: the one that reads the value |
| `"reach":["Ceiling","RoomLeft"]` | that function and every function that calls it, directly or through others: the cascade |
| `"selected":["day_narrated.haro"]` | the tests whose text names a function of the cascade: the test of a day calls `RoomLeft()` |
| `"skipped":["message_narrated.haro"]` | the test of the message names no function of the cascade, and is left out |
| `the change reaches 2 node(s)` | the size of the cascade. In "calls the compiler bound", bound is a verb: these are the calls that Haro's compiler, the part of Haro that reads a program before it runs, tied to one function each |

## The court first, then the tours

`testoor gate` does all of this in one command, for a refinement. Its first three words after `gate` are the court, the ledger and the refinement, here the one of chapter 2, which raises the ceiling of `main` from 5,000,000 to 9,000,000. Then come the folder of the tests, `--tours`, the graph, `--graph`, and the file of points, `--points`. The command is typed on one line.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_external.rfn --tours branch --graph branch.graph.json --points branch/points.json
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
| `testoor gate: main.CEILING …` | what is proposed, and by whom; `[external]` is the proposal's level of trust, which Haro calls its posture: it comes from another system of the bank |
| `rules     admitted …` | the gate asked the court first, and the court accepted, in Haro's word admitted, through its five stages (chapter 2) |
| `cascade   …` | the seat of the value, its reader from the file of points, and the reach of that reader in the graph |
| `tours     1 of 2 concern it …` | the test selected, and the test left out |
| `evidence  2 kept, …` | the two claims of the test are true, `kept` being Testoor's word for a claim that is true; the three other counts are the other verdicts that a claim can get (chapter 13). `seed …` is a number that Testoor draws for the run and gives to the tests (chapter 24) |

The line `policy` says how much evidence the gate asks for this value and this proposal (chapter 44). `KEPT`, in capital letters, is the gate's verdict on the refinement: it leaves the refined ledger in place, with a record of this run (chapter 43). `exit 0` is the exit code, the number that a command gives back when it ends. Stay with the line `evidence`. On which ledger did the test run?

The court never changes the ledger that it is given. It writes the refined ledger to a new file beside it, `ledger/bank.ledger.refined`, the file that the line `KEPT` names. Testoor gives each test the place of that file, in a variable named `TESTOOR_SUBJECT`, and the program reads it.

```file branch/bank.haro 3-11
```

`SysGet()` reads a variable that the program which started this one has set. Under the gate, the bank's program reads the ledger as the refinement would leave it, with a ceiling of 9,000,000. Run alone, it reads the bank's own ledger, with 5,000,000: a test is run from its own folder, `branch`, from which `../ledger/bank.ledger` is that ledger. Both claims of the test are true with either ceiling, so this run alone does not show which ledger was read. Chapter 43 shows it, with a refinement that makes one claim false on the refined ledger only.

A graph that says it is not complete cannot say which tests a change leaves alone (chapter 21): the gate then runs every test of the folder.

## The choices of the design

Testoor does not guess which function reads a value. A search for the word `CEILING` in the code would find the function today and could miss it tomorrow, when someone builds the word from two pieces; the list of points is short, and its authors are responsible for it.

The gate does not run every test for every refinement. A gate that takes minutes for a change of one word teaches people to go around it; and a test that has nothing to do with the value adds no evidence for the change.

## The tests behind this chapter

What the gate does with files, the court and the tests is measured by the runs of this part, made on 4 and 10 December 2026, which Testoor's protocol, the document of Softanza's library that describes Testoor's records, gives in its version 3, section 6.22. The parts of the gate that decide without running anything are checked by tests of Testoor's core, the main part of its program. One of them is "the points: a target is found by its seat, without regard to case", a target being the value that a refinement names. The choice of the tests is the one of chapter 21, with its own tests. All 205 tests of the core passed on 10 December 2026, at commit 0d2f46e9d of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

Running every test needs no list and no graph, and it cannot leave out a test by mistake: a list of points that forgets a reader leaves out the tests of that reader. A team that keeps such a list runs fewer tests at each change, and owes the list the care that it gives its code.

## What is built, what is designed

`testoor gate`, run above, is built. It asks the court first. When the court accepts, it finds the cascade: the functions that the file of points lists as reading the value, and their callers in the program's graph. It selects the tests whose text names a function of the cascade, and runs them on the sentence as the refinement leaves it.

Haro's design lets a refinement state its cascade in its own text. Section 6.22 of Testoor's protocol describes the gate comparing that stated cascade with the one that the graph gives. This comparison is designed: it is in the document, and its code is to be written.

Next on that section's list: when the tests refuse a refinement, Testoor will list the functions of its cascade first among the functions to suspect (chapter 47).

## Try it yourself

Ask Testoor which tests a change to the limit's rule concerns, with the graph made above: `testoor impact branch.graph.json --changed Rule --tours branch`. Before you run it, find in the graph the functions that call `Rule`, then the functions that call those, and write down the reach that you expect. Then do the same for `Message`.

Then a question for you: suppose a new function, `Fee()`, finds the ceiling in the ledger's text by itself, without calling `Ceiling()`; a new test of fees calls it; and nobody adds `Fee` to the list of points. Would the gate run the test of fees for a change to the ceiling? Say why, from the list of points and from the graph.

The next chapter reads the gate's verdict, and shows a refinement that the tests refuse.
