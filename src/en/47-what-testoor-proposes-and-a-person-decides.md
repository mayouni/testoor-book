---
id: what-testoor-proposes-and-a-person-decides
part: 10
number: 47
title: What Testoor proposes, and a person decides
subject: what Testoor prepares for whoever repairs a mistake, and what it leaves to a person
says: "Testoor prepares the work of whoever repairs a mistake, a person or an AI agent: for a claim that was false it lists the functions to suspect, and for a function that no tour runs it drafts a test of six lines, which holds no claim until a person writes one."
stage:
  built: "testoor explain lists, for each test with a claim that is not true, the claim, the command that runs the test again with its seed, and the functions to suspect, those that the test's text names and its run reached, the least called first, each with the promise written above it; testoor draft writes six lines for a function, in plain Haro for a program that loads a .haro file: the load, a step, the promise, a call, the result printed, and the line where a person writes the claim; neither changes a verdict (Testoor's protocol, version 3, section 6.16); every run of this chapter"
  designed: "an AI agent that drafts such a test, its claim included, for a person to accept or refuse (Testoor's roadmap, phase P7)"
  next: "for a refinement refused on its tours, the functions of the refinement's cascade listed first among the functions to suspect (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about what a testing framework may do after a verdict, and what it must leave alone. Some words first. Testoor is this book's testing framework. One run of a test is a tour, each part of a tour is a step, and each result that a test says must come is a claim. A refinement is a change to one value of a file that a program reads, and the gate of this part, Testoor's command `testoor gate`, keeps a refinement when the tests that it concerns pass and refuses it when a claim is false (chapter 43).

A gate has refused a change, or a report shows a function that no test runs. Someone must now repair, a person or an AI agent, and Testoor can prepare that work. I show two of its proposals on the bank's program of this part. For the claim that refused a change, it lists the functions to suspect. For a function that no test runs, it writes a test of six lines with the claim left blank. Then I run that draft as it is.

## What is usually done

When a test fails, a programmer reads its name, opens the code and searches, starting where experience suggests. Tools that find the cause by themselves, and tools that write tests by themselves, are now sold with AI models inside them: they propose a repair, or write tests by the hundred, and count each test that passes as a part of the program that is tested. A test whose expected result was written by the program that also wrote the code checks that the two agree, which is less than checking that either is right.

## The principle of this chapter

**Testoor prepares the work of whoever repairs a mistake, a person or an AI agent: for a claim that was false it lists the functions to suspect, and for a function that no tour runs it drafts a test of six lines, which holds no claim until a person writes one.**

## Before the first command

The commands start the programs `haro` and `testoor`, which chapter 9 installs, in the folder `spike` of Haro, Softanza's programming language, with this book's examples in it. A command is what follows `>`, typed on one line in a command window opened in `spike`.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | a bank's ledger, the list of its accounts and of the limits on them, in a language made with Haro: its first account, `main`, has a ceiling of 5,000,000, the most that its balance may hold, and a daily limit of 1,000,000 |
| `ledger_court.haro` | the ledger's court, the program that checks a refinement of the ledger against the rules of its language |
| `ledger/ceiling_low.rfn` | a refinement: the ceiling of `main` lowered to 500,000 (chapter 5) |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger: twelve functions (chapter 42) |
| `branch/day_narrated.haro`, `branch/message_narrated.haro` | two tests of that program |
| `branch/points.json` | a list, by the program's authors, of which function of the program reads which value of the ledger |

The page gives, under each run, its day and the commit of Haro's files that it used, a commit being one saved state of them. `…` stands for a part left out, or, alone on a line, for lines left out.

## A copy that says what ran

To suspect a function, Testoor must know which functions a test ran. Chapter 19 shows how: `testoor probe` copies a folder and places in each function of the copy a probe, a line that reports that the function ran. With `--out`, it also writes the graph of the copy, the record of its functions and of their calls.

```run err
> testoor probe branch --into branch-probed --out branch-probed.graph.json
testoor probe: branch copied into branch-probed, 4 file(s)
testoor probe: 3 file(s), 12 function(s) and method(s) probed; the record holds 12 node(s), complete
```

Four files copied, three of them written in Haro, and a probe in each of the twelve functions. A node is the record's word for a function, and `complete` says that the record holds every call of the program.

One of the copied tests is about a day of payments. It makes two claims, each with `Then`: its words, the result that the program gives, and the result expected.

```file branch/day_narrated.haro 7-8
```

`BalanceAfterOneDay(100000)` posts payments of 100,000 to an empty account while the daily limit allows, to post a payment being to write it into an account: ten payments, 1,000,000. `RoomLeft(100000)` is the ceiling less that balance.

Now give the gate of chapter 43 the lower ceiling, with the tests of the copy. After the word `gate` come the court, the ledger and the refinement; then the folder of the tests, `--tours`, the graph, `--graph`, and the list of points, `--points`. One more option, `--logbook`, asks the gate to write the record of the tests' run, which Testoor's records call a logbook, into a file.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours branch-probed --graph branch-probed.graph.json --points branch/points.json --logbook low.walk.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  1 kept, 1 diverged, 0 unreached, 0 unjudged  seed …  (… s)
      diverged  day_narrated.haro: One day of payments on the account main: the balance stays within the account's ceiling
…
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed
exit 1
```

The court accepted the change, in the lines left out, and the gate ran the test of a day on the ledger with the lower ceiling. One claim is true, `kept`. One had a result different from the one expected, `diverged`: with a ceiling of 500,000 and a day of 1,000,000, the room left is negative. The gate refuses the change, removes the changed ledger that the court had written, and gives back the exit code 1, the number that a command returns when it ends.

## The functions to suspect

`testoor explain` reads the record of a run and the graph. For each test with a claim that is not true, it gives the claim, the command that runs the test again, and the functions to suspect; `--root` names the folder of the program's files. It prints two lines: one of data, for a program, and one for a person.

```run err
> testoor explain low.walk.json --graph branch-probed.graph.json --root branch-probed
{"testoor":"explanation",…"proposes":"only: nothing here changes a verdict; walk the replay to see one",…"replay":"testoor walk branch-probed --suffix day_narrated.haro --seed …","red":[{"stop":"One day of payments on the account main","claim":"the balance stays within the account's ceiling","line":8,"state":"diverged"}],"suspects":[{"id":"RoomLeft","file":"bank.haro","line":88,"callers":0,"promise":"The room left under the account's ceiling after such a day.",…},{"id":"BalanceAfterOneDay","file":"bank.haro","line":79,"callers":1,"promise":"The balance at the end of a day: from zero, payments of one amount are posted while the rule allows the day's total.",…}],…}
testoor explain: 1 red tour(s), 1 red claim(s), 2 suspect(s) named; proposals only, no verdict changed
```

| The part | What it says |
|---|---|
| `"proposes":"only: …"` | the record says of itself that it proposes, and changes no verdict |
| `"replay":"testoor walk … --suffix … --seed …"` | the command that runs this one test again: `testoor walk` runs the tests of a folder, `--suffix` names the test, and `--seed` gives the run the same seed, the starting number of its random choices (chapter 24) |
| `"red":[…]` | the claims that are not true, `red` in the record's word: here one, with its step, which the record calls a `stop`, its line in the test, and its verdict, `diverged` |
| `"suspects":[…]` | the functions that the test's text names and that its run reached: the two that the test's two lines call |
| `"callers":0`, `"callers":1` | how many functions of the program call each one; the least called comes first |
| `"promise":"…"` | the comment written above the function in the program, which says what it promises |

Two suspects, in an order. `RoomLeft()` comes first: nothing else in the program calls it, so a mistake in it would touch this test and no other part of the program. `BalanceAfterOneDay()` is called by one function. Beside each, Testoor prints what the function promises, in its authors' words: the repairer can compare the promise with the claim before opening the code.

The list does not name the cause. The cause here is a value, the ceiling, and the function that reads it, `Ceiling()`, is not in the list, since the test does not name it. `RoomLeft()` calls `Ceiling()`: the first suspect is one call away from the cause. The list is where to begin.

## A function that no test runs

Now the opposite case: a function that no test runs, so that no claim says anything about it. Run both tests in the copy, with the graph, and save the record. `--ladder` asks for the grade of evidence of each function (chapter 27), `--json` for the record as data, and the last `>`, which is typed, sends it into a file. Then ask for Testoor's report of that record (chapter 19).

```run
> testoor walk branch-probed --graph branch-probed.graph.json --ladder --json > branch-probed.run.json
```

```run
> testoor report branch-probed.run.json --graph branch-probed.graph.json
# Evidence report: branch-probed
…
## 2. What no tour ran
…
| function | file | line | called by | owed or capped |
|---|---|---:|---|---|
| Holder | bank.haro | 98 | no function of the graph | owed |
…
```

The table has one row: of the program's twelve functions, one is run by no test. `Holder()` gives the holder of the bank's first account. `owed` says that a test can be written for it. Ask Testoor for a draft: `--node` names the function; `--root` the folder of the program as its authors wrote it, where the draft will stand; `--load` the program's file that the draft must load; and `--out` the file to write.

```run err
> testoor draft branch-probed.graph.json --node Holder --root branch --load bank.haro --out branch/holder_draft.haro
testoor draft: six lines for Holder (bank.haro:98), written to branch/holder_draft.haro; the claim is the person's to write
```

```file branch/holder_draft.haro
```

Six lines. The first loads the program. The second opens a step, with a line in the form that Testoor reads, `[testoor stop Holder]` (chapter 17). The third is the function's promise, copied from the comment above it. The fourth calls the function. The fifth prints what it gave. The sixth is a comment, where a person writes the claim. The draft calls the function and shows its result. It does not say that the result is right.

## A draft holds no claim

Run the draft as it is. `--prose` asks for Testoor's report as text for a person.

```run
> testoor walk branch --suffix holder_draft.haro --prose
UNJUDGED    branch/holder_draft.haro  1 stops: 0 kept  (… s)
    unjudged  Holder  (… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

| The line | What it says |
|---|---|
| `UNJUDGED    branch/holder_draft.haro  1 stops: 0 kept` | the test's verdict: it ran, with one step, and no claim of it is true, because it makes none |
| `unjudged  Holder` | its one step, which judged nothing |
| `owned 1 tours, run 1` | one test found, one test run |
| `claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged` | no claim at all in the count |
| `exit 0` | no claim was false, so the command gives back 0 |

The draft called `Holder()`, which gives "the treasury" for the bank's ledger, and proved nothing. Testoor wrote it under a name that the gate does not read, since the gate takes the files whose names end in `_narrated.haro`: a draft does not join a team's tests by being written. It becomes a test when a person, who knows who should hold the bank's first account, writes the claim and gives the file its name.

That is the line between what Testoor proposes and what a person decides. Testoor can say where to look and what to call. What the program ought to give is known by the people the program is for. A claim written by whoever wrote the code would check the code against itself.

## What I chose not to do

I refused to let a proposal change a verdict. The list of suspects and the draft are read by a person or an agent; neither writes the record of a run, and each record that proposes says so in its first words.

I refused to write the expected result into a draft. Testoor ran the function and got "the treasury"; writing that as the expected result would make a test that passes today and protects whatever the program does today, right or wrong.

I refused to rank suspects by a guess about the cause. The order is a count, how many functions call each one, which a reader can check against the graph.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, check the two proposals. One gives `testoor explain` a small run prepared for it, with one false claim, and checks the suspects, their order and their promises. The other checks the six lines of a draft in its two forms: the one that the tests of Softanza's library use, and plain Haro, for a program that loads a file written in Haro, as the bank's program is. All 205 tests of the core passed on 10 December 2026, at commit a69cdfbb3 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document of that library that describes Testoor's records, gives a larger run in its version 3, section 6.16: on 29 November 2026, on the library's own tests of text, `testoor explain` named 33 functions to suspect for 137 claims that were not true.

## Where the usual way is better

A programmer who knows the code goes straight to the cause, and would have opened `Ceiling()` before reading any list. A tool with an AI model can read the whole program and suggest a repair in words. Testoor's list is short and can be checked line by line against the graph. It is made for the repairer who does not know the code, and an agent on its first visit to a program is such a repairer.

## What is built, what is designed

Two commands of this chapter are new to this book, and both are built. `testoor explain` lists, for each test with a claim that is not true, the claim, the command that runs the test again with its seed, and the functions to suspect: those that the test's text names and its run reached, the least called first, each with its promise. `testoor draft` writes six lines for a function: the load, a step, the promise, a call, the result printed, and the line where a person writes the claim. Neither changes a verdict.

Testoor's roadmap, a document of Softanza's library that orders Testoor's own work in phases, names in its phase P7 an AI agent that drafts such a test, its claim included, for a person to accept or refuse. That agent is designed. This chapter's draft waits for a person.

Section 6.22 of Testoor's protocol names what is built next. When the tests refuse a refinement, `testoor explain` will list first the functions of its cascade: the functions that read the changed value, and those that call them (chapter 42). Here that would put `Ceiling()` at the head of the list.

## Try it yourself

Finish the draft, as the person who knows the bank. Open `ledger/bank.ledger`, and read who holds its first account. Then save this test, which makes the draft's call inside a claim:

```text
load "bank.haro"
load "../first-test/narrated.haro"

Scenario("The holder of the bank's first account")
Then("the first account is held by the treasury", Holder(), "the treasury")
```

Save it as `branch/holder_narrated.haro`, and run `testoor walk branch --prose`. The count of claims goes from 4 kept to 5 kept. What did you have to know, that Testoor did not, to write the last word of the claim?

Then a question for you: suppose the agent that wrote `Holder()` also wrote this claim, by running the function and copying what it gave. Which mistakes in `Holder()` would such a claim find, and which would it never find?

The next part leaves Haro: it runs Testoor on a program written in another language.
