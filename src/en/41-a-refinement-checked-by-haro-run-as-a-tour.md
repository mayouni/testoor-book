---
id: a-refinement-checked-by-haro-run-as-a-tour
part: 10
number: 41
title: A refinement checked by Haro, run as a tour
subject: the refinements among Haro's own cases, run by Testoor as tours
says: "Haro's own cases include refinements of the bank's ledger: Aicha, an AI agent, proposes to raise an account's ceiling from 5,000,000 to 9,000,000 and is refused at the stage that checks who may propose it; the same change, proposed by someone whom the rule allows, is accepted, and undoing it restores the ledger exactly as it was; Testoor runs these cases as tours, on a copy of the ledger, so that the original stays as it was."
stage:
  built: "testoor cases runs a case that is a refinement: a refused one by the first line of the court, by the name of the refusal and what it cites, and by the six parts of its record; an accepted one by its first line and by its inverse, which must restore the sentence byte for byte; each on a copy of the sentence, in a folder that Testoor removes (Testoor's protocol, version 3, section 6.18); every run of this chapter"
  designed: "Haro's court asking Testoor itself, as a stage of its own, so that one command of the court gives the verdict of the rules and of the tours (Testoor's protocol, version 3, section 6.22)"
  next: "the stage that refused a refinement, read from the court's own record of it, so that Testoor's record names the stage beside the refusal's name (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about a change to a program as the subject of a test. Haro, Softanza's programming language, declares a language, such as the ledger of a bank's accounts, and makes from the declaration the language's court, the program that accepts or refuses its sentences, a sentence being a whole file written in the language (chapter 37). A refinement is a change to one value of a sentence, written down with its author and the author's posture, the level of trust at which the author proposes it; the court judges a refinement in five stages, and its whole check is called the gate (chapter 2). Among the cases that Haro keeps beside the ledger, each a sentence with the verdict that the court must give, some are refinements. I show two of them: the proposal of Aicha, the AI agent of chapter 3, which the court refuses, and the same change by an author whom the rule allows, which it accepts and can undo. And I show how Testoor, this book's testing framework, runs them: one run of a test is a tour, each part of it a step, and each result that the test says must come a claim.

## What is usually done

A team that tests a change to a setting tries it on a copy of its system made for tests, by hand or with a script, and puts the old value back afterwards. The script that puts it back is seldom tested itself. When it leaves a value behind, the next test runs on a system that nobody described, and its result is hard to read.

## The principle of this chapter

**Haro's own cases include refinements of the bank's ledger: Aicha, an AI agent, proposes to raise an account's ceiling from 5,000,000 to 9,000,000 and is refused at the stage that checks who may propose it; the same change, proposed by someone whom the rule allows, is accepted, and undoing it restores the ledger exactly as it was; Testoor runs these cases as tours, on a copy of the ledger, so that the original stays as it was.**

## Before the first command

The folder of this part is Haro's folder `spike`, with this book's examples in it, as chapter 9 sets it up. This chapter uses three things that Haro keeps there: the ledger's court, `ledger_court.haro`; the ledger `ledger/bank.ledger`, two accounts and one limit, beside two refinements of it; and the ledger's file of cases, `v23/court_cases.json`. A command is typed in a command window opened in `spike`, after the sign `>`, which is not typed. Under each run, the page says on which day it was made and with which commit of Haro's files, a commit being one saved state of them. In what a command prints, `…` alone on a line stands for lines that the page leaves out, and `…` inside a line for a part left out.

## The proposal of an agent

Aicha proposes to raise the ceiling of the account `main`, the most that its balance may hold. Read her refinement.

```file ledger/ceiling_llm.rfn 3-8
```

`TARGET` names the value, `FROM` and `TO` its old and new amounts, `AUTHOR` who proposes the change, and `POSTURE` the author's level of trust: `llm`, the lowest of Haro's four levels, the one of an AI model. Give it to the court, with the ledger: `refine` is the court's verb that judges a refinement.

```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_llm.rfn
ledger (line 3): trust: posture :llm below the required floor :external for 'main.CEILING' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", …"cites": ["rule:trust-floor", "article:6"], "language": "ledger", …
```

The first line is for a person. The court refuses at its stage `trust`, the one that checks who may propose the change: the ledger's declaration gives the ceiling a floor, the lowest posture that may change it, which is `external`, the posture of a proposal that comes from another system of the bank; `llm` is below it. The second line is the refusal's record, for a program, written in JSON, a format of text for data: its `code` is the refusal's name, `TRUST_FLOOR`, and its `cites` the rules that it names (chapter 3).

## The same change, in two cases

Haro states both outcomes as cases of the ledger. Read the case of Aicha's proposal.

```file v23/court_cases.json 50-58
```

Case L7 gives the court the ledger and Aicha's refinement, `args`, with the verb `refine`, and states three things: the sentence is refused; the first line holds the words after `first`; and the record on the second line names the refusal `TRUST_FLOOR`, citing the two rules. Now the case of the same change proposed by the bank's core banking system, the program that runs its accounts, at the posture `external`.

```file v23/court_cases.json 68-75
```

Case L9 states that the court accepts, in Haro's word `admitted`, and one thing more: `revert`. With each refinement that it accepts, the court writes the refined ledger to a new file and, beside it, a second refinement that undoes the first, its inverse (chapter 2). `revert` asks that the inverse, given to the court in its turn, bring the ledger back exactly as it was.

## The cases, run as a tour

`testoor cases` runs a file of cases as one tour, each case a step and each thing that a case states a claim (chapter 38). It prints in the form that Testoor's protocol sets for its lines (chapter 17): `[testoor stop ...]` opens a step, `stop` being Testoor's printed word for a step, and `[testoor ok ...]` gives a claim that held.

```run err
> testoor cases v23/court_cases.json
[testoor plan 26]
…
[testoor stop L7 Art. 6 through the trust posture: a model-composed proposal below a knob's floor is refused, the article named, the record citing it]
[testoor ok the first line holds 'trust: posture :llm below the required floor :external for 'main.CEIL...']
[testoor ok the sentence is refused]
[testoor ok the refinement is refused as TRUST_FLOOR, citing rule:trust-floor, article:6, in a record with its six parts]
…
[testoor stop L9 Art. 2 through refinement: the external actor's proposal at the floor is admitted, and the inverse written before it landed restores the ledger byte for byte]
[testoor ok the first line holds 'admitted: main.CEILING 5000000 -> 9000000 [external]']
[testoor ok the inverse restores the sentence byte for byte]
…
```

| The line | What it says |
|---|---|
| `[testoor stop L7 …]` | case L7, as a step; its name is Haro's, and "Art. 6" is the sixth of Softanza's general rules for such languages, the order of the levels of trust (chapter 3) |
| `the sentence is refused` | the first line of the court is not an acceptance |
| `refused as TRUST_FLOOR, citing rule:trust-floor, article:6` | the name of the refusal and what it cites, read from the record on the court's second line |
| `in a record with its six parts` | the record holds the six parts that Haro asks of every refusal's record: its code, its severity, its message, its place, its cites and its language |
| `[testoor stop L9 …]` | case L9; "Art. 2" is the second general rule, that every change can be undone |
| `the inverse restores the sentence byte for byte` | Testoor gave the court's inverse to the court, and compared the ledger that came back with the first one, byte by byte |

For the last claim, Testoor does not take the court's word that the change is undone. It runs the inverse and compares the two files.

## On a copy of the ledger

An accepted refinement makes the court write two files beside the ledger that it was given. So Testoor does not give it Haro's ledger: for each case that is a refinement, it copies the ledger to a folder of its own, outside `spike`, lets the court write there, and removes the folder when the case is judged. Ask the court for the ledger's ceiling after the tour.

```run
> haro ledger_court.haro check ledger/bank.ledger
ok
name main
…
ceiling 5000000
count ACCOUNT 2
count LIMIT 1
```

5,000,000: the ledger is as Haro wrote it, and the folder `ledger` holds no file that the tour made. The next case, and the next tour, start from the same ledger.

## What I chose not to do

I refused to run a refinement on the sentence that the case names. A tour that changes what it tests leaves the next tour another program to test, and the order of the tours would then decide their verdicts.

I refused to believe an undo that was not run. The court says that it wrote an inverse; the claim is that the inverse works, so Testoor runs it and compares bytes.

## The tests behind this chapter

The claims of this chapter are Haro's own cases, which Haro's guard, its own test program, runs at each new version of Haro. On Testoor's side, one test of its core, the main part of its program, checks "a refused refinement's record: its name, its cites, and its six parts", with records that lack a part or carry a cite in the wrong form. The core's 204 tests passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document of Softanza's library that describes its records, tells in its version 3, section 6.18, how a refinement is made on a copy.

## Where the usual way is better

A system made for tests runs the whole of a team's software with the changed setting: its screens, its database, its other programs. A court judges one sentence against the rules of its language, and a case tests that judgment only. Chapters 42 and 43 add the program that reads the sentence.

## What is built, what is designed

`testoor cases`, run above, is built for cases that are refinements: a refused one is judged by the court's first line, by the name of the refusal and what it cites, and by the six parts of its record; an accepted one by its first line and by its inverse, which must restore the sentence byte for byte; each on a copy of the sentence.

Designed, in this book, means described in a document before its code is written. Testoor's protocol describes, in its section 6.22, Haro's court asking Testoor itself as a stage of its own, so that one command of the court gives the verdict of the rules and of the tours. In this part, the order is the other one: Testoor asks the court.

To build next, from the same section: the stage that refused a refinement, read from the court's own record of it, so that Testoor's record names the stage beside the refusal's name. Today the page reads the stage in the court's words, `trust:`.

## Try it yourself

Case L8 of the same file is another refusal at the stage `trust`, on another value. Open `v23/court_cases.json` and the refinement that the case names, `ledger/rule_external.rfn`. Who proposes, at which posture, and what is the floor of the value? Then run the court on it by hand, as above, and compare its two lines with what the case states.

Then a question for you: case L9 asks that the inverse restore the ledger "byte for byte". What would a weaker claim, that the ceiling is 5,000,000 again, fail to see?

The next chapter finds the tours that a refinement concerns.
