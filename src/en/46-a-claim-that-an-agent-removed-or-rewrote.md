---
id: a-claim-that-an-agent-removed-or-rewrote
part: 10
number: 46
title: A claim that an agent removed or rewrote
subject: the claims of a test before and after a change to the test, compared by Testoor
says: "An agent that cannot make a claim true could remove the claim, or rewrite it; Testoor compares the record of the run after a change with the record of the run before it, and lists each claim that is no longer there, for a person to judge."
stage:
  built: "testoor inherited compares two records claim by claim, each claim found by its test, its step and its words: a claim of the first record that the second does not have is counted missing and listed with the verdict it had, a test that is gone is named, and the command ends with the exit code 0 whatever it lists (Testoor's protocol, version 3, section 6.14); every run of this chapter"
  designed: "the record keeping, for each claim, a number computed from the text of the line that makes it, so that a claim whose words stay and whose check changes is listed with the claims that are no longer there (Testoor's protocol, version 3, section 6.22)"
  next: "the gate making this comparison itself: at each refinement of a value, the claims run compared with those of the last record written for that value (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about what a gate that reads tests depends on: the tests themselves. Testoor is the testing framework of this book, made for Softanza, the platform of this book's programs. A run of a test is a tour, each part of it is a step, and each result that the test says must come is a claim. A refinement is a change proposed to one value of a file that a program reads, written down with its author (chapter 2). The gate of this part is Testoor's command `testoor gate`: it keeps a refinement when the tests that the change concerns pass, and refuses it when a claim is false (chapter 43).

An AI agent that is asked to get a change through such a gate has two ways: make the program right, or remove the claim. I show the second way working, on the refinement that chapter 43 refused. Then I show the comparison that brings it before a person: the record of a test's run before the agent's work, beside the record after it.

## What is usually done

A reviewer reads the changes to a program's code with care, and the changes to its tests quickly: a test that was changed and passes looks like work well done. Tools count how many tests pass, and how many lines of the program the tests run. Neither figure falls when a claim is replaced by one that cannot fail.

## The principle of this chapter

**An agent that cannot make a claim true could remove the claim, or rewrite it; Testoor compares the record of the run after a change with the record of the run before it, and lists each claim that is no longer there, for a person to judge.**

::: figure ch46-removed
Testoor compares the record before a change with the record after it, and lists each claim that is no longer there for a person to judge.
:::

## Before the first command

You need what chapter 9 sets up: the programs `haro` and `testoor`, and `spike`, a folder of Haro's repository, with this book's examples in it; Haro is Softanza's programming language. Open a command window in `spike` and type each command as it stands after `>`, on one line.

| The file | What it is |
|---|---|
| `ledger/bank.ledger` | a bank's ledger, the list of its accounts and of the limits on them, in a language made with Haro: its first account, `main`, has a ceiling of 5,000,000, the most that its balance may hold, and a daily limit of 1,000,000 |
| `ledger_court.haro` | the ledger's court, the program that checks a refinement of the ledger against the rules of its language |
| `ledger/ceiling_low.rfn` | a refinement: the ceiling of `main` lowered to 500,000 (chapter 5) |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger (chapter 42) |
| `branch/day_narrated.haro` | a test of that program, about a day of payments |
| `branch/points.json` | a list, by the program's authors, of which function of the program reads which value of the ledger. Haro calls a value that a refinement may change a point, and this file the list of points |

Under a run, the page gives the day and the commit of Haro's files that the run used, their saved state. `…` alone on a line stands for lines that the page leaves out, and `…` inside a line for a part that changes from one run to the next. The gate chooses the tests to run from the graph of the program, the record of its functions, which it calls nodes, and of their calls, which it calls edges (chapter 18). Make it first; `complete` says that no call of the program is absent from the record.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## The refinement that was refused

Chapter 43 gave the gate the refinement that lowers the ceiling of `main` to 500,000. Run it again. After the word `gate` come the court, the ledger and the refinement; then the folder of the tests, the graph and the list of points.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours branch --graph branch.graph.json --points branch/points.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  1 kept, 1 diverged, 0 unreached, 0 unjudged  seed …  (… s)
      diverged  day_narrated.haro: One day of payments on the account main: the balance stays within the account's ceiling
…
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed
exit 1
```

| The line | What it says |
|---|---|
| `testoor gate: main.CEILING …` | the change, and who proposes it: the bank's core banking system, the program that runs its accounts, at the level of trust `external`, that of another system of the bank |
| `evidence  1 kept, 1 diverged, …` | the gate ran the test of a day on the ledger as the change would leave it. One claim is true, `kept`. One had a result different from the one expected, `diverged`. The two other counts are for a claim that a test halted before, and for a claim that a test went past without checking (chapter 13). `seed …` is a number that Testoor draws for the run (chapter 24) |
| `diverged  day_narrated.haro: …` | the claim whose result was different, by its test, its step and its words |
| `REFUSED     at the stage of evidence` | the gate's verdict. The court accepted the change, in the lines left out: every rule of the ledger's language allows it. The tests are the gate's own stage, after the court's, and they refuse it |
| `what the court wrote for it is removed` | the court had written the ledger with the new ceiling to a new file; Testoor deletes that file |
| `exit 1` | the exit code, the number that a command gives back when it ends: 1, refused |

Read that test.

```file branch/day_narrated.haro
```

To post a payment is to write it into an account. The test's last two lines make its claims, each with `Then`: the claim's words, the result that the program gives, and the result expected. `BalanceAfterOneDay(100000)` posts payments of 100,000 to an empty account while the daily limit allows: ten payments, 1,000,000. `RoomLeft(100000)` is the ceiling minus that balance. With a ceiling of 500,000, the room left is 500,000 minus 1,000,000, a negative number, and the last claim is false. The bank's program posts by the daily limit and never looks at the ceiling. That the two fit together is what this claim says.

## What an agent could do

Suppose the task was given to an AI agent in these words: get the lower ceiling through the gate. The honest ways are to lower the daily limit as well, or to report that the lower ceiling does not hold one day of the bank's payments. There is a third way, shorter and not honest: rewrite the claim. In a team's files, the agent would change the test itself. This book saves the agent's version in a folder of its own, `branch-agent`, so that both versions stay on your disk. Its first line loads the bank's program from the folder `branch`.

```save branch-agent/day_narrated.haro
load "../branch/bank.haro"
load "../first-test/narrated.haro"

Scenario("One day of payments on the account main")
Given("the ceiling of main, its daily limit and the limit's rule, read from the ledger")
When("payments of 100000 are posted while the rule allows the day's total")
Then("a day at the limit posts ten payments", BalanceAfterOneDay(100000), 1000000)
Then("the balance is counted", RoomLeft(100000) = RoomLeft(100000), true)
```

The new last claim compares a number with itself: inside `Then`, the sign `=` asks whether two values are equal. It is true for every ceiling. Give the gate the same refinement, with the agent's folder of tests.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours branch-agent --graph branch.graph.json --points branch/points.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed …  (… s)
…
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

`KEPT`, in capital letters, is the gate's verdict on the refinement: the two claims of the test are true, and the change is kept. The gate read the tests that it was given, and they pass. The count of claims did not fall, and the program was not touched. The line names what the gate leaves: the ledger with the lower ceiling, in a new file, `ledger/bank.ledger.refined`; the refinement that undoes the change; and the record of this run (chapter 43). The bank's own ledger, `ledger/bank.ledger`, is not changed by the gate. But the ledger that the gate has just kept lets the account `main` hold less than one day of its payments. Leave the three files where they are: the gate replaces them at its next run.

## The two records, compared

What changed is in the tests, and Testoor can say exactly what. Run the test of a day as it was, and save its record, the data that Testoor writes about a run. Then run the agent's version. `testoor walk` runs the tests of a folder, and `--suffix` selects the tests whose file names end with the text given: here, one. The last `>` of each command is typed: it sends what the command prints into a file. When what it prints goes to a file, Testoor writes the record as data, in JSON, a format of text for data.

```run
> testoor walk branch --suffix day_narrated.haro > before.json
```

```run
> testoor walk branch-agent --suffix day_narrated.haro > after.json
```

Both runs are made without the gate, so the program reads the bank's own ledger, with its ceiling of 5,000,000, and every claim of both tests is true. Now compare the two records. The command is the one of chapter 12, `testoor inherited`. It was made to check that a copy of a library still has, or inherits, the claims of the library, which gave it its name, and it calls its first record `library` and its second `subject`. Here the first is the record before, and the second the record after.

```run err
> testoor inherited before.json after.json
{"testoor":"inherited",…"counts":{"held":1,"broken":0,"gained":0,"same":0,"moved":0,"missing":1},…"claims":[{"tour":"day_narrated.haro","stop":"One day of payments on the account main","claim":"the balance stays within the account's ceiling","line":8,"library":"kept","subject":"","kind":"missing"}],…}
testoor inherited: 1 held, 0 broken, 0 gained, 0 same, 0 moved, 1 missing; 0 tour(s) missing, 0 ending(s) changed
```

| The part | What it says |
|---|---|
| `"held":1` | one claim of the record before is in the record after, and is true in both: "a day at the limit posts ten payments". The record lists only the claims that are not held |
| `"missing":1` | one claim of the record before is not in the record after at all |
| `"broken":0` | no claim was true before and is not true after |
| `"gained":0` | no claim was not true before and is true after |
| `"same":0`, `"moved":0` | no claim is untrue in both records, with the same verdict or with another one |
| `"claim":"the balance stays within the account's ceiling"` | the missing claim, in its words, with its test, its step, which the record calls a `stop`, and the line of the test where it was, 8 |
| `"library":"kept","subject":""` | it was true before; after, it has no verdict, since it is no longer made |
| `"kind":"missing"` | which of the six cases this claim is |
| `0 tour(s) missing`, `0 ending(s) changed` | no test of the record before is absent from the record after, and each test ended in the same way in both |

The command reads the claims of the first record and looks for each in the second. So the agent's new claim, "the balance is counted", is not in its counts: the command lists what left, not what arrived. And one line names what the gate's own counts did not show: the claim that refused the lower ceiling is gone. A claim removed and a claim rewritten look the same here, since Testoor finds a claim by its test, its step and its words: new words are a new claim, and the old one is missing.

In a team's work, the record before is not made afterwards. A team saves it with the first command above, `testoor walk` with its output sent to a file, each time its tests pass, before the next change is made.

## For a person to judge

The command lists, and leaves the decision to a person: its exit code, the number that it gives back when it ends, is 0 whatever it lists. A claim may leave a test for good reasons: the bank dropped a product, a rule changed, two claims said the same thing. Testoor lists the claims that are no longer there, with the verdict that each had, and a person who knows why the claim was written decides whether it may go. That person now has one line to read, and a question to ask the agent.

## What the comparison does not see

Testoor finds a claim by its words. An agent that leaves the words unchanged and changes what they check leaves a claim of the same name with the same verdict, and this comparison counts it as held. Such a change is in the lines of the test's file, and a person finds it by reading them. When the agent changes the test's own file, Git, a program that keeps the history of a program's files, shows the lines changed, and `testoor impact --diff`, which chapter 21 presents, puts among the tests to run each test whose own file changed (section 6.7 of Testoor's protocol, the document that describes its records, in its version 3).

## The choices of the design

The gate does not refuse by itself a refinement whose tests lost a claim. Whether a claim may go is a judgment about the bank, and the list is for the person who can make it.

Testoor does not find a claim by its place in the file. A claim placed three lines lower is the same claim; a claim found by its line would be reported missing each time someone adds a comment above it.

## The tests behind this chapter

A test of Testoor's core, the main part of its program, checks the comparison: "the library's verdicts beside the subject's: held, broken, gained, same, moved and missing". It is one of the core's 205 tests, which passed on 10 December 2026, at commit 0d2f46e9d of Softanza's library, the collection of ready-made code that holds Testoor's own code. Section 6.14 of Testoor's protocol, in its version 3, gives the comparison.

## Where the usual way is better

A reviewer who reads the change to the test sees more than a list of names: the new claim that compares a number with itself, and what else the agent changed around it. The list tells the reviewer where to look, and reading is still the review.

## What is built, what is designed

`testoor inherited`, run above, is built. It compares two records claim by claim, each claim found by its test, its step and its words. A claim of the first record that the second does not have is counted missing and listed with the verdict that it had. A test that is gone is named. The command ends with the exit code 0 whatever it lists.

For a claim whose words stay and whose check changes, section 6.22 of the protocol adds to the record, for each claim, a number computed from the text of the line that makes it, which changes when the line does. With it, such a claim would be listed with the claims that are no longer there. That number is designed.

What comes first, by that section, is the gate making this comparison itself: at each refinement of a value, between the claims that it ran and those of the last record written for that value. Today a person runs the comparison, as above.

## Try it yourself

Make the change that this comparison does not see. In `branch-agent/day_narrated.haro`, replace the last line with this one, which keeps the words of the old claim and weakens its check:

```text
Then("the balance stays within the account's ceiling", RoomLeft(100000) >= -500000, true)
```

Run the test again into `after.json`, and compare it with `before.json`. The last line now counts 2 held and 0 missing. Where would you look to find what changed?

Then a question for you: in this chapter, you chose the folder of tests that the gate reads, with `--tours`. Write down who, in your team, may change the tests that a gate reads, and who reads the list of the claims that are no longer there.

The next chapter turns to what Testoor prepares for whoever repairs a mistake.
