---
id: a-refinement-kept-on-its-evidence
part: 10
number: 43
title: A refinement kept on its evidence
subject: the gate's verdict on a refinement, from the tours that concern it, and the record that a kept refinement carries
says: "The gate keeps a refinement when the tours that concern it pass, and refuses it, with the false claim named, when one does not; each refinement that is kept carries the record of its run and the seed of that run, so the same evidence can be run again and the refinement can be undone."
stage:
  built: "testoor gate keeps a refinement that the court accepts when its tours ran to their end and no claim's result was different, and writes its record, with the tours run, each claim's verdict and the run's seed, beside the sentence; it refuses the refinement at a sixth stage, evidence, naming each claim that is not kept, and removes what the court wrote, a refined sentence kept before staying in place; testoor gate --again runs a record's tours again with its seed and compares each claim (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "the gate's record named by the court's own history of refinements, beside each refinement's inverse (Testoor's protocol, version 3, section 6.22)"
  next: "at each refinement of a value, the claims run compared with those of the last record kept for that value, and each claim that is no longer there listed (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about the verdict of a gate that runs the program. A refinement is a change to one value of a sentence, a file in a language made with Haro, Softanza's programming language; the language's court, the program that Haro makes for it, accepts or refuses the refinement on the language's rules, in five stages (chapter 2). Chapter 42 added the tours: Testoor, this book's testing framework, calls one run of a test a tour and each result that a test says must come a claim, and its command `testoor gate` asks the court, then runs the tours that the refinement concerns. Here I read what the gate decides from those tours: one refinement kept, with the record that it leaves; the same tours run again from that record; one refinement that every rule accepts and one claim refuses; and the way back from a kept refinement.

## What is usually done

A change to a setting is approved by a person, on a screen or in a meeting, and the tests that were run for it, if any, are a line in a report: "tests passed". Weeks later, when the change is suspected, nobody can say which tests, on which version, with which data. The change itself is undone by typing the old value again, if someone wrote it down.

## The principle of this chapter

**The gate keeps a refinement when the tours that concern it pass, and refuses it, with the false claim named, when one does not; each refinement that is kept carries the record of its run and the seed of that run, so the same evidence can be run again and the refinement can be undone.**

## Before the first command

The commands run in Haro's folder `spike` with this book's examples, the folder of chapter 9, in a command window opened there; `>` opens a command on the page and is not typed. The bank's program, its two tests and its file of points are in the folder `gate` (chapter 42); the ledger, its court `ledger_court.haro` and the refinements are in `spike` and in `ledger`. Each run on the page carries its day and the commit of Haro's files that it used, a commit being one saved state of them. Make the graph of the program first, the record of its functions and of their calls (chapter 18), which the gate reads.

```run err
> testoor graph gate/bank.haro --out gate.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## A refinement kept

Give the gate the refinement of chapter 2: the bank's core banking system, the program that runs its accounts, raises the ceiling of the account `main`, the most that its balance may hold, from 5,000,000 to 9,000,000.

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

The court accepted the refinement, the line `rules`, and one tour concerns it, the lines `cascade` and `tours`, as chapter 42 shows. Read the rest.

| The line | What it says |
|---|---|
| `evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged` | the tour's two claims held: none had a different result, none was left unreached by a test that halted, none went unjudged (chapter 13) |
| `seed …` | the seed of the run, the starting number of its random choices (chapter 24), which Testoor drew and wrote down |
| `policy    …` | what the gate asks of the evidence, by who proposes and by the value's tier (chapter 44) |
| `KEPT` | the gate's verdict: the refinement is kept |
| `ledger/bank.ledger.refined` | the ledger as the refinement leaves it, written by the court |
| `its inverse in …` | the refinement that undoes this one, written by the court in the same step |
| `its evidence in …` | the record of this run, written by Testoor |
| `exit 0` | the exit code, the number that the command gives back when it ends: 0, kept |

## What a kept refinement carries

The file `ledger/bank.ledger.evidence.json` is the record of the refinement at the gate, in JSON, a format of text for data. These are its parts.

| The part | What it holds |
|---|---|
| `verdict` | `kept` |
| `court`, `sentence`, `refinement` | the three files given to the gate |
| `target`, `from`, `to`, `author`, `posture` | what the refinement states: the value, its old and new amounts, who proposes it, and at which level of trust |
| `rules` | the court's answer, and the stages that the refinement passed |
| `point`, `cascade` | the value's seat, the functions that read it, its tier, and the functions that the change reaches |
| `tours` | the folder of the tours, those run and those left out |
| `seed` | the seed of the run |
| `counts`, `claims` | how many claims had each verdict, and every claim by its tour, its step and its verdict |
| `refined`, `inverse` | the two files that the court wrote |

The record names everything that the same run needs. Ask Testoor to make it again: `--again` reads a record, asks the court once more, runs the same tours with the record's seed, and compares each claim with the record's.

```run
> testoor gate --again ledger/bank.ledger.evidence.json
testoor gate: main.CEILING 5000000 -> 9000000, proposed by the-core-banking-system [external]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   CEILING is read by Ceiling; the change reaches Ceiling, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed …
THE SAME    2 claim(s), each in the state that ledger/bank.ledger.evidence.json holds, with its seed
exit 0
```

`THE SAME`: each claim has today the verdict, which the record calls its state, that it had when the refinement was kept. If the program or a test had changed since, the line would say `DIFFERS`, with each claim that has another verdict, and the command would give back 1.

## A refinement that the tours refuse

Now the refinement of chapter 5, which this book's examples hold: the core banking system lowers the ceiling of `main` to 500,000.

```file ledger/ceiling_low.rfn
```

Every rule of the ledger accepts it: the ceiling is a number, and its author may change it. Give it to the gate.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours gate --graph gate.graph.json --points gate/points.json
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
| `evidence  1 kept, 1 diverged` | one claim held, and one had a result different from the one expected, `diverged` |
| `diverged  day_narrated.haro: …` | the claim, by its test, its step and its words: after a day of payments at the limit, the balance does not stay within the ceiling |
| `REFUSED     at the stage of evidence` | the gate's verdict, and the stage that gave it: a sixth one, after the court's five |
| `what the court wrote for it is removed` | the refined ledger and the inverse of this refinement are deleted |
| `ledger/bank.ledger.refined is the one kept before` | the file of that name is again the ledger of the first refinement, which the gate had set aside |
| `exit 1` | refused |

A day at the limit posts 1,000,000, and the account could hold 500,000. The court could not see it: no rule of the ledger relates a limit to its account's ceiling (chapter 5). The test of a day runs the program, and the gate now reads its verdict before the change is kept. Ask the court for the ceiling of the ledger that stands.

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

## The way back

A kept refinement can be undone. Its record names its inverse, which the court wrote before the refinement was kept; give it to the court with the refined ledger, as in chapter 2.

```run
> haro ledger_court.haro refine ledger/bank.ledger.refined ledger/bank.ledger.revert.rfn
admitted: main.CEILING 9000000 -> 5000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.refined.revert.rfn
```

The undo is a refinement too: it passes the court, and it can pass the gate, in place of the court alone, when the team wants its tours run as well.

## What I chose not to do

I refused a gate that says only yes or no. A refused refinement names the claim that refused it, in the words of the test, so the person or the agent that proposed the change knows what it broke.

I refused to keep a refinement without the means to check it again. A verdict that cannot be made again is a memory; the record holds the files, the tours and the seed, and `--again` uses them.

I refused to let a refused refinement leave a trace. The court writes its files before the tours run, since the tours must read the refined ledger; when the tours refuse, Testoor removes those files and puts back what stood there.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, hold the decision and the record: "the stage of evidence: what refuses every posture, what refuses an agent, what a trusted author may keep", "two walks compared: a claim in another state, and a claim that only one walk holds", and "the record names what was proposed, what was walked and with which seed, and reads back its claims", a walk being the record's word for a run of a tour. The core's 204 tests passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. In that library, the same stage of evidence was first built for programs that load it, and measured on 29 November 2026 by a test of 35 claims (Testoor's protocol, the document that describes its records, version 3, section 6.15); section 6.22 gives the gate of this chapter.

## Where the usual way is better

A person who approves a change can weigh what no test states: a promise made to a customer, a rule that arrives next month. The gate reads the tours and nothing else. It decides what a team has written as claims, and leaves the rest to the people who approve.

## What is built, what is designed

Built, and run above: `testoor gate` keeps a refinement that the court accepts when its tours ran to their end and no claim's result was different, and writes its record beside the sentence; it refuses at a sixth stage, evidence, naming each claim that is not kept, and removes what the court wrote, a refined sentence kept before staying in place; `testoor gate --again` runs a record's tours again with its seed and compares each claim.

Haro's court keeps its own history of the refinements of a sentence. Testoor's protocol describes, in its section 6.22, the gate's record named in that history, beside each refinement's inverse; it is designed there.

Next, from the same section: at each refinement of a value, the claims run compared with those of the last record kept for that value, and each claim that is no longer there listed. Chapter 46 makes that comparison with a command of its own.

## Try it yourself

Run the gate on the lower ceiling again with one more option, `--out refused.json`, and open the file: a refused refinement leaves no record beside the ledger, and `--out` asks for one. Find in it the claim that refused, and the stage.

Then propose a ceiling that the tours accept and the bank might want: copy `ledger/ceiling_low.rfn` to a new file, change its `TO` to 1,000,000, and give it to the gate. Before you run it, say which verdict you expect for each of the tour's two claims, and why the second is close.

The next chapter asks more evidence of an AI agent than of a trusted author.
