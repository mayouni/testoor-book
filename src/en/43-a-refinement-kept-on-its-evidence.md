---
id: a-refinement-kept-on-its-evidence
part: 10
number: 43
title: A refinement kept on its evidence
subject: the gate's verdict on a refinement, from the tours that concern it, and the record that a kept refinement carries
says: "The gate keeps a refinement when the tours that concern it pass, and refuses it, with the false claim named, when one does not; each refinement that is kept carries the record of its run and the seed of that run, so the same evidence can be run again and the refinement can be undone."
stage:
  built: "testoor gate keeps a refinement that the court accepts when its tours ran to their end and no claim's result was different, and, for a proposal below trusted on a value of tier 2 or more, when a tour concerns it and no claim was left unreached or unjudged; it writes its record, with the tours run, each claim's verdict and the run's seed, beside the sentence; it refuses the refinement at a sixth stage, evidence, naming each claim that is not true, removes what the court wrote, and puts back the refined sentence of an earlier refinement; testoor gate --again chooses and runs the tours again from the files that a record names, gives them the record's seed, and compares each claim (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "the gate's record named by the court's own history of refinements, beside each refinement's inverse (Testoor's protocol, version 3, section 6.22)"
  next: "at each refinement of a value, the claims run compared with those of the last record written for that value, and each claim that is no longer there listed (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about the verdict of a gate that runs the program. A bank's ledger is one file, `ledger/bank.ledger`. The ledger is written in a small language made with Haro, the programming language of Softanza, the platform of this book's programs. Haro calls such a file a sentence, and the program that checks it a court. A new amount proposed for one of its values is a refinement, and the court accepts or refuses it on the language's rules, in five stages (chapter 2). A test states results that must come, and each is a claim. Testoor, this book's testing framework, runs the test: that run is a tour, and each part of it is a step. The seed of a run is the number from which a program's random choices start (chapter 24). The gate of this part is Testoor's command `testoor gate`, which asks the court, then runs the tests that the refinement concerns (chapter 42).

Here I read what the gate decides from those tests. One refinement is kept, and I show the record that it leaves. The same tests are run again from that record. One refinement that every rule accepts is refused by one claim. And a kept refinement is undone.

## What is usually done

A change to a setting is approved by a person, on a screen or in a meeting, and the tests that were run for it, if any, are a line in a report: "tests passed". Weeks later, when the change is suspected, nobody can say which tests, on which version, with which data. The change itself is undone by typing the old value again, if someone wrote it down.

## The principle of this chapter

**The gate keeps a refinement when the tours that concern it pass, and refuses it, with the false claim named, when one does not; each refinement that is kept carries the record of its run and the seed of that run, so the same evidence can be run again and the refinement can be undone.**

::: figure ch43-gate
The gate keeps a refinement when the tours that concern it pass, with its record and seed, and refuses it, naming the false claim, when one does not.
:::

## Before the first command

The commands start the programs `haro` and `testoor` in Haro's folder `spike`, with this book's examples in it; chapter 9 installs both and sets up the folder. In a command window opened there, type what follows `>` on the page.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | the bank's ledger: two accounts, and a daily limit of 1,000,000 on the first, `main`, whose ceiling, the most that its balance may hold, is 5,000,000 |
| `ledger_court.haro` | the ledger's court |
| `ledger/ceiling_external.rfn`, `ledger/ceiling_low.rfn` | two refinements of the ceiling of `main` |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger (chapter 42) |
| `branch/day_narrated.haro`, `branch/message_narrated.haro` | two tests of that program: one about a day of payments, one about the words of a message |
| `branch/points.json` | a list, by the program's authors, of which function of the program reads which value of the ledger. Haro calls a value that a refinement may change a point, and this file the list of points |

Each run on the page carries its day and the commit of Haro's files that it used, a commit being one saved state of them. The gate needs the graph of the program, the record of its functions and of their calls (chapter 18). Make it first. Testoor's line says that the record has twelve functions, which it calls nodes, and sixteen calls, which it calls edges, and that it is complete: no call of the program is missing.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

The test of a day makes two claims, each with `Then`: its words, the result that the program gives, and the result expected.

```file branch/day_narrated.haro 7-8
```

To post a payment is to write it into an account. `BalanceAfterOneDay(100000)` posts payments of 100,000 to an empty account while the daily limit allows, and `RoomLeft(100000)` is the ceiling minus that balance.

## A refinement kept

Give the gate the refinement of chapter 2: the bank's core banking system, the program that runs its accounts, raises the ceiling of `main` from 5,000,000 to 9,000,000. After the word `gate` come the court, the ledger and the refinement; then the folder of the tests, the graph and the list of points. `--seed 5` gives the run its seed; without it, Testoor draws one. The command is typed on one line.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_external.rfn --tours branch --graph branch.graph.json --points branch/points.json --seed 5
testoor gate: main.CEILING 5000000 -> 9000000, proposed by the-core-banking-system [external]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   CEILING is read by Ceiling; the change reaches Ceiling, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed 5  (… s)
  policy    the default: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 3
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

| The line | What it says |
|---|---|
| `testoor gate: main.CEILING …` | what is proposed, and by whom; `[external]` is the proposal's level of trust, the one of a proposal that comes from another system of the bank |
| `rules     admitted …` | the court accepted, in Haro's word admitted, and names its five stages, the five checks that chapter 2 explains one by one |
| `cascade   …` | the list of points says that the function `Ceiling` reads this value, and the graph that `RoomLeft` calls `Ceiling`: these are the functions that the change reaches |
| `tours     1 of 2 concern it` | the test of a day names one of those functions, and is run; the folder's other test does not, and is left out |
| `evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged` | the test's two claims are true, `kept`; none had a result different from the one expected, `diverged`; none was left unreached by a test that halted before it; none went unjudged, a test having gone past it without checking it (chapter 13) |
| `seed 5` | the seed of the run. Testoor gives it to each test in a variable, `TESTOOR_SEED`, and a test that makes random choices starts them from it (chapter 24). The tests of this chapter make none |
| `policy    …` | what the gate asks of the evidence. A tier is a number that the program's authors give each value for what a mistake in it would cost, and this value has tier 3. `trusted` is the highest of Haro's four levels of trust, and `external` is below it. So the line says: for a value of tier 2 or more, a proposal below `trusted` needs every claim true. Chapter 44 is about this line |
| `KEPT` | the gate's verdict on the refinement, in capital letters: it is kept. In small letters, `kept` is the verdict of a claim |
| `ledger/bank.ledger.refined` | the ledger as the refinement leaves it, which the court wrote to a new file; `ledger/bank.ledger` itself is never changed |
| `its inverse in …` | the refinement that undoes this one, which the court wrote at the same time |
| `its evidence in …` | the record of this run, which Testoor wrote |
| `exit 0` | the exit code, the number that the command gives back when it ends: 0, kept |

## What a kept refinement carries

Read the record that the gate wrote, in JSON, a format of text for data, one part to a line.

```file ledger/bank.ledger.evidence.json
```

| The part | What it holds |
|---|---|
| `testoor`, `protocol` | what this record is, a record of the gate, and the version of Testoor's rules for records in which it is written |
| `verdict`, `stage`, `why` | the gate's verdict, `kept`; a refused refinement has here the stage that refused and the reason |
| `court`, `sentence`, `refinement` | the three files given to the gate |
| `target`, `from`, `to`, `author`, `posture` | what the refinement states: the value, its old and new amounts, who proposes it, and the proposal's level of trust |
| `rules` | the court's verdict and the stages that the refinement passed; for a refusal, its name, `code`, and its words |
| `point`, `cascade`, `complete` | the value's name in the ledger, its `seat`; the function that reads it; the tier of the value; the functions that the change reaches; and whether the graph has every call of the program |
| `tours`, `graph`, `points` | the folder of the tests, those run, `walked`, and those left out, and the two files that chose them |
| `policy` | what the gate asked of the evidence: `agent_from_tier` is the tier from which every claim must be true for a proposal below `trusted` |
| `seed` | the seed of the run |
| `counts`, `claims` | how many claims had each verdict, and every claim by its test, its step, which the record calls a `stop`, and its verdict, which it calls a `state`; `unperceived` counts the claims left to a person's eye or ear (Part VIII) |
| `refined`, `inverse` | the two files that the court wrote |

The record names everything that the same run needs. Ask Testoor to make that run again: `--again` reads a record, asks the court once more, chooses the tests again from the files that the record names, runs them with the record's seed, and compares each claim with the record's.

```run
> testoor gate --again ledger/bank.ledger.evidence.json
testoor gate: main.CEILING 5000000 -> 9000000, proposed by the-core-banking-system [external]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   CEILING is read by Ceiling; the change reaches Ceiling, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed 5
THE SAME    2 claim(s), each in the state that ledger/bank.ledger.evidence.json holds, with its seed
exit 0
```

The seed is 5 again, read from the record. `THE SAME`: each claim has today the verdict that the record gives it. When a claim gets another verdict today, or is no longer made, or is new, the line says `DIFFERS`, each such claim is listed, and the command gives back 1.

## A refinement that the tests refuse

Now the refinement of chapter 5, which this book's examples hold: the core banking system lowers the ceiling of `main` to 500,000.

```file ledger/ceiling_low.rfn
```

Every rule of the ledger accepts it: the ceiling is a number that may be turned up or down, which Haro calls a knob, and its author may change it. Give it to the gate.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours branch --graph branch.graph.json --points branch/points.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   CEILING is read by Ceiling; the change reaches Ceiling, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  evidence  1 kept, 1 diverged, 0 unreached, 0 unjudged  seed …  (… s)
      diverged  day_narrated.haro: One day of payments on the account main: the balance stays within the account's ceiling
  policy    the default: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 3
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed, and ledger/bank.ledger.refined is the one kept before
exit 1
```

| The line | What it says |
|---|---|
| `rules     admitted …` | the five stages of the court passed, as in chapter 5 |
| `evidence  1 kept, 1 diverged` | one claim is true, and one had a result different from the one expected |
| `diverged  day_narrated.haro: …` | that claim, by its test, its step and its words: after a day of payments at the limit, the balance does not stay within the ceiling |
| `REFUSED     at the stage of evidence` | the gate's verdict, and the stage that gave it: a sixth one, after the court's five |
| `what the court wrote for it is removed` | the court had written a refined ledger and an inverse for this refinement, under the names of the first refinement's files; Testoor deletes them |
| `ledger/bank.ledger.refined is the one kept before` | and puts back the two files of the first refinement, which it had set aside before asking the court |
| `exit 1` | refused |

A day at the limit posts ten payments, 1,000,000, into an account that could then hold 500,000: the bank's program posts by the daily limit, and does not look at the ceiling when it posts. The court could not see the conflict: no rule of the ledger relates a limit to its account's ceiling (chapter 5). The test of a day runs the program, and the gate now reads its verdict before the change is kept.

The run also shows which ledger the test read. Testoor gives each test the place of the refined ledger in a variable, `TESTOOR_SUBJECT`, and the bank's program reads the file named there (chapter 42). With the bank's own ceiling of 5,000,000, the claim would be true.

This chapter has made three ledgers. The bank's own, `ledger/bank.ledger`, has its ceiling of 5,000,000: nothing changed it. The refined ledger of the first refinement has 9,000,000. The refined ledger of the second had 500,000, and is deleted. Ask the court to read the refined ledger that is there.

```run
> haro ledger_court.haro check ledger/bank.ledger.refined
ok
name main
…
ceiling 9000000
count ACCOUNT 2
count LIMIT 1
```

9,000,000: the refused refinement left the folder as it found it.

## Undoing a kept refinement

A kept refinement can be undone. Its record names its inverse, the file that the court wrote for it. The inverse is a refinement too, of the refined ledger: give both to the gate, as you gave it the first refinement.

```run
> testoor gate ledger_court.haro ledger/bank.ledger.refined ledger/bank.ledger.revert.rfn --tours branch --graph branch.graph.json --points branch/points.json
testoor gate: main.CEILING 9000000 -> 5000000, proposed by the-core-banking-system [external]
…
KEPT        ledger/bank.ledger.refined.refined; its inverse in ledger/bank.ledger.refined.revert.rfn; its evidence in ledger/bank.ledger.refined.evidence.json
exit 0
```

The court accepted the way back, the test of a day passed on it, and the gate kept it. Its result is in a new file once more, with one more `.refined` at the end of its name. Ask the court to read that file: `check` is the court's verb that judges a sentence and reads back its first account.

```run
> haro ledger_court.haro check ledger/bank.ledger.refined.refined
ok
name main
…
ceiling 5000000
count ACCOUNT 2
count LIMIT 1
```

5,000,000 again.

This run also shows how one refinement follows another. Each refinement that the gate keeps leaves three files, named after the ledger that it was given: the refined ledger, the inverse and the record. A second refinement of the same ledger would replace them. So the next refinement is given the ledger that the last one left, as the undo was here, and each kept refinement then has its own three files.

## The choices of the design

The gate does not say only yes or no. A refused refinement names the claim that refused it, in the words of the test, so the person or the agent that proposed the change knows what it broke.

No refinement is kept without the means to check it again. A verdict that cannot be made again cannot be checked later; the record names the files, the tests and the seed, and `--again` uses them.

A refused refinement leaves no trace. The court writes its files before the tests run, since the tests must read the refined ledger; when the tests refuse, Testoor removes those files and puts back what stood there.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, check the decision and the record. Their names are: "the stage of evidence: what refuses every posture, what refuses an agent, what a trusted author may keep", a posture being Haro's word for an author's level of trust; "two walks compared: a claim in another state, and a claim that only one walk holds", a walk being the record's word for a run; and "the record names what was proposed, what was walked and with which seed, and reads back its claims". The core's 205 tests passed on 10 December 2026, at commit 0d2f46e9d of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document of that library that describes Testoor's records, gives the gate of this chapter in its version 3, section 6.22. Its section 6.15 gives an earlier gate of the same kind, for programs that load Softanza's library: a test of 35 claims checked that gate on 29 November 2026.

## Where the usual way is better

A person who approves a change can weigh what no test states: a promise made to a customer, a rule that arrives next month. The gate reads the tests and nothing else. It decides what a team has written as claims, and leaves the rest to the people who approve.

## What is built, what is designed

Built, and run above: `testoor gate` keeps a refinement that the court accepts when its tests ran to their end and no claim's result was different, and writes its record beside the sentence. For a proposal below `trusted` on a value of tier 2 or more, as in this chapter, it also asks that a test concern the change and that no claim be left unreached or unjudged (chapter 44). It refuses at a sixth stage, evidence, naming each claim that is not true; it then removes what the court wrote, and puts back the refined sentence of an earlier refinement. `testoor gate --again` chooses and runs the tests again from the files that a record names, with its seed, and compares each claim.

A court made by Haro writes a history of the refinements of a sentence when the language's declaration asks for one; this ledger's does not. Such a history naming the gate's record, beside each refinement's inverse, is described in section 6.22 of Testoor's protocol. That link is designed: it is in the document, and its code is to be written.

The gate's next addition, by that section: at each refinement of a value, it will compare the claims that it ran with those of the last record written for that value, and list each claim that is no longer there. Chapter 46 makes that comparison with a command of its own.

## Try it yourself

Run the gate on the lower ceiling again, with one more option at the end of the command: `--out refused.json`. A refused refinement leaves no record beside the ledger, and `--out` asks for one, in the file named, here in `spike`. The files of the earlier runs can stay where they are. Open `refused.json`, read its parts `stage` and `why`, and find the claim that refused among its `claims`.

Then propose a ceiling that the tests accept and the bank might want. Copy `ledger/ceiling_low.rfn` to a new file, and change its `TO` to `"1000000"`. The first line of that file is a comment; "at the point's floor" says there that the proposal comes at the lowest level of trust that may change a ceiling. Give the new file to the gate. Before you run it, say which verdict you expect for each of the test's two claims, shown above, and why the second is close.

The next chapter asks more evidence of an AI agent than of a trusted author.
