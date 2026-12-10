---
id: several-options-for-one-task-checked-to-agree
part: 10
number: 45
title: Several options for one task, checked to agree
subject: several options for one value, each run on the same tours by the gate, and the option whose claims get other verdicts
says: "When a program offers several options for one task, such as the three ways of writing a limit's rule that the bank's program knows, the gate runs the same tours on each option and points to an option on which a claim gets another verdict than on the first."
stage:
  built: "with --option given twice or more, testoor gate puts each option in the place of the refinement's new value, asks the court, runs the same tours with one seed, and removes what the court wrote; the first option that the court accepts is what the others are held to, and an option on which a claim gets another verdict is named, with the claim; nothing is kept (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "the options of a value read from its menu in the language's declaration, given as data, where the command lists them today (Testoor's protocol, version 3, section 6.22)"
  next: "the record of a comparison: the options run and each claim's verdict on each, written to a file as a kept refinement's record is, where the comparison is printed today (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about several ways of saying one thing. A program often accepts more than one way of writing a setting, or offers more than one way of doing a task, and its authors mean them to be the same. Chapter 32 checked three ways of one operation against each other; this chapter does it at the gate, for a value. A refinement is a change to one value of a sentence, a file in a language made with Haro, Softanza's programming language, and the language's court, the program that Haro makes for it, checks the refinement against the language's rules (chapter 2). The gate, the command `testoor gate` of Testoor, this book's testing framework, then runs the tests that the refinement concerns, each run a tour and each expected result a claim (chapter 43). I show three ways of writing the rule of a bank's daily limit, the gate running one test on each, and the way that is not the same rule.

## What is usually done

A reviewer who sees a condition rewritten, `a <= b` become `b >= a`, checks it in his head and approves. Most rewritings are harmless, which is why the one that is not gets through: `a < b` looks like the others, and differs only when the two numbers are equal. Tests written for one way of writing are seldom run on the other ways.

## The principle of this chapter

**When a program offers several options for one task, such as the three ways of writing a limit's rule that the bank's program knows, the gate runs the same tours on each option and points to an option on which a claim gets another verdict than on the first.**

## Before the first command

As in the rest of this part, the commands run in Haro's folder `spike` with this book's examples (chapter 9), the bank's program and its tests in the folder `gate` (chapter 42), the ledger and its court, `ledger_court.haro`, in `spike`. Each command follows the sign `>` on the page and is typed without it, in a command window opened in `spike`; under each run stand its day and the commit of Haro's files that it used, a commit being one saved state of those files. The gate reads the graph of the program, the record of its functions and their calls (chapter 18): make it first.

```run err
> testoor graph gate/bank.haro --out gate.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## Three ways of writing one rule

The ledger's daily limit has a rule, a short text: `amount <= daily`, the day's total may not pass the daily limit. The bank's program decides with it whether one more payment may be posted, a posting being an entry of money on an account. Its authors let the rule be written in three ways.

```file gate/bank.haro 62-76
```

`Rule()` gives the rule's text as the ledger writes it, and `Daily()` the daily limit; `Allowed()` compares the day's total with the limit in the way that the text says. The first two ways say the same thing in another order. The third says less than, where the others say less than or equal.

The treasurer wants the rule written with the limit first. Save her refinement, at the posture `trusted`, the level of trust that the ledger asks for a change to a rule.

```save ledger/rule_trusted.rfn
-- rule_trusted.rfn -- the treasurer proposes another way of writing the limit's rule.
DEFINE REFINE rewrite_the_rule AS (
  TARGET "daily_cash.RULE", KIND policy,
  FROM "amount <= daily", TO "daily >= amount",
  AUTHOR "the-treasurer", POSTURE trusted,
  REASON "write the rule with the limit first, as the bank's other rules are written"
) RATIONALE "A rule is a policy point; only a trusted actor changes it"
```

## The same tours on each option

Before she chooses, ask the gate about all three ways. Each `--option` gives one value to put in the place of the refinement's `TO`; the rest of the command is the one of chapter 42.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/rule_trusted.rfn --tours gate --graph gate.graph.json --points gate/points.json --option "amount <= daily" --option "daily >= amount" --option "amount < daily"
testoor gate: daily_cash.RULE, 3 options, proposed by the-treasurer [trusted]
  cascade   RULE is read by Rule; the change reaches Rule, Allowed, BalanceAfterOneDay, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  option 1  "amount <= daily"  2 kept, 0 diverged, 0 unreached, 0 unjudged
  option 2  "daily >= amount"  2 kept, 0 diverged, 0 unreached, 0 unjudged: the same as option 1
  option 3  "amount < daily"  1 kept, 1 diverged, 0 unreached, 0 unjudged: DIFFERS from option 1
      day_narrated.haro: One day of payments on the account main: a day at the limit posts ten payments  kept with option 1, diverged with option 3
DIFFER      1 of 3 options give other results than option 1; nothing is kept, ledger/bank.ledger is as it was
exit 1
```

| The line | What it says |
|---|---|
| `cascade   RULE is read by Rule; …` | the functions that the rule reaches: its reader, and the three that call it, directly or through others (chapter 42) |
| `tours     1 of 2 concern it` | the test of a day, which the gate runs on each option |
| `option 1  "amount <= daily"  2 kept` | the court accepted the first option, and the test's two claims held, `kept`; the others are compared with it |
| `option 2  …: the same as option 1` | each claim has the verdict that it had on the first option |
| `option 3  …: DIFFERS from option 1` | a claim has another verdict |
| `day_narrated.haro: … kept with option 1, diverged with option 3` | that claim, by its test, its step and its words: its result is different from the one expected, `diverged`, on the third option |
| `DIFFER … nothing is kept` | the gate's line: it compared, and kept no option; the exit code that follows, the number the command gives back, is 1 |

A day at the limit posts ten payments of 100,000 under the first two ways. Under the third, the tenth payment brings the day's total to exactly 1,000,000, which is not less than the limit, so the day ends at nine. The third way is another rule, and the bank would have refused one payment each day at every branch.

The court accepted all three. The rule is a text, and no rule of the ledger says what it means: Haro's court accepts `anything at all` there, from a trusted author. What the rule means is in the program, and the test of a day is what knows that ten payments must pass.

## When the options agree

Give the gate the two ways that the treasurer hesitates between.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/rule_trusted.rfn --tours gate --graph gate.graph.json --points gate/points.json --option "amount <= daily" --option "daily >= amount"
testoor gate: daily_cash.RULE, 2 options, proposed by the-treasurer [trusted]
  cascade   RULE is read by Rule; the change reaches Rule, Allowed, BalanceAfterOneDay, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  option 1  "amount <= daily"  2 kept, 0 diverged, 0 unreached, 0 unjudged
  option 2  "daily >= amount"  2 kept, 0 diverged, 0 unreached, 0 unjudged: the same as option 1
AGREE       the 2 options give the same results on 2 claim(s); nothing is kept, ledger/bank.ledger is as it was
exit 0
```

`AGREE`, on two claims. The comparison keeps nothing: to make the change, she gives her refinement to the gate without `--option`, as in chapter 43.

## What the comparison sees

The gate compares verdicts. Two options agree, for the gate, when each claim of the tours gets the same verdict on both; it does not compare what the program printed, nor what it did between two claims. A difference that no claim states passes unseen: with a test that checked only that the balance stays within the ceiling, the three ways would have agreed. The claim "a day at the limit posts ten payments" is what tells them apart, and somebody had to write it.

## What I chose not to do

I refused to compare the options by reading them. A program that reads `amount < daily` and `amount <= daily` as texts can say that they are written differently, which everyone sees; whether they act alike is a question for a run.

I refused to count the options and follow the larger number. The first option that the court accepts is the one that the others are compared with, and the command says which one it is: the option that a team trusts goes first.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, hold the two parts that run nothing: "an option takes the place of the refinement's TO, and of nothing else", with a refinement whose comment and whose reason also hold the word `TO`; and "two walks compared: a claim in another state, and a claim that only one walk holds", a walk being the record's word for a run of a tour. On 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code, the core's 204 tests passed. In that library, the same comparison exists for programs that load it: on 29 November 2026, a test gave it a way of sorting with three options and it named the one that sorted backwards (Testoor's protocol, the document that describes its records, version 3, section 6.15; section 6.22 gives the gate of this chapter).

## Where the usual way is better

A person who knows the bank reads `amount < daily` and asks at once what happens at the limit itself; no test is needed for a reader with that question in mind. The comparison is for the hundredth rewriting, when nobody asks.

## What is built, what is designed

With `--option` given twice or more, `testoor gate`, as run above, puts each option in the place of the refinement's new value, asks the court, runs the same tours with one seed, the starting number of a run's random choices (chapter 24), and removes what the court wrote. The first option that the court accepts is what the others are held to; an option on which a claim gets another verdict is named, with the claim; and nothing is kept.

A language made with Haro can give a value a menu, a closed list of the words that it may hold, as the ledger does for its currencies (chapter 37). Testoor's protocol describes, in its section 6.22, the options of a value read from its menu in the language's declaration, where the command lists them today. That is designed, and it needs the declaration given as data (chapter 38).

What comes next, from the same section, is the record of a comparison: the options run and each claim's verdict on each, written to a file as a kept refinement's record is. Today the comparison is printed, and a person keeps the page.

## Try it yourself

Add a fourth way to the program: in `gate/bank.haro`, let `Allowed()` know `not amount > daily`, and decide what it must return. Make the graph again, since the program changed, then give the gate the four options. Before you run it, say which options you expect to agree with the first.

Then weaken the test: in a copy of the folder `gate`, remove the claim "a day at the limit posts ten payments" from the test of a day, and run the three options with `--tours` naming the copy. What does the gate say, and what does that tell you about a comparison of verdicts?

The next chapter looks at that last move: a claim that disappears.
