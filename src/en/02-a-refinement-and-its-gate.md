---
id: a-refinement-and-its-gate
part: 1
number: 2
title: A refinement, and the gate it must pass
subject: a refinement
says: "A program marks some of its values, the numbers and words that it works with, as open to change, such as the highest amount that a bank account may hold, called its ceiling; a refinement is a change to such a value, it says who proposes it, a person or an AI agent, and a gate checks it against the rules that the program's authors wrote for that value before it is kept, and the gate can undo it later."
stage:
  built: "in Haro, a language declares the values that may change and the lowest trust that may change each one; a refinement of one of them is checked in five stages, written to a new file when it is accepted, and its inverse is written before it is kept; every run of this chapter"
  designed: "every named thing of a Haro program open to refinement by the language, and one gate over all of them (Haro's tenth principle)"
  next: "the gate's evidence stage fed by Testoor's record, as Part X shows"
status: draft
---

This chapter is about a refinement: what it is, who proposes it, and the gate that checks it before it is kept. I show all three on the ledger of a bank, written in Haro. I show a refinement accepted, and the way back from it, which is written before the change is kept.

## What is usually done

In most programs, a value that may change is written in a file of settings, which programmers call a configuration file: the largest amount of a payment, the number of tries before an account is locked, the address of a server.

A change to such a value is made like any other change to the code. A programmer edits the line, the team reviews the diff, and the repository keeps the change with the name of whoever made it.

The rules for a value are usually written somewhere else, if they are written: in a document, in the head of the person who reviews, or in a test. A change that breaks one is found by a person who reads it, or by a test that fails, or by the users of the program.

To undo a change, a programmer writes a second change that puts the old value back. The repository's tools can do it in one command, after the fact.

## The principle of this chapter

**A program marks some of its values, the numbers and words that it works with, as open to change, such as the highest amount that a bank account may hold, called its ceiling; a refinement is a change to such a value, it says who proposes it, a person or an AI agent, and a gate checks it against the rules that the program's authors wrote for that value before it is kept, and the gate can undo it later.**

Three things are new in that sentence. The values that may change are marked, and each one says who may change it. A change is a text that names its author. And the way back is part of the change.

## A bank's ledger, in Haro

A ledger is the book of accounts of a bank. Here is a small one, written in a language for ledgers that Haro knows. It has two accounts and one daily limit.

```file ledger/bank.ledger
```

Each `DEFINE` line declares one thing of the ledger. The account `main` is held by the treasury, in the currency `xof`, and its ceiling is 5,000,000: its balance may not pass that amount. The account `petty` is the branch's cash box. And the limit `daily_cash` holds the account `main` to 1,000,000 a day. Each declaration ends with its `RATIONALE`, the reason it exists, in the bank's own words.

## Values that may change, and who

The language of ledgers is itself declared in Haro, and its declaration says which values of a ledger may change, and who may change each one. Here are those lines.

```file ledger_v23.haro 67-70
```

The first list, `POINTS`, names four values that are open to change: an account's ceiling, a limit's daily amount, a limit's rule, and the message that a limit gives when it is broken. Haro calls each of them a point.

The second list, `FLOOR`, gives each point the lowest level of trust that may change it. Haro knows four levels, from the lowest to the highest, and calls the level of a proposal its posture. A posture says where a proposal comes from, and not who its author is:

| Posture | Where the proposal comes from |
|---|---|
| `llm` | it was composed by an AI model |
| `sandboxed` | it comes from a program that runs with limited rights |
| `external` | it comes from outside the program's own trusted circle, such as another system of the bank |
| `trusted` | it comes from the program's own trusted authors |

So a ceiling may be changed by a proposal of the posture `external` or above. The daily amount and the rule may be changed only by a `trusted` proposal. And the words of the message may be proposed by an AI model: the last line of the declaration gives the reason.

## A refinement, as a text

Here is a refinement of the ceiling of the account `main`, written as Haro writes one.

```file ledger/ceiling_external.rfn 3-8
```

Read it line by line. `TARGET` names the point: the ceiling of `main`. `KIND` says what sort of point it is: a knob, a value that is turned up or down. `FROM` and `TO` give the old value and the new one: from 5,000,000 to 9,000,000. `AUTHOR` names who proposes the change: the bank's core banking system, the program that runs its accounts. `POSTURE` gives its level of trust: `external`. `REASON` says why, and `RATIONALE` gives the rule that allows it.

Everything a person needs to judge the change is in these six lines. And everything a program needs, too.

## The gate checks it

The program that checks a ledger is called its court. Give it the ledger and the refinement.

::: plate A refinement of a ceiling, accepted
```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_external.rfn
admitted: main.CEILING 5000000 -> 9000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.revert.rfn
exit: 0
```
In words: the court accepts the refinement of the ceiling of `main`, from 5,000,000 to 9,000,000, proposed at the level `external`. It names the five stages that the refinement passed, and the file where it wrote the way back.
:::

The court says `admitted`, which is Haro's word for accepted. Then it names five stages, and each one is a check:

1. **structural**: the ledger, once refined, is still a correct sentence of the language of ledgers;
2. **constraint**: the point exists, its present value is the `FROM` of the refinement, and the `TO` has the right shape, here a number;
3. **derivation**: the whole ledger still holds, every name used once and every required part present;
4. **governance**: the refinement names its author and its reason;
5. **trust**: the author's level reaches the floor of the point.

The refined ledger is written to a new file, `ledger/bank.ledger.refined`. The ledger that you gave is not changed.

## The way back, written first

The court also wrote a second refinement, before it kept the first one: its inverse.

```file ledger/bank.ledger.revert.rfn
```

It goes from 9,000,000 back to 5,000,000, under the same author, and its reason says that it was computed before the change landed. To undo the change, give it to the court in its turn.

::: plate The way back, given to the same gate
```run
> haro ledger_court.haro refine ledger/bank.ledger.refined ledger/bank.ledger.revert.rfn
admitted: main.CEILING 9000000 -> 5000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.refined.revert.rfn
exit: 0
```
In words: the inverse passes the same five stages, and the ceiling goes back to 5,000,000.
:::

The undo is a refinement like the first one: it passes the same gate, and it leaves its own inverse. Nothing is erased. Ask the court to read the ledger as it stands after the way back:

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

## What I chose not to do

I refused to keep the rules of a value away from the value. A ceiling and the trust that may change it are declared in the same place, and the gate reads them there. A rule written in a document is a rule that a program cannot check.

I refused to let a change be kept without its author and its reason. The governance stage refuses a refinement that names neither, and the record of every refinement says who proposed it, at which level of trust, and why.

I refused to write the way back after the fact. The inverse is computed before the change is kept, so a change that cannot be undone is known before it lands.

## The tests behind this chapter

Every run of this chapter is made each time the book is made, in Haro's own folder of examples at the commit that the book names, in a fresh copy.

The same refinements are cases of Haro's own tests. The file of cases for the language of ledgers, `v23/court_cases.json`, holds ten cases: among them the refinement of this chapter, accepted, with a check that undoing it gives back the ledger byte for byte, and the same refinement proposed by an AI model, refused at the trust stage. Haro runs these cases on each of its versions. Testoor runs them too, as tours, and Part IX shows how.

## Where the usual way is better

A value in a file of settings is simple. A programmer changes it in seconds, with no declaration to write, no floor to choose and no reason to give.

The repository's history records the author of every line, of every file, and not only of the values that a language marks as points. A team that keeps all of its code in one repository has one history for everything.

And a person who reads a change can judge a value that no rule foresaw. A floor says who may change a value; it does not say whether 9,000,000 is a wise ceiling this month.

## What is built, what is designed

In Haro, a language declares the values that may change and the lowest trust that may change each one. A refinement of one of them is checked in five stages, written to a new file when it is accepted, and its inverse is written before it is kept. Every run of this chapter shows it, on the language of ledgers.

Haro's tenth principle carries the same gate further: every named thing of a Haro program is a point that may be refined, and one gate checks every change. Its stage is design, and the gate works today on the points that a language made in Haro declares. A gate that also asks the program's tests is the subject of Part X.

## Try it yourself

The daily limit of `main` is 1,000,000. Write a refinement that lowers it to 800,000, proposed by the core banking system at the level `external`, in a file `ledger/daily_lower.rfn`. Its point is written `daily_cash.DAILY`, and its kind is a knob. Then give it to the court:

```text
> haro ledger_court.haro refine ledger/bank.ledger ledger/daily_lower.rfn
```

Read the court's answer: which stage refuses it, and why? Then decide who should be allowed to lower a bank's daily limit, and what you would change in the declaration so that the court agrees with you. That question is left to you.

The next chapter shows the same gate refusing a change, and the language in which every change is a refinement.
