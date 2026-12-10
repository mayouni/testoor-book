---
id: a-refinement-checked-by-haro-run-as-a-tour
part: 10
number: 41
title: A refinement checked by Haro, run as a tour
subject: the refinements among Haro's own cases, run by Testoor as tours
says: "Haro's own cases include refinements of the bank's ledger: Aicha, an AI agent, proposes to raise an account's ceiling from 5,000,000 to 9,000,000 and is refused at the stage that checks who may propose it; the same change, proposed by someone whom the rule allows, is accepted, and undoing it restores the ledger exactly as it was; Testoor runs these cases as tours, on a copy of the ledger, so that the original stays as it was."
stage:
  built: "testoor cases runs a case that is a refinement: a refused one by the first line of the court, which must be no acceptance, by the name of the refusal and what it cites, and by the six parts of its record; an accepted one by its first line and by its inverse, which must restore the sentence byte for byte; each on a copy of the sentence, in a folder that Testoor removes (Testoor's protocol, version 3, section 6.18); every run of this chapter"
  designed: "Haro's court asking Testoor itself, as a stage of its own, so that one command of the court gives the verdict of the rules and of the tours (Testoor's protocol, version 3, section 6.22)"
  next: "the stage that refused a refinement, read from the court's own record of it, so that Testoor's record names the stage beside the refusal's name (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about a change to a file as the subject of a test. Haro is the programming language of Softanza, the platform of this book's programs, and it makes other languages: it declares one, such as the language in which a bank writes its ledger, and makes from the declaration the language's court, the program that accepts or refuses what is written in that language (chapter 37). A whole file written in such a language is called a sentence; the bank's ledger, `ledger/bank.ledger`, is one. A refinement is a change to one value of a sentence, written down with its author and with its posture, the level of trust at which the change is proposed. The court checks a refinement in five stages, and that whole check is called the gate (chapter 2). Haro keeps, beside the ledger's language, a file of cases: each case gives the court something to judge, and states the verdict that the court must give. Some of these cases are refinements. I show two of them: the proposal of Aicha, the AI agent of chapter 3, which the court refuses, and the same change by an author whom the rule allows, which the court accepts and can undo. Then I show how Testoor, this book's testing framework, runs them. One run of a test is a tour. Each part of a tour is a step. Each result that a test says must come is a claim.

## What is usually done

A team that tests a change to a setting tries it on a copy of its system made for tests, by hand or with a script, and puts the old value back afterwards. The script that puts it back is seldom tested itself. When it leaves a value behind, the next test runs on a system that nobody described, and its result is hard to read.

## The principle of this chapter

**Haro's own cases include refinements of the bank's ledger: Aicha, an AI agent, proposes to raise an account's ceiling from 5,000,000 to 9,000,000 and is refused at the stage that checks who may propose it; the same change, proposed by someone whom the rule allows, is accepted, and undoing it restores the ledger exactly as it was; Testoor runs these cases as tours, on a copy of the ledger, so that the original stays as it was.**

## Before the first command

The folder of this part is Haro's folder `spike`, with this book's examples in it. Chapter 9 sets it up: it installs the two programs that the commands start, `haro` and `testoor`, and copies Haro's files. This chapter uses four of those files.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | the bank's ledger: two accounts, and one daily limit on the first of them, `main` |
| `ledger_court.haro` | the ledger's court |
| `ledger/ceiling_llm.rfn`, `ledger/ceiling_external.rfn` | two refinements of the ledger: the same change, by two authors |
| `v23/court_cases.json` | the file of cases of the ledger's language |

A command is typed in a command window opened in `spike`, after the sign `>`, which is not typed. Under each run, the page says on which day it was made and with which commit of Haro's files, a commit being one saved state of them. In what a command prints, `…` alone on a line stands for lines that the page leaves out, and `…` inside a line for a part left out.

## The proposal of an agent

Aicha proposes to raise the ceiling of the account `main`, the most that its balance may hold. Read the agent's refinement.

```file ledger/ceiling_llm.rfn 3-8
```

`TARGET` names the value, the ceiling of `main`. `KIND` says what sort of value it is: a knob, Haro's word for a number that is turned up or down. `FROM` and `TO` give its old and new amounts. `AUTHOR` says who proposes the change. `POSTURE` gives the proposal's level of trust, which says where it comes from. Haro knows four, from the lowest to the highest (chapter 2): `llm`, a proposal composed by an AI model, of the kind called a large language model; `sandboxed`, one from a program that runs with limited rights; `external`, one from another system of the bank; and `trusted`, one from the people and programs that the bank trusts most. `REASON` is why the author wants this change, and `RATIONALE`, which every declaration in Haro ends with, is why a change of this sort makes sense at all. Aicha writes there that a model may propose a ceiling. The court will decide whether that is so.

Give the refinement to the court, with the ledger: `refine` is the court's verb that judges a refinement.

```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_llm.rfn
ledger (line 3): trust: posture :llm below the required floor :external for 'main.CEILING' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", "message": "trust: …", "span": {"file": "ledger/ceiling_llm.rfn", "line": 3}, "cites": ["rule:trust-floor", "article:6"], "language": "ledger", …
```

The first line is for a person. `line 3` is the line of the refinement's file where the refinement begins. `trust` is the stage that refused, the last of the court's five: structural, constraint, derivation, governance and trust (chapter 2). It is the stage that checks who may propose the change. The ledger's declaration gives each value that may change a lowest posture, which Haro calls the value's floor; the floor of a ceiling is `external`, and `llm` is below it. `Art. 6` names the rule: the sixth of the general rules that Softanza writes for every such language, the order of the levels of trust (chapter 3).

The second line is the same refusal as a record, for a program, written in JSON, a format of text for data. It has six parts, and others after them: its `code`, the name of the refusal, `TRUST_FLOOR`; its `severity`; its `message`, the words of the first line; its `span`, the file and the line; its `cites`, the rules that it names; and its `language`.

## The same change, in two cases

Haro states both outcomes of this change as cases of the ledger. Read the case of Aicha's proposal.

```file v23/court_cases.json 50-58
```

Case L7 gives the court the ledger and Aicha's refinement, `args`, with the verb `refine`. It states three things. The court refuses: `refused`. The court's first line contains the words after `first`. And the record on the second line names the refusal `TRUST_FLOOR` and cites the two rules: `record`. Its `name` is a line written by Haro's authors, who call a proposal by an AI model "model-composed".

Now the case of the same change proposed by the bank's core banking system, the program that runs its accounts, at the posture `external`, in the file `ledger/ceiling_external.rfn`.

```file v23/court_cases.json 68-75
```

Case L9 states that the court's first line contains `admitted: main.CEILING 5000000 -> 9000000 [external]`: `admitted` is Haro's word for accepted, and chapter 2 runs this refinement by hand and shows that line. The case states one thing more: `revert`. With each refinement that it accepts, the court writes the refined ledger to a new file and, beside it, a second refinement that undoes the first, its inverse (chapter 2). `revert` asks that the inverse, given to the court in its turn, bring the ledger back exactly as it was. The words "before it landed", in the case's name, say when the inverse was written: before the change was applied.

## The cases, run as a tour

`testoor cases` runs a file of cases as one tour. Each case is a step, and each thing that a case states is a claim (chapter 38). It prints its lines in the form that Testoor's protocol sets, the protocol being Testoor's rules for the lines that it prints and the records that it writes (chapter 17): `[testoor stop ...]` opens a step, `stop` being Testoor's printed word for a step, and `[testoor ok ...]` gives a claim that is true.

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
| `[testoor plan 26]` | the tour has 26 claims, in the ledger's ten cases |
| `[testoor stop L7 …]` | case L7, as a step, under the name that Haro gave it |
| `the first line holds 'trust: …'` | the court's first line contains the words that the case gives; Testoor shortens a long text with three dots when it prints it |
| `the sentence is refused` | the court's first line is no acceptance: it begins neither with `ok` nor with `admitted:` |
| `refused as TRUST_FLOOR, citing rule:trust-floor, article:6` | the name of the refusal and what it cites, read from the record on the court's second line |
| `in a record with its six parts` | the record has the six parts listed above, each in its form |
| `[testoor stop L9 …]` | case L9; "Art. 2" is the second general rule, that every change can be undone |
| `the first line holds 'admitted: …'` | the court accepted the change |
| `the inverse restores the sentence byte for byte` | Testoor gave the court's inverse to the court, and compared the ledger that came back with the first one, byte by byte |

For the last claim, Testoor does not rely on the court saying that the change can be undone. It runs the inverse and compares the two files.

## On a copy of the ledger

An accepted refinement makes the court write two files beside the ledger that it was given. So Testoor does not give it Haro's ledger. For each case that is a refinement, it copies the ledger to a folder of its own, outside `spike`, lets the court write there, and removes that folder when the case is judged. Ask the court to read Haro's ledger after the tour: `check` is the court's verb that judges a sentence and reads back its first account.

```run
> haro ledger_court.haro check ledger/bank.ledger
ok
name main
…
ceiling 5000000
count ACCOUNT 2
count LIMIT 1
```

The ceiling is 5,000,000, as before the tour, though case L9 raised it to 9,000,000 on its copy. List the folder `ledger`: it holds the files that it held, and none that ends in `.refined`. The next case, and the next tour, start from the same ledger.

## What I chose not to do

I refused to run a refinement on the sentence that the case names. A tour that changes the ledger that it tests leaves the next tour another ledger, and the order of the tours would then decide their verdicts.

I refused to believe an undo that was not run. The court says that it wrote an inverse; the claim is that the inverse works, so Testoor runs it and compares bytes.

I refused a claim of refusal that an acceptance could satisfy. An accepted refinement's first line begins with `admitted:`, which is not `ok` either: a claim that asked only for a first line other than `ok` would be true of it.

## The tests behind this chapter

The claims of this chapter are Haro's own cases, which Haro's guard, its own test program, runs at each new version of Haro. On Testoor's side, two tests of its core, the main part of its program, check what this chapter shows: "a refused refinement's record: its name, its cites, and its six parts", with a record that lacks parts, a record that carries a bare `true`, and names and cites in a wrong form; and "refused is no acceptance: neither ok nor, for a refinement, admitted". The core's 205 tests passed on 10 December 2026, at commit a69cdfbb3 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Section 6.18 of Testoor's protocol, in its version 3, tells how a refinement is made on a copy.

## Where the usual way is better

A system made for tests runs the whole of a team's software with the changed setting: its screens, its database, its other programs. A court judges one sentence against the rules of its language, and a case tests that judgment only. Chapters 42 and 43 add the bank's program, which reads the ledger, and its tests.

## What is built, what is designed

`testoor cases`, run above, is built for cases that are refinements. A refused one is judged by the court's first line, which must be no acceptance, by the name of the refusal and what it cites, and by the six parts of its record. An accepted one is judged by its first line and by its inverse, which must restore the sentence byte for byte. Each runs on a copy of the sentence.

Designed, in this book, means described in a document before its code is written. Testoor's protocol describes, in its section 6.22, Haro's court asking Testoor itself as a stage of its own, so that one command of the court gives the verdict of the rules and of the tours. In this part, the order is the other one: Testoor asks the court.

The same section names what is built next: Testoor's record will give the stage that refused a refinement, read from the court's own record of it, beside the refusal's name. Today a person reads the stage in the court's first line, `trust:`.

## Try it yourself

Case L8 of the same file is another refusal at the stage `trust`, on another value. Open `v23/court_cases.json`, and the refinement that the case names, `ledger/rule_external.rfn`. Who proposes, and at which posture? The floors are in the ledger's declaration, `ledger_v23.haro`, in the list `FLOOR` near its end: find the floor of the value that this refinement changes. Then run the court on the refinement by hand, as above, and compare its two lines with what the case states.

Then a question for you: case L9 asks that the inverse restore the ledger "byte for byte". What would a weaker claim, that the ceiling is 5,000,000 again, fail to see?

The next chapter brings in the bank's program, and finds which of its tests a refinement concerns.
