---
id: a-refinement-and-its-gate
part: 1
number: 2
title: A refinement, and the gate it must pass
subject: a refinement
says: "A program marks some of its values, the numbers and words that it works with, as open to change, such as the highest amount that a bank account may hold, called its ceiling; a refinement is a change to such a value, it says who proposes it, a person or an AI agent, and a gate checks it against the rules that the program's authors wrote for that value before it is kept, and the gate can undo it later."
stage:
  built: "in Haro, a language declares the values that may change and the lowest trust that may change each one; a refinement of one of them is checked in five stages, written to a new file when it is accepted, and its inverse is written in the same step; every run of this chapter"
  designed: "every named thing of a Haro program open to refinement by the language, and one gate over all of them (Haro's tenth principle)"
  next: "the gate's evidence stage fed by Testoor's record, as Part X shows"
status: draft
---

This chapter is about a refinement: what it is, who proposes it, and the gate that checks it before it is kept. A refinement is a change to a program, written down with the value that it changes, the new value and who proposes it; a gate is the check, made by a program, that the change must pass before it is kept. I show all three on the ledger of a bank, written with Haro, the programming language of Softanza, the platform that this book's programs are built with. I show a refinement accepted, and its undo, which the gate writes in the same step.

## What is usually done

In most programs, a value that may change is written in a file of settings, which programmers call a configuration file: the largest amount of a payment, the number of tries before an account is locked, the address of a server.

A change to such a value is made like any other change to the code. A programmer edits the line; the team reviews the diff, the list of the lines removed and added; and the repository, the store of every version of the program's files, keeps the change with the name of whoever made it.

The rules for a value are usually written somewhere else, if they are written: in a document, only in the memory of the person who reviews, or in a test. A change that breaks one is found by a person who reads it, or by a test that fails, or by the users of the program.

To undo a change, a programmer writes a second change that puts the old value back. The program that keeps the repository can write it in one command, afterwards.

## The principle of this chapter

**A program marks some of its values, the numbers and words that it works with, as open to change, such as the highest amount that a bank account may hold, called its ceiling; a refinement is a change to such a value, it says who proposes it, a person or an AI agent, and a gate checks it against the rules that the program's authors wrote for that value before it is kept, and the gate can undo it later.**

Three things are new in that sentence. The values that may change are marked, and each one says who may change it. A change is a text that names its author. And the way back is part of the change.

::: figure ch02-refinement
A value marked open to change; a refinement names it, its new amount, who proposes it and why; the gate keeps it, with its undo, or refuses it.
:::

## A bank's ledger, in Haro

A ledger is the book of accounts of a bank. Haro lets a person make small languages, one for each subject, and the language of ledgers is one of them; chapter 4 shows how it is made. Here is a small ledger, written in that language. It has two accounts and one daily limit.

```file ledger/bank.ledger
```

The first line, after `--`, is a note for people; "clean" means a ledger with no mistake. Each `DEFINE` declares one thing of the ledger. The account `main` is held by the treasury, in the currency `xof`, the West African CFA franc, and its ceiling is 5,000,000: its balance may not pass that amount. The account `petty` is the branch's cash box. And the limit `daily_cash` holds the account `main` to 1,000,000 a day. Each declaration ends with its `RATIONALE`, the reason it exists, in the bank's own words.

## Which values may change, and by whom

Three files take part in this chapter: the ledger, `bank.ledger`; the description of the language of ledgers, which says what every ledger may hold; and the refinement, in a file whose name ends in `.rfn`. The principle's "program" is, here, the description: it marks which values of every ledger may change. The language of ledgers is described in a file of Haro, `ledger_v23.haro`, whose name carries the version of the language, 0.23. That description says which values of a ledger may change, and who may change each one. Here are its lines 67 to 70; chapter 4 shows more of the file.

```file ledger_v23.haro 67-70
```

The first list, `POINTS`, names four values that are open to change: an account's ceiling, a limit's daily amount, a limit's rule, and the message that a limit gives when it is broken. Haro calls each of them a point, and gives each a kind: a knob is a number turned up or down, a policy is a rule, and a field is a piece of text.

The second list, `FLOOR`, gives each point the lowest level of trust that may change it. Haro calls that lowest level the floor, as the floor is the lowest part of a room; it has nothing to do with the ceiling of an account, which is a highest amount. Haro knows four levels, from the lowest to the highest, and calls the level of a proposal its posture. A posture says where a proposal comes from, and not who its author is. Haro names the four, orders them, and says what `llm` means: llm stands for large language model, the kind of AI model that writes text. The meaning of the other three, in the table, is how this book reads their names. A proposal states its own posture, in a line of its own, and chapter 3 asks who should write that line. An AI model, in the first row, is the part of an AI agent that has learned from very large amounts of text and writes its answers:

| Posture | Where the proposal comes from |
|---|---|
| `llm` | it was composed by an AI model |
| `sandboxed` | it comes from a program that runs with limited rights |
| `external` | it comes from outside the people and programs that the owners trust most, such as another system of the bank |
| `trusted` | it comes from the people and programs that the owners trust most |

So a ceiling may be changed by a proposal of the posture `external` or above. The daily amount and the rule may be changed only by a `trusted` proposal. And the words of the message may be proposed by an AI model: the last line of the declaration gives the reason.

## A refinement, written as a file

Here is a refinement of the ceiling of the account `main`, written as Haro writes one, in a file whose name ends in `.rfn`, for refinement.

```file ledger/ceiling_external.rfn 3-8
```

Read it line by line. `TARGET` names the point: the ceiling of `main`. `KIND` says what sort of point it is: a knob, a value that is turned up or down. `FROM` and `TO` give the old value and the new one: from 5,000,000 to 9,000,000. `AUTHOR` names who proposes the change: the bank's core banking system, the program that runs its accounts. `POSTURE` gives its level of trust: `external`. `REASON` says why, and `RATIONALE` gives the rule that allows it.

What the gate needs to judge the change is in these six lines: what changes, from what to what, by whom, at which level of trust, and why.

## The gate checks it

The program that checks a ledger is called its court; chapter 4 shows where it comes from. Give it the ledger and the refinement. As in the introduction, a command is typed in a command window; the line under each run says when it was run, and with which commit of Haro's files, a commit being one saved state of a program's files; a command is printed after the sign `>`, and what the program prints is under it; the last line, `exit: 0`, is the number that the court gives when it ends, and 0 means that the court ran to its end, whether it accepted the refinement or refused it.

::: plate A refinement of a ceiling, accepted
```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_external.rfn
admitted: main.CEILING 5000000 -> 9000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.revert.rfn
exit: 0
```
In words: the court accepts the refinement of the ceiling of `main`, from 5,000,000 to 9,000,000, proposed at the level `external`. It names the five stages that the refinement passed, and the file where it wrote the way back.
:::

The court says `admitted`, which is Haro's word for accepted. Then it names five stages, and each one is a check:

1. **structural**: the ledger that you gave is written correctly in the language of ledgers, which Haro calls a correct sentence of the language;
2. **constraint**: the point exists, its present value is the `FROM` of the refinement, and the `TO` is of the right kind, here a number;
3. **derivation**: the ledger, once refined, is still valid: the court checks the refined text as a ledger, each name used once and every account and limit with all of its required parts;
4. **governance**: the refinement names its author and its reason;
5. **trust**: the proposal's posture reaches the floor of the point.

The refined ledger is written to a new file, `ledger/bank.ledger.refined`. The ledger that you gave is not changed.

## The undo, written in the same step

In the same step, the court also wrote a second refinement: its inverse, the refinement that undoes it.

```file ledger/bank.ledger.revert.rfn
```

It goes from 9,000,000 back to 5,000,000, under the same author, and its reason says, in Haro's words, that it was "computed before it landed". To undo the change, give it to the court in the same way.

::: plate The way back, given to the same gate
```run
> haro ledger_court.haro refine ledger/bank.ledger.refined ledger/bank.ledger.revert.rfn
admitted: main.CEILING 9000000 -> 5000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.refined.revert.rfn
exit: 0
```
In words: the inverse passes the same five stages, and the ceiling goes back to 5,000,000.
:::

The undo is a refinement like the first one: it passes the same gate, and it leaves its own inverse. Nothing is erased. The court wrote the undone ledger to a new file again, with one more `.refined` at the end of its name. Ask the court to read it:

```run
> haro ledger_court.haro check ledger/bank.ledger.refined.refined
ok
name main
…
ceiling 5000000
count ACCOUNT 2
count LIMIT 1
```

The ceiling of `main` is 5,000,000 again. The ledger is the one you started from.

## The choices of the design

The rules of a value are not kept away from the value. A ceiling and the trust that may change it are declared in the same place, and the gate reads them there. A rule written in a document is a rule that a program cannot check.

No change is kept without its author and its reason. The governance stage refuses a refinement that lacks its author or its reason, and every refinement, as a text, says who proposed it, at which level of trust, and why.

The undo is not written later. The inverse is written in the same step as the change, so the way to undo a change exists from the moment the change is kept.

## The tests behind this chapter

The refinements of this chapter are cases of Haro's own tests. The file of cases for the language of ledgers, `v23/court_cases.json`, holds ten cases: among them the refinement of this chapter, accepted, with a check that undoing it gives back the ledger exactly, to the last character, and the same refinement proposed by an AI model, refused at the trust stage. Haro runs these cases on each of its versions. Testoor, the testing framework that this book is about, runs them too, and Part IX shows how.

## Where the usual way is better

A value in a file of settings is simple. A programmer changes it in seconds, with no declaration to write, no floor to choose and no reason to give.

The repository's history records the author of every line, of every file, and not only of the values that a language marks as points. A team that keeps all of its code in one repository has one history for everything.

And a person who reads a change can judge a value that no rule foresaw. A floor says who may change a value; it does not say whether 9,000,000 is a wise ceiling this month.

## What is built, what is designed

In Haro, a language declares the values that may change and the lowest trust that may change each one. A refinement of one of them is checked in five stages, written to a new file when it is accepted, and its inverse is written in the same step. Every run of this chapter shows it, on the language of ledgers.

The tenth of Haro's founding principles, the rules that its design follows, applies the same gate to more things: every named thing of a Haro program, such as a value, a function or a rule, is a point that may be refined, and one gate checks every change. That is designed: the design is written, and the gate works today on the points that a language made with Haro declares, as in this chapter. A gate that also asks the program's tests is the subject of Part X.

## Try it yourself

The daily limit of `main` is 1,000,000. Write a refinement that lowers it to 800,000, proposed by the core banking system at the level `external`, in a file `ledger/daily_lower.rfn`. Its point is written `daily_cash.DAILY`, and its kind is a knob. Then give it to the court:

```text
> haro ledger_court.haro refine ledger/bank.ledger ledger/daily_lower.rfn
```

Read what the court prints: which stage refuses it, and why? Then decide who should be allowed to lower a bank's daily limit, and what you would change in the declaration so that the court agrees with you. Answer that question yourself.

The next chapter shows the same gate refusing a change, and the language in which every change is a refinement.
