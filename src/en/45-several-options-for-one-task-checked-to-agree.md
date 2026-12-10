---
id: several-options-for-one-task-checked-to-agree
part: 10
number: 45
title: Several options for one task, checked to agree
subject: several options for one value, each run on the same tours by the gate, and the option whose claims get other verdicts
says: "When a program offers several options for one task, such as the three ways of writing a limit's rule that the bank's program knows, the gate runs the same tours on each option and points to an option on which a claim gets another verdict than on the first."
stage:
  built: "with --option given twice or more, testoor gate puts each option in the place of the refinement's new value, asks the court, runs the same tours with one seed, and removes what the court wrote; the first option that the court accepts is what the others are compared with, and an option on which a claim gets another verdict is named, with the claim; nothing is kept (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "the options of a value read from its menu in the language's declaration, given as data, where a person lists them in the command today (Testoor's protocol, version 3, section 6.22)"
  next: "the record of a comparison: the options run and each claim's verdict on each, written to a file as a kept refinement's record is, where the comparison is printed today (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about several ways of saying one thing. A program often accepts more than one way of writing a setting, and its authors mean them to be the same. Chapter 32 checked three ways of one operation against each other. This chapter does it for a value in a file.

Some words first. Haro is Softanza's programming language, and it makes other languages, such as the one in which a bank writes its ledger, the list of its accounts and of the limits on them. A file written in such a language is called a sentence. The language's court is the program that Haro makes to check what is written in it. A refinement is a change to one value of a sentence, with its author (chapter 2). Testoor is this book's testing framework: one run of a test is a tour, and each result that a test says must come is a claim. Its command `testoor gate` asks the court about a refinement, then runs the tests that the refinement concerns, and keeps the refinement or refuses it (chapter 43). That whole check is what this part calls the gate.

I show three ways of writing the rule of a bank's daily limit, the gate running one test on each, and the way that is not the same rule.

## What is usually done

A reviewer who sees a condition rewritten, `a <= b` become `b >= a`, checks it in his head and approves. Most rewritings are harmless, which is why the one that is not gets through: `a < b` looks like the others, and differs only when the two numbers are equal. Tests written for one way of writing are seldom run on the other ways.

## The principle of this chapter

**When a program offers several options for one task, such as the three ways of writing a limit's rule that the bank's program knows, the gate runs the same tours on each option and points to an option on which a claim gets another verdict than on the first.**

## Before the first command

The commands start the programs `haro` and `testoor`, which chapter 9 installs, in Haro's folder `spike` with this book's examples. Each command follows the sign `>` on the page and is typed without it, on one line, in a command window opened in `spike`.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | the bank's ledger: its first account, `main`, has a daily limit of 1,000,000, whose rule is written `amount <= daily` |
| `ledger_court.haro` | the ledger's court |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger (chapter 42) |
| `branch/day_narrated.haro` | a test of that program, about a day of payments |
| `branch/points.json` | a list, by the program's authors, of which function of the program reads which value of the ledger |

Under each run stand its day and the commit of Haro's files that it used, a commit being one saved state of those files. The gate needs the graph of the program, the record of its functions and of their calls (chapter 18). Make it first; Testoor's line says that the record holds twelve functions, sixteen calls, and every call of the program.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## Three ways of writing one rule

The limit's rule is a short text in the ledger: `amount <= daily`. In it, `amount` is the total of the day's payments and `daily` the daily limit, so the rule says that the day's total may not pass the limit. The bank's program decides with it whether one more payment may be posted, to post a payment being to write it into an account. Its authors let the rule be written in three ways.

```file branch/bank.haro 62-76
```

`Rule()` gives the rule's text as the ledger writes it, and `Daily()` the daily limit. `Allowed()` compares the day's total with the limit in the way that the text says, and gives `true` or `false`. The first two ways say the same thing in another order. The third says less than, where the others say less than or equal.

The test of a day makes two claims, each with `Then`: its words, the result that the program gives, and the result expected.

```file branch/day_narrated.haro 7-8
```

`BalanceAfterOneDay(100000)` posts payments of 100,000 to an empty account, one after the other, while `Allowed()` says yes. `RoomLeft(100000)` is the account's ceiling, the most that its balance may hold, less that balance.

The treasurer wants the rule written with the limit first. Save her refinement.

```save ledger/rule_trusted.rfn
-- rule_trusted.rfn -- the treasurer proposes another way of writing the limit's rule.
DEFINE REFINE rewrite_the_rule AS (
  TARGET "daily_cash.RULE", KIND policy,
  FROM "amount <= daily", TO "daily >= amount",
  AUTHOR "the-treasurer", POSTURE trusted,
  REASON "write the rule with the limit first, as the bank's other rules are written"
) RATIONALE "A rule is a policy point; only a trusted actor changes it"
```

`TARGET` names the value: the rule of the limit that the ledger calls `daily_cash`. `KIND policy` is Haro's name for a value that is a rule. `FROM` and `TO` give the old text and the new one. `POSTURE` is the author's level of trust: `trusted`, the highest of Haro's four, which the ledger asks for a change to a rule. `REASON` says why she wants this change, and `RATIONALE` why such a change may be made at all.

## The same tours on each option

Before she chooses, ask the gate about all three ways. After the word `gate` come the court, the ledger and the refinement; then the folder of the tests, `--tours`, the graph, `--graph`, and the list of points, `--points`. Each `--option` gives one text to put in the place of the refinement's `TO`.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/rule_trusted.rfn --tours branch --graph branch.graph.json --points branch/points.json --option "amount <= daily" --option "daily >= amount" --option "amount < daily"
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
| `cascade   RULE is read by Rule; …` | the list of points says that the function `Rule` reads this value; the graph gives the three functions that call it, directly or through others (chapter 42) |
| `tours     1 of 2 concern it` | the test of a day names one of those functions, and is run on each option; the folder's other test, about the limit's message, names none of them and is left out |
| `option 1  "amount <= daily"  2 kept, …` | the court accepted the refinement with this text, and the test's two claims are true, `kept`. The three other counts are the other verdicts that a claim can get (chapter 13). The other options are compared with this one |
| `option 2  …: the same as option 1` | each claim has the verdict that it had on the first option |
| `option 3  …: DIFFERS from option 1` | a claim has another verdict |
| `day_narrated.haro: … kept with option 1, diverged with option 3` | that claim, by its test, its step and its words: on the third option its result is different from the one expected, `diverged` |
| `DIFFER … nothing is kept` | the gate's line. Here `kept` is about the refinement: the gate compared, and made no change to the ledger |
| `exit 1` | the exit code, the number that the command gives back when it ends: 1, the options differ |

An option that the court refuses is printed as refused by the rules, with the refusal's name; here the court accepted all three.

A day at the limit posts ten payments of 100,000 under the first two ways. Under the third, the tenth payment brings the day's total to exactly 1,000,000, which is not less than the limit, so the day ends at nine payments. The third way is another rule: on a day that reaches the limit exactly, the bank would refuse its last payment.

Why did the court accept it? For each option, the court writes the ledger with the new rule to a new file, as it does for any refinement that it accepts, and Testoor removes that file after the test. The court checks that the rule is a text and that its author may change it. The ledger's language does not say what the text means: I gave the court the text `anything at all` as a rule, from a trusted author, and it accepted that too. What the rule means is in the bank's program, and the test of a day is what knows that ten payments must be posted.

## When the options agree

Give the gate the two ways that the treasurer hesitates between.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/rule_trusted.rfn --tours branch --graph branch.graph.json --points branch/points.json --option "amount <= daily" --option "daily >= amount"
testoor gate: daily_cash.RULE, 2 options, proposed by the-treasurer [trusted]
  cascade   RULE is read by Rule; the change reaches Rule, Allowed, BalanceAfterOneDay, RoomLeft
  tours     1 of 2 concern it: day_narrated.haro; left out: message_narrated.haro
  option 1  "amount <= daily"  2 kept, 0 diverged, 0 unreached, 0 unjudged
  option 2  "daily >= amount"  2 kept, 0 diverged, 0 unreached, 0 unjudged: the same as option 1
AGREE       the 2 options give the same results on 2 claim(s); nothing is kept, ledger/bank.ledger is as it was
exit 0
```

`AGREE`, on two claims. The comparison changes nothing in the ledger: to make the change, she gives her refinement to the gate without `--option`, as in chapter 43.

## What the comparison sees

The gate compares verdicts. Two options agree, for the gate, when each claim of the tests gets the same verdict on both. It does not compare what the program printed, nor what it did between two claims. A difference that no claim states is not seen: with a test that made only the second claim, about the room left, the three ways would have agreed. The claim "a day at the limit posts ten payments" is what tells them apart, and somebody had to write it.

## What I chose not to do

I refused to compare the options by reading them. A program that reads `amount < daily` and `amount <= daily` as texts can say that they are written differently, which everyone sees; whether they act alike is a question for a run.

I refused to let the larger number of options decide. The first option that the court accepts is the one that the others are compared with, and the command says which one it is: the option that a team trusts goes first.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, check the parts of this comparison that run no program. One is "an option takes the place of the refinement's TO, and of nothing else", with a refinement whose comment and whose reason also contain the word `TO`. The other is "two walks compared: a claim in another state, and a claim that only one walk holds", a walk being the record's word for a run, and a state its word for a claim's verdict. On 10 December 2026, at commit a69cdfbb3 of Softanza's library, the collection of ready-made code that holds Testoor's own code, the core's 205 tests passed. Testoor's protocol, the document of that library that describes Testoor's records, gives this comparison in its version 3, section 6.22. Its section 6.15 gives an earlier one of the same kind, for programs that load Softanza's library: on 29 November 2026, a test gave it a way of sorting with three options, and it named the option that sorted backwards.

## Where the usual way is better

A person who knows the bank reads `amount < daily` and asks at once what happens at the limit itself; no test is needed for a reader with that question in mind. The comparison is for the hundredth rewriting, when nobody asks.

## What is built, what is designed

With `--option` given twice or more, `testoor gate`, as run above, puts each option in the place of the refinement's new value, asks the court, runs the same tests with one seed, the starting number of a run's random choices (chapter 24), and removes what the court wrote. The first option that the court accepts is what the others are compared with. An option on which a claim gets another verdict is named, with the claim. Nothing is kept.

A language made with Haro can give a value a menu, a closed list of the words that the value may be, as the ledger does for its currencies (chapter 37). Testoor's protocol describes, in its section 6.22, the gate reading a value's options from its menu, in the language's declaration given as data (chapter 38). That is designed. Today a person lists the options in the command.

The same section names what is built next: Testoor will write the record of a comparison to a file, with the options run and each claim's verdict on each, as it writes the record of a kept refinement. Today the comparison is printed.

## Try it yourself

Add a fourth way to the program. In `branch/bank.haro`, in the function `Allowed()`, add three lines before the last `return`: when the rule's text is `not amount > daily`, return `not (nTotal > Daily())`. Make the graph again, since the program changed, then give the gate the four options. Before you run it, say which options you expect to agree with the first.

Then weaken the test. Copy the folder `branch` to a folder `branch-weak`, and in the copy remove line 7 of `day_narrated.haro`, the claim "a day at the limit posts ten payments". Run the three options again with `--tours branch-weak`; the graph and the list of points stay the same. What does the gate say, and what does that tell you about a comparison of verdicts?

The next chapter looks at that last move: a claim that disappears.
