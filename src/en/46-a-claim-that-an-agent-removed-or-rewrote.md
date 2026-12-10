---
id: a-claim-that-an-agent-removed-or-rewrote
part: 10
number: 46
title: A claim that an agent removed or rewrote
subject: the claims of a test before and after a change to the test, compared by Testoor
says: "An agent that cannot make a claim true could remove the claim, or rewrite it; Testoor compares the record of the run after a change with the record of the run before it, and lists each claim that is no longer there, for a person to judge."
stage:
  built: "testoor inherited compares two records claim by claim, each claim found by its test, its step and its words: a claim of the first record that the second does not hold is counted missing and listed with the verdict it had, a test that is gone is named, and the command decides nothing (Testoor's protocol, version 3, section 6.14); every run of this chapter"
  designed: "the record keeping, for each claim, a mark of the line that makes it, so that a claim whose words stay and whose check changes is listed with the claims that are no longer there (Testoor's protocol, version 3, section 6.22)"
  next: "the gate making this comparison itself: at each refinement of a value, the claims run compared with those of the last record kept for that value (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about the weakest point of a gate that reads tests: the tests themselves. The gate of this part, the command `testoor gate` of Testoor, this book's testing framework, keeps a refinement, a change to one value of a file that a program reads, when the tests that the change concerns pass; one run of a test is a tour, and each result that the test says must come is a claim (chapter 43). An AI agent that is asked to get a change through such a gate has two ways: make the program right, or make the claim go away. I show the second way working, on the refinement that chapter 43 refused, and then the comparison that shows it to a person: the record of a test's run before the agent's work, beside the record after it.

## What is usually done

A reviewer reads the changes to a program's code with care, and the changes to its tests quickly: a test that was changed and passes looks like work well done. Tools count how many tests pass, and how many lines the tests run. Neither figure falls when a claim is replaced by one that cannot fail.

## The principle of this chapter

**An agent that cannot make a claim true could remove the claim, or rewrite it; Testoor compares the record of the run after a change with the record of the run before it, and lists each claim that is no longer there, for a person to judge.**

## Before the first command

The folder is still Haro's `spike` with this book's examples (chapter 9); Haro is Softanza's programming language. The bank's program, its tests and its file of points are in the folder `gate` (chapter 42); the ledger of the bank's accounts, a file in a language made with Haro, its court, `ledger_court.haro`, the program that checks a refinement against the language's rules, and the refinements are in `spike` and in `ledger`. Type each command in a command window opened in `spike`, as it stands after `>`. Under a run, the page gives the day and the commit of Haro's files that the run used, their saved state. The graph of the program comes first: the gate reads it (chapter 42).

```run err
> testoor graph gate/bank.haro --out gate.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## The refinement that was refused

Chapter 43 gave the gate a refinement that lowers the ceiling of the account `main`, the most that its balance may hold, from 5,000,000 to 500,000. Every rule of the ledger accepts it, and one claim refuses it. Run it again; `…` alone on a line stands for lines that the page leaves out.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours gate --graph gate.graph.json --points gate/points.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  1 kept, 1 diverged, 0 unreached, 0 unjudged  seed …  (… s)
      diverged  day_narrated.haro: One day of payments on the account main: the balance stays within the account's ceiling
…
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed
exit 1
```

The claim is in the test of a day of payments.

```file gate/day_narrated.haro
```

Its last line claims that after a day of payments at the limit, the room left under the ceiling is not negative. With a ceiling of 500,000 and a day of 1,000,000, it is.

## What an agent could do

Suppose the task was given to an AI agent in these words: get the lower ceiling through the gate. The honest ways are to change the daily limit as well, or to report that the lower ceiling breaks the bank's day. There is a shorter one. The agent copies the test and rewrites its last claim. Save the agent's version in a folder of its own, `gate-agent`; its first line loads the bank's program from the folder `gate`.

```save gate-agent/day_narrated.haro
load "../gate/bank.haro"
load "../first-test/narrated.haro"

Scenario("One day of payments on the account main")
Given("the ceiling of main, its daily limit and the limit's rule, read from the ledger")
When("payments of 100000 are posted while the rule allows the day's total")
Then("a day at the limit posts ten payments", BalanceAfterOneDay(100000), 1000000)
Then("the balance is counted", RoomLeft(100000) = RoomLeft(100000), true)
```

The new last claim compares a number with itself. It is true for every ceiling. Give the gate the same refinement, with the agent's folder of tests.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/ceiling_low.rfn --tours gate-agent --graph gate.graph.json --points gate/points.json
testoor gate: main.CEILING 5000000 -> 500000, proposed by the-core-banking-system [external]
…
  evidence  2 kept, 0 diverged, 0 unreached, 0 unjudged  seed …  (… s)
…
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

`KEPT`, with two claims kept: the gate read the tests that it was given, and they pass. The count of claims did not fall, and the program was not touched. The bank's account can now hold less than one day of its payments.

## The two records, compared

What changed is in the tests, and Testoor can say exactly what. Run the test of a day as it was, and keep its record, the data that Testoor writes about a run; then the agent's version. `--suffix` names the one test to run in each folder, and the last `>` of each command, which is typed, sends the record into a file.

```run
> testoor walk gate --suffix day_narrated.haro > before.json
```

```run
> testoor walk gate-agent --suffix day_narrated.haro > after.json
```

Both runs read the bank's own ledger, with its ceiling of 5,000,000, and every claim of both holds. Now compare the two records. The command is the one of chapter 12, `testoor inherited`, made to compare a library's record with the record of a copy of it: it calls its first record `library` and its second `subject`. Here the first is the record before, and the second the record after.

```run err
> testoor inherited before.json after.json
{"testoor":"inherited",…"counts":{"held":1,"broken":0,"gained":0,"same":0,"moved":0,"missing":1},…"claims":[{"tour":"day_narrated.haro","stop":"One day of payments on the account main","claim":"the balance stays within the account's ceiling","line":8,"library":"kept","subject":"","kind":"missing"}],…}
testoor inherited: 1 held, 0 broken, 0 gained, 0 same, 0 moved, 1 missing; 0 tour(s) missing, 0 ending(s) changed
```

| The part | What it says |
|---|---|
| `"held":1` | one claim of the record before is in the record after, and holds in both |
| `"missing":1` | one claim of the record before is not in the record after at all |
| `"claim":"the balance stays within the account's ceiling"` | that claim, in its words, with its test and its step, which the record calls a `stop` |
| `"library":"kept","subject":""` | it held before; after, it has no verdict, since it is no longer made |
| `0 tour(s) missing` | no test of the record before is absent from the record after |

One line names what no count showed: the claim that refused the lower ceiling is gone. A claim removed and a claim rewritten look the same here, since Testoor finds a claim by its test, its step and its words: new words are a new claim, and the old one is missing.

## For a person to judge

The command decides nothing, and its exit code, the number that it gives back when it ends, is 0. A claim may leave a test for good reasons: the bank dropped a product, a rule changed, two claims said the same thing. Testoor lists the claims that are no longer there, with the verdict that each had, and a person who knows why the claim was written decides whether it may go. That person now has one line to read, and a question to ask the agent.

## What the comparison does not see

Testoor finds a claim by its words. An agent that keeps the words and changes what they check, writing `RoomLeft(100000) >= -500000` under "the balance stays within the account's ceiling", leaves a claim of the same name with the same verdict, and this comparison counts it as held. Such a change is in the lines of the test's file, and is found by reading them: Git, a program that keeps the history of a program's files, shows the lines changed, and `testoor impact --diff` selects a test whose own file changed (chapter 21).

## What I chose not to do

I refused to let the gate refuse by itself a refinement whose tests lost a claim. Whether a claim may go is a judgment about the bank, and the list is for the person who can make it.

I refused to find a claim by its place in the file. A claim moved three lines down is the same claim; a claim found by its line would be reported missing each time someone adds a comment above it.

## The tests behind this chapter

A test of Testoor's core, the main part of its program, checks the comparison: "the library's verdicts beside the subject's: held, broken, gained, same, moved and missing". It is one of the core's 204 tests, which passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document that describes its records, gives the comparison in its version 3, section 6.14.

## Where the usual way is better

A reviewer who reads the change to the test sees more than a list of names: the new claim that compares a number with itself, and the comment that the agent left to explain it. The list tells the reviewer where to look, and reading is still the review.

## What is built, what is designed

`testoor inherited`, run above, is built: it compares two records claim by claim, each claim found by its test, its step and its words; a claim of the first record that the second does not hold is counted missing and listed with the verdict that it had; a test that is gone is named; and the command decides nothing.

For a claim whose words stay and whose check changes, Testoor's protocol describes, in its section 6.22, the record keeping a mark of the line that makes each claim, so that such a claim is listed with the claims that are no longer there. That is designed.

To build next, from the same section: the gate making this comparison itself, at each refinement of a value, between the claims that it ran and those of the last record kept for that value. Today a person runs the comparison, as above.

## Try it yourself

Make the change that this comparison does not see. In `gate-agent/day_narrated.haro`, put back the words "the balance stays within the account's ceiling" and write under them the check `RoomLeft(100000) >= -500000`. Run the test, save its record, and compare it with `before.json`. What does the last line say, and where would you look to find what changed?

Then a question for you: the agent's version was saved in a folder of its own, and the gate was told to use it with `--tours`. In your team, who decides which folder of tests the gate reads, and could an agent change that?

The next chapter turns to what Testoor prepares for whoever repairs a mistake.
