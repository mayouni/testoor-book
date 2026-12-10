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

This chapter is about what a testing framework may do after a verdict, and where it must halt. A gate has refused a change, or a report shows a function that no test runs: someone must now repair, a person or an AI agent. Testoor, this book's testing framework, can prepare that work. It calls one run of a test a tour, each part of a tour a step, and each result that a test says must come a claim. I show two of its proposals on the bank's program of this part: for the claim that refused a lower ceiling, the list of the functions to suspect; and for a function that no tour runs, a test of six lines with the claim left blank. And I show what happens to that draft when it is run as it is.

## What is usually done

When a test fails, a programmer reads its name, opens the code and searches, starting where experience suggests. Tools that find the cause by themselves, and tools that write tests by themselves, are now offered with AI models inside them: they propose a repair, or produce tests by the hundred, and count each test that passes as covered ground. A test whose expected result was written by the program that also wrote the code checks that the two agree, which is less than checking that either is right.

## The principle of this chapter

**Testoor prepares the work of whoever repairs a mistake, a person or an AI agent: for a claim that was false it lists the functions to suspect, and for a function that no tour runs it drafts a test of six lines, which holds no claim until a person writes one.**

## Before the first command

This last chapter of the part runs where the others do: in Haro's folder `spike`, with this book's examples in it (chapter 9), Haro being Softanza's programming language. The bank's program, `bank.haro`, and its two tests are in the folder `gate` (chapter 42); the bank's ledger, a file in a language made with Haro, its court `ledger_court.haro`, the program that checks a change against the language's rules, and the refinement `ledger/ceiling_low.rfn`, which lowers the ceiling of the account `main` to 500,000, are those of chapter 43. A command is what follows `>`, typed in a command window opened in `spike`. The page gives, under each run, its day and the commit of Haro's files that it used, a commit being one saved state of them. `…` stands for a part left out, or, alone on a line, for lines left out.

## A copy that says what ran

To suspect a function, Testoor must know which functions a tour ran. Chapter 19 shows how: `testoor probe` copies a folder and places in each function of the copy a probe, a line that reports that the function ran. It also writes the graph of the copy, the record of its functions and of their calls.

```run err
> testoor probe gate --into gate-probed --out gate-probed.graph.json
testoor probe: gate copied into gate-probed, 7 file(s)
testoor probe: 3 file(s), 12 function(s) and method(s) probed; the record holds 12 node(s), complete
```

Now give the gate of chapter 43 the lower ceiling, with the tours of the copy. One more option, `--logbook`, asks the gate to write the record of the tours' run, which Testoor's records call a logbook, into a file.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours gate-probed --graph gate-probed.graph.json --points gate/points.json --logbook low.walk.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  1 kept, 1 diverged, 0 unreached, 0 unjudged  seed …  (… s)
      diverged  day_narrated.haro: One day of payments on the account main: the balance stays within the account's ceiling
…
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed
exit 1
```

Refused, as in chapter 43: one claim's result was different from the one expected, `diverged`.

## The functions to suspect

`testoor explain` reads the record of a run and the graph. For each test with a claim that is not true, it gives the claim, the command that runs the test again, and the functions to suspect; `--root` names the folder of the program's files. It answers in two parts, a line of data for a program and a line for a person.

```run err
> testoor explain low.walk.json --graph gate-probed.graph.json --root gate-probed
{"testoor":"explanation",…"proposes":"only: nothing here changes a verdict; walk the replay to see one",…"replay":"testoor walk gate-probed --suffix day_narrated.haro --seed …","red":[{"stop":"One day of payments on the account main","claim":"the balance stays within the account's ceiling","line":8,"state":"diverged"}],"suspects":[{"id":"RoomLeft","file":"bank.haro","line":88,"callers":0,"promise":"The room left under the account's ceiling after such a day.",…},{"id":"BalanceAfterOneDay","file":"bank.haro","line":79,"callers":1,"promise":"The balance at the end of a day: from zero, payments of one amount are posted while the rule allows the day's total.",…}],…}
testoor explain: 1 red tour(s), 1 red claim(s), 2 suspect(s) named; proposals only, no verdict changed
```

| The part | What it says |
|---|---|
| `"proposes":"only: …"` | the record says of itself that it proposes, and changes no verdict |
| `"replay":"testoor walk … --seed …"` | the command that runs this test again with the same seed, the starting number of its random choices (chapter 24) |
| `"red":[…]` | the claims that are not true, `red` in the record's word: here one, with its step, which the record calls a `stop`, and its line in the test |
| `"suspects":[…]` | the functions that the test's text names and that its run reached |
| `"callers":0`, `"callers":1` | how many functions of the program call each one; the least called comes first |
| `"promise":"…"` | the comment written above the function in the program, which says what it promises |

Two suspects, in an order. `RoomLeft()` comes first: nothing else in the program calls it, so a mistake in it touches this test and no other part of the program. `BalanceAfterOneDay()` is called by one function. Beside each, Testoor prints what the function promises, in its authors' words: the repairer can compare the promise with the claim before opening the code.

The list is honest about its size. It holds the functions that the test names, and the cause here is a value, the ceiling, read by `Ceiling()`, which the test does not name. `RoomLeft()` leads there in one call. The list is where to begin.

## A function that no tour runs

Now the opposite case: a function that no claim concerns. Run both tests in the copy, with the graph, and save the record; `--ladder` asks for each function's grade of evidence (chapter 27), `--json` for the record as data, and the last `>`, which is typed, sends it into a file. Then ask for Testoor's report of that record (chapter 19).

```run
> testoor walk gate-probed --graph gate-probed.graph.json --ladder --json > gate-probed.run.json
```

```run
> testoor report gate-probed.run.json --graph gate-probed.graph.json
# Evidence report: gate-probed
…
## 2. What no tour ran
…
| function | file | line | called by | owed or capped |
|---|---|---:|---|---|
| Holder | bank.haro | 98 | no function of the graph | owed |
…
```

One function of twelve: `Holder()`, which gives the holder of the bank's first account, is run by no tour. `owed` says that a tour can be written for it. Ask Testoor for a draft: `--node` names the function, `--load` the program's file that the draft must load, and `--out` the file to write.

```run err
> testoor draft gate-probed.graph.json --node Holder --root gate --load bank.haro --out gate/holder_draft.haro
testoor draft: six lines for Holder (bank.haro:98), written to gate/holder_draft.haro; the claim is the person's to write
```

```file gate/holder_draft.haro
```

Six lines: the program loaded; a step opened, in the form of Testoor's own lines (chapter 17); the function's promise, copied from the comment above it; a call; the result printed; and a last line, a comment, where a person writes the claim. The draft calls the function and shows what it gives. It does not say that what it gives is right.

## A draft holds no claim

Run the draft as it is.

```run
> testoor walk gate --suffix holder_draft.haro --prose
UNJUDGED    gate/holder_draft.haro  1 stops: 0 kept  (… s)
    unjudged  Holder  (… s)
owned 1 tours, run 1 (two figures, never summed)
  claims: 0 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

`UNJUDGED`, and no claim at all in the count: the draft ran, printed "the treasury", and proved nothing. Testoor wrote it under a name that the gate does not read, since the gate takes the files whose names end in `_narrated.haro`: a draft does not enter a team's tests by being written. It becomes a test when a person, who knows who should hold the bank's first account, writes the claim and gives the file its name.

That is the line between what Testoor proposes and what a person decides. Testoor can say where to look and what to call. What the program ought to give is known by the people the program is for, and a claim written by whoever wrote the code would check the code against itself.

## What I chose not to do

I refused to let a proposal change a verdict. The list of suspects and the draft are read by a person or an agent; no record of a run is written by them, and each record that proposes says so in its first words.

I refused to write the expected result into a draft. Testoor ran the function and saw "the treasury"; writing that as the expected result would make a test that passes today and guards whatever the program does today, right or wrong.

I refused to rank suspects by a guess about the cause. The order is a count, how many functions call each one, which a reader can check against the graph.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, hold both proposals: one explains a planted run, with its suspects in order and their promises, and another drafts six lines for a function, in the form of Softanza's library and, since this chapter, in plain Haro for a program that loads a `.haro` file. All 204 tests of the core passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. On 29 November 2026, on that library's own tests of text, `testoor explain` named 33 functions to suspect for 137 claims that were not true, and for one test its first suspect was a function whose own comment said that it gave a fixed result (Testoor's protocol, the document that describes its records, version 3, section 6.16).

## Where the usual way is better

A programmer who knows the code goes straight to the cause, and would have opened `Ceiling()` before reading any list. A tool with an AI model can read the whole program and suggest a repair in words. Testoor's list is short and can be checked line by line against the graph; it is made for the repairer who does not know the code, which an agent, on its first visit, never does.

## What is built, what is designed

Both commands run above are built. `testoor explain` lists, for each test with a claim that is not true, the claim, the command that runs the test again with its seed, and the functions to suspect, those that the test's text names and its run reached, the least called first, each with its promise. `testoor draft` writes six lines for a function: the load, a step, the promise, a call, the result printed, and the line where a person writes the claim. Neither changes a verdict.

Testoor's roadmap, a document of Softanza's library that orders Testoor's own work in phases, names in its phase P7 an AI agent that drafts such a test, its claim included, for a person to accept or refuse. That agent is designed; this chapter's draft waits for a person.

To build next, from section 6.22 of Testoor's protocol: when the tours refuse a refinement, the functions of its cascade, the functions that read the changed value and those that call them (chapter 42), listed first among the suspects. Here that would have put `Ceiling()` at the head of the list.

## Try it yourself

Finish the draft. Copy `gate/holder_draft.haro` to `gate/holder_narrated.haro`, and replace its last line with a claim of your own, written as the tests of this part write theirs: load `../first-test/narrated.haro`, and use `Then` with the words of your claim, the result got and the result that you expect. Run `testoor walk gate --prose`, and read the count of claims. Then ask yourself what you had to know, that Testoor did not, to write the expected result.

Then a question for you: the list of suspects did not hold `Ceiling()`. Follow the graph of chapter 42 from `RoomLeft` downwards, and say at which call a repairer would have met the ceiling.

The next part leaves Haro: it runs Testoor on a program written in another language.
