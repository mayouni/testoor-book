---
id: several-options-for-one-task-checked-to-agree
part: 10
number: 45
title: Several options for one task, checked to agree
subject: several options for one value, each run on the same tours by the gate, and the option whose claims get other verdicts
says: "When one value may be written in several ways that are meant to be the same, such as the three ways of writing a limit's rule that the bank's program knows, the gate, given the list of them, runs the same tours on each and names each option on which a claim gets another verdict than on the first option."
stage:
  built: "with --option given twice or more, testoor gate puts each option in the place of the refinement's new value, asks the court, runs the same tours with one seed, and removes what the court wrote; the first option that the court accepts is what the others are compared with, and an option on which a claim gets another verdict is named, with the claim; nothing is kept (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "the options of a value read from its menu in the language's declaration, given as data, where a person lists them in the command today (Testoor's protocol, version 3, section 6.22)"
  next: "the record of a comparison: the options run and each claim's verdict on each, written to a file as a kept refinement's record is, where the comparison is printed today (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about several ways of saying one thing. A program often accepts more than one way of doing one task, such as writing a setting, and its authors mean them to be the same. Chapter 32 checked three ways of one operation against each other. This chapter does it for a value in a file.

The value of this chapter is in a bank's ledger, the list of its accounts and of the limits on them. Haro, the programming language of Softanza, the platform of this book's programs, made the ledger's language and its court, the program that checks the file. Haro calls the file a sentence, and a change proposed to one of its values a refinement (chapter 2). Testoor is this book's testing framework: it calls a run of a test a tour, a part of a tour a step, and a result that a test says must come a claim. The gate of this part is Testoor's command `testoor gate`: first the court judges a refinement, then the tests that it concerns run, and it is kept or refused (chapter 43).

I show three ways of writing the rule of a bank's daily limit, the gate running one test on each, and the way that is not the same rule.

## What is usually done

A reviewer who sees a condition rewritten, `a <= b` become `b >= a`, works out that the two are the same without running anything, and approves. Most rewritings are harmless, which is why the one that is not is approved too: `a < b` looks like the others, and differs only when the two numbers are equal. Tests written for one way of writing are seldom run on the other ways.

## The principle of this chapter

**When one value may be written in several ways that are meant to be the same, such as the three ways of writing a limit's rule that the bank's program knows, the gate, given the list of them, runs the same tours on each and names each option on which a claim gets another verdict than on the first option.**

::: figure ch45-options
Three ways of writing a limit's rule are run on the same tours; the gate names the option whose verdicts differ from the first.
:::

## Before the first command

Every command here is run from `spike`, the folder of Haro's repository to which chapter 9 adds this book's examples, with the programs `haro` and `testoor` that chapter 9 installs. On the page a command comes after the sign `>`; type the rest, on one line.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | the bank's ledger: its first account, `main`, has a daily limit of 1,000,000 |
| `ledger_court.haro` | the ledger's court, which Haro has made and keeps in `spike` |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger (chapter 42) |
| `branch/day_narrated.haro` | a test of that program, about a day of payments |
| `branch/points.json` | a list, by the program's authors, of which function of the program reads which value of the ledger. Haro calls a value that a refinement may change a point, and this file the list of points |

Under each run stand its day and the commit of Haro's files that it used, a commit being one saved state of those files. The gate chooses the tests from the program's graph, the record of its functions and of their calls (chapter 18). Ask Testoor for it: twelve functions, called nodes in the record, sixteen calls, called edges, and the word `complete`, which says that the record lacks no call.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## Three ways of writing one rule

The ledger gives the account `main` a daily limit, which it names `daily_cash`.

```file ledger/bank.ledger 11-15
```

`DAILY` is the limit's amount, and `RULE` its rule, a short text: `amount <= daily`. In it, `amount` is the total of the day's payments and `daily` the daily limit, so the rule says that the day's total may not pass the limit. The bank's program decides with it whether one more payment may be posted. To post a payment is to write it into an account. The program's authors let the rule be written in three ways.

```file branch/bank.haro 62-76
```

`Rule()` gives the rule's text as the ledger writes it, and `Daily()` the daily limit. `Allowed()` compares the day's total with the limit in the way that the text says, and gives `true` or `false`. The first two ways say the same thing in another order. The third says less than, where the others say less than or equal.

Read the test of a day.

```file branch/day_narrated.haro
```

`Scenario` opens a step of the test, with its title. Each `Then` makes a claim: its words, the result that the program gives, and the result expected. `BalanceAfterOneDay(100000)` posts payments of 100,000 to an empty account, one after the other, while `Allowed()` gives `true`. `RoomLeft(100000)` is the account's ceiling, the most that its balance may hold, minus that balance.

The treasurer wants the rule written with the limit first. Save the treasurer's refinement.

```save ledger/rule_trusted.rfn
-- rule_trusted.rfn -- the treasurer proposes another way of writing the limit's rule.
DEFINE REFINE rewrite_the_rule AS (
  TARGET "daily_cash.RULE", KIND policy,
  FROM "amount <= daily", TO "daily >= amount",
  AUTHOR "the-treasurer", POSTURE trusted,
  REASON "write the rule with the limit first, as the bank's other rules are written"
) RATIONALE "A rule is a policy point; only a trusted actor changes it"
```

`TARGET` names the value: the rule of the limit `daily_cash`. `KIND policy` is Haro's name for a value that is a rule. `FROM` and `TO` give the old text and the new one. `POSTURE` is the proposal's level of trust: `trusted`, the highest of Haro's four, the level that the ledger requires of whoever changes a rule. `REASON` says why the treasurer wants this change. `RATIONALE` says why such a change may be made at all; it calls the rule a policy point, a point being a value that a refinement may change.

## The same tours on each option

Before the treasurer chooses, ask the gate about all three ways. After the word `gate` come the court, the ledger and the refinement; then the folder of the tests, `--tours`, the graph, `--graph`, and the list of points, `--points`. Each `--option` gives one text to put in the place of the refinement's `TO`.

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
| `option 1  "amount <= daily"  2 kept, …` | the first option is today's rule: with it, the refinement changes the rule into itself, which the court accepts. The test's two claims are true, `kept`; none had a result different from the one expected, `diverged`; none was left unreached by a test that halted before it; none went unjudged, a test having gone past it without checking it (chapter 13). The other options are compared with this one |
| `option 2  …: the same as option 1` | each claim has the verdict that it had on the first option |
| `option 3  …: DIFFERS from option 1` | a claim has another verdict |
| `day_narrated.haro: … kept with option 1, diverged with option 3` | that claim, by its test, its step and its words: on the third option its result is different from the one expected, `diverged` |
| `DIFFER … nothing is kept` | the gate's line. Here `kept` is about the refinement: the gate compared, and made no change to the ledger |
| `exit 1` | the exit code, the number that the command gives back when it ends: 1, the options differ |

A day at the limit posts ten payments of 100,000 under the first two ways. Under the third, the tenth payment brings the day's total to exactly 1,000,000, which is not less than the limit, so the day ends at nine payments. The third way is another rule: on a day that reaches the limit exactly, the bank would refuse its last payment.

Why did the court accept the third way? Because the court checks only that the rule is a text and that its author may change it. The ledger's language does not say what the text means, and the court would accept the text `anything at all` as a rule: the first exercise below tries it. What the rule means is in the bank's program, and the test of a day is what states that ten payments must be posted.

For each option that it accepts, the court writes the ledger with the new rule to a new file, `ledger/bank.ledger.refined`, and leaves `ledger/bank.ledger` alone. The gate gives the program that new file to read during the test, then removes it. An option that the court refuses is printed as refused by the rules, with the refusal's name.

## When the options agree

Give the gate the two ways between which the treasurer hesitates.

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

`AGREE`, on two claims. The comparison changes nothing in the ledger. To make the change, the treasurer gives the refinement to the gate without `--option`, as in chapter 43.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/rule_trusted.rfn --tours branch --graph branch.graph.json --points branch/points.json
testoor gate: daily_cash.RULE amount <= daily -> daily >= amount, proposed by the-treasurer [trusted]
…
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

`KEPT`, in capital letters, is the gate's verdict on the refinement: the ledger with the rule written the new way is in the file `ledger/bank.ledger.refined`, with the refinement that undoes the change and the record of this run beside it (chapter 43).

## What the comparison sees

The gate compares verdicts. Two options agree, for the gate, when each claim of the tests gets the same verdict on both. It does not compare what the program printed, nor what it did between two claims. A difference that no claim states is not seen: with a test that made only the second claim, about the room left, the three ways would have agreed. The claim "a day at the limit posts ten payments" is the claim on which they differ, and somebody had to write it.

## The choices of the design

The gate does not compare the options by reading them. A program that reads `amount < daily` and `amount <= daily` as texts can say that they are written differently, which everyone sees; whether they act alike is a question for a run.

The majority of the options does not decide. The first option that the court accepts is the one that the others are compared with, and the command says which one it is: the option that a team trusts goes first.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, check the parts of this comparison that run no program. One is "an option takes the place of the refinement's TO, and of nothing else", with a refinement whose comment and whose reason also contain the word `TO`. The other is "two walks compared: a claim in another state, and a claim that only one walk holds". In these names, a walk is the record's word for a run of a test, and a state its word for a claim's verdict. On 10 December 2026, at commit 0d2f46e9d of Softanza's library, the collection of ready-made code that holds Testoor's own code, the core's 205 tests passed. Testoor's protocol, the document of that library that describes Testoor's records, gives this comparison in its version 3, section 6.22. Its section 6.15 gives an earlier comparison of the same kind, for programs that load Softanza's library: on 29 November 2026, a test gave that comparison a way of sorting with three options, and the comparison named the option that sorted backwards.

## Where the usual way is better

A person who knows the bank reads `amount < daily` and asks at once what happens at the limit itself; no test is needed for a reader with that question in mind. The comparison is for the hundredth rewriting, when nobody asks.

## What is built, what is designed

With `--option` given twice or more, `testoor gate`, as run above, puts each option in the place of the refinement's new value, asks the court, runs the same tests with one seed, the starting number of a run's random choices (chapter 24), and removes what the court wrote. The first option that the court accepts is what the others are compared with. An option on which a claim gets another verdict is named, with the claim. Nothing is kept.

A language made with Haro can give a value a menu, a closed list of the words that the value may be, as the ledger does for its currencies (chapter 37). The gate reading a value's options from its menu, in the language's declaration given as data (chapter 38), is described in section 6.22 of Testoor's protocol, and is to be built. Today a person lists the options in the command, and for the limit's rule that will stay so: the rule is a text, with no menu.

Before that, the same section plans a record for the comparison: Testoor will write it to a file, with the options run and each claim's verdict on each, as it writes the record of a kept refinement. Today the comparison is printed.

## Try it yourself

Give the gate a text that is no rule at all. Run the first command of this chapter's comparison with two options only: `--option "amount <= daily"` and `--option "anything at all"`. The court accepts both. Before you run it, read the function `Allowed()` above, and say what the program does with a text that it does not know, and which of the test's two claims will get another verdict.

Then weaken the test. Copy the folder `branch` to a folder `branch-weak`, and in the copy remove line 7 of `day_narrated.haro`, the claim "a day at the limit posts ten payments". Run the three options of this chapter again with `--tours branch-weak`; the graph and the list of points stay the same. Read the gate's last line, and compare it with what the section "What the comparison sees" says.

The next chapter looks at that last move: a claim that disappears.
