---
id: why-a-gate-needs-tests
part: 1
number: 5
title: Why a gate needs tests
subject: a gate's evidence
says: "Haro checks a change against the rules written for it, and a change can respect every rule and still break the program, because no rule runs the program; only its tests do, so the gate needs what the tests show, and giving the gate that evidence is what Testoor is made for."
stage:
  built: "Haro's court checks a refinement against the rules of its declaration; Testoor runs the tests of the program as the refinement leaves it and gives a record and a number that a program can read; every run of this chapter, made one after the other; in Softanza's library, a gate with a stage of evidence that runs a program's tests on each refinement"
  designed: "in Haro, the gate asking Testoor's record as one of its stages, so that a refinement is kept on its rules and on its tests at once"
  next: "Part X: the gate at work on the evidence of the tours that a refinement concerns"
status: draft
---

This chapter is about the evidence that a gate needs, beyond its rules. A refinement is a change to a program, written down with its author; the gate is the check that it must pass before it is kept; and for a language made with Haro, Softanza's programming language, the court is the program that makes that check (chapters 2 to 4). A test is a small program that runs the program and checks its results, and each result that it expects is a claim; Testoor, the testing framework that this book is about, runs the tests. I show two refinements of the bank's ledger that the court accepts, both through its five stages, the five checks of chapter 2. I run one test of the bank's program after each. The first keeps its claim, and the second does not. And I say why no rule caught the second, and why the gate needs what the test showed. As in the introduction, a command is typed in a command window, after the sign `>`.

## What is usually done

Programs check their settings with rules: a number must lie between two limits, a currency must be one of a list, a field must not be empty. Programmers write these rules in the program, or in the screen where the settings are changed, and a value that breaks one is refused at once.

The tests of the program live somewhere else. A team of programmers runs them when its code changes, with a service, a program on a server, that starts them by itself. A change to a setting is often made outside the code, on a screen of settings or in a file that the program reads when it starts, and the team's tests are not run for it.

So a value that respects its rules is usually kept, and what it does to the rest of the program is found when the program runs: by the people who use it, if nobody finds it first.

## The principle of this chapter

**Haro checks a change against the rules written for it, and a change can respect every rule and still break the program, because no rule runs the program; only its tests do, so the gate needs what the tests show, and giving the gate that evidence is what Testoor is made for.**

::: figure ch05-rules-tests
The rules check the value without running anything; the tests run the program. A change can keep every rule and still break the program, so the gate needs both.
:::

## A program, and its test

A bank has a program that posts payments to its accounts: to post a payment is to write it into an account. Here is a small program of this book's examples that does the same, written in Haro, beside the ledger: it is in the folder `ledger`, and you do not need to save it. The function `BalanceAfterOneDay()` posts payments of one amount to an empty account, one after the other, for as long as the day's limit allows, and gives the balance at the end of the day: `nBalance = 0` starts from zero, `while` repeats the line under it for as long as one more payment stays within the limit, and `return nBalance` gives the balance back. The function `NumberAfter()` finds a word in the text of a ledger, such as `CEILING `, and reads the digits after it as a number: `SubStr()` gives the place of the word in the text, or 0 when it is not there, in which case the function gives -1; `IsDigit()` asks whether a character is a digit; and `nI++` moves to the next character. The first `CEILING ` of the ledger is that of `main`, its first account.

```file ledger/day.haro
```

And here is a test of it, written with the four functions of the introduction, which are in the file `narrated.haro` beside the ledger: `Scenario`, `Given`, `When` and `Then`. It reads the ledger as the last refinement left it: the court never changes the ledger that it is given, and writes the refined ledger to a new file, `ledger/bank.ledger.refined`. It makes one claim: after a full day of payments, the balance of the account `main` stays within the account's ceiling. Its `Then` compares two results: whether the balance is within the ceiling, which is `true` or `false`, and `true`, the result expected. Save it beside the ledger.

```save ledger/bank_narrated.haro
load "narrated.haro"
load "day.haro"

# The ledger as the last refinement left it.
tLedger = Read("bank.ledger.refined")
nCeiling = NumberAfter(tLedger, "CEILING ")
nDaily = NumberAfter(tLedger, "DAILY ")

Scenario("One day of payments on the account main")
Given("the ceiling of main and its daily limit, read from the ledger")
When("payments of 100000 are posted while the day's limit allows")
Then("the balance stays within the account's ceiling", BalanceAfterOneDay(nDaily, 100000) <= nCeiling, true)
```

This test runs the program. The daily limit of `main` is 1,000,000, so the test posts ten payments of 100,000, one after the other, and compares the balance it reaches with the ceiling.

## The first refinement

Take the refinement of chapter 2, which raises the ceiling of `main` from 5,000,000 to 9,000,000. The court accepts it.

```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_external.rfn
admitted: main.CEILING 5000000 -> 9000000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.revert.rfn
```

The court passed the refinement through its five stages: the ledger was written correctly, the value had the right kind, the refined ledger was still valid, the author and the reason were named, and the posture reached the floor. Then it wrote the refined ledger, and the undo in another file. Now run the test on the ledger as this refinement left it. `walk` runs every test of a folder, here `ledger`, and `--prose` asks for the result as text for a person.

```run
> testoor walk ledger --prose
KEPT        ledger/bank_narrated.haro  1 stops: 1 kept  (… s)
…
exit 0
```

The first line says `KEPT`: the test ran to its end and its claim is true. `1 stops` counts the steps of the test, here one scenario. A day at the limit brings the balance to 1,000,000, within a ceiling of 9,000,000. The last number, 0, says that no claim was false.

## The second refinement

Now the bank's core banking system, the program that runs its accounts, proposes the opposite: the treasury holds less cash this quarter, these three months, so the ceiling of `main` goes down, to 500,000. Its `KIND` is a knob, a number turned up or down; its `POSTURE`, `external`, is its level of trust, which reaches the lowest level of trust allowed to change a ceiling (chapter 2). The note on its first line calls that level the point's floor: a point is Haro's word for a value that may change. Each refinement is given the same ledger, `bank.ledger`, so this one starts again from 5,000,000. Save the refinement.

```save ledger/ceiling_low.rfn
-- ceiling_low.rfn -- the core banking system lowers the ceiling of the account main, at the point's floor.
DEFINE REFINE lower_the_ceiling AS (
  TARGET "main.CEILING", KIND knob,
  FROM "5000000", TO "500000",
  AUTHOR "the-core-banking-system", POSTURE external,
  REASON "the treasury holds less cash this quarter; lower the ceiling"
) RATIONALE "A ceiling is a knob an external actor may turn"
```

Give it to the court.

::: plate A lower ceiling, accepted by every stage of the gate
```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_low.rfn
admitted: main.CEILING 5000000 -> 500000 [external] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.revert.rfn
```
In words: the court accepts the lower ceiling. The ledger is still written correctly, the value has the right shape, the ledger as a whole is still valid, the author and the reason are named, and the level of trust is high enough.
:::

Every stage passed. Run the test again.

::: plate The same test, after the lower ceiling
```run
> testoor walk ledger --prose
DIVERGED    ledger/bank_narrated.haro  1 stops: 0 kept, 1 diverged  seed …  (… s)
    diverged  One day of payments on the account main  (… s)
        diverged  the balance stays within the account's ceiling
…
exit 1
```
In words: the result is different from the one that the claim expects. Testoor names the claim, and gives the number 1.
:::

`DIVERGED` is Testoor's word for a test that ran to its end with a claim whose result was different from the one expected. The record names the scenario and the claim. The seed, after the counts, is a starting number for random choices, which chapter 24 explains; this test makes none. A day at the limit brings the balance to 1,000,000, and the account may now hold 500,000.

## What the court could not see

The court checked each rule of the declaration, and each one held. The ceiling is a number. The daily limit is a number. No account has two limits. The author may change the ceiling.

No rule of the declaration relates a limit to the ceiling of its account. Each value, alone, is correct. The mistake is in what follows from the two together when the program runs: a day of payments that the limit allows leaves a balance that the account may not hold.

Could the declaration hold such a rule? It could, and then the court would refuse the second refinement. But a declaration holds the rules that its authors foresaw. A test runs the program, and finds what follows from all the rules together, including what nobody thought to forbid.

That is the reason for this chapter's principle. A gate that checks only rules keeps a change that respects them all and breaks the program. The gate needs a second kind of evidence: what the tests of the program show when they run on the program as the change would leave it.

## The evidence that a gate reads

Look at what Testoor gave after the second refinement: a record that names the claim whose result was different, and a number, 1, which a program reads at the end of the run. A person reads the record. A gate is the check, made by a program; that program reads the number, and the record, in its form as data written in JSON, if it needs the name of the claim.

In this chapter you ran the court and the tests one after the other, by hand, and you read the two results yourself. Part X shows the gate that asks Testoor as one of its checks: it finds the tests that a refinement concerns, runs them on the program as the refinement would leave it, and keeps or refuses the refinement on their record. That is what Testoor was made for, and the seven principles of this book, one in each of Parts II to VIII, are what make its record trustworthy.

## The choices of the design

The gate does not rest on rules alone. A refinement that respects every rule and breaks the program would be kept, and found later, by the people who use the program.

The gate has no record of its own, apart from the one a person reads. The gate reads the same record as the person, in its form for a program, so that what the gate decided can be read by the person, line by line.

## The tests behind this chapter

The test of this chapter is the book's own: one claim, on one account, run after each refinement.

Softanza's library, the large collection of ready-made code that Softanza's programs are built with, already holds a gate with a stage of evidence, a stage that asks for the evidence of the tests, in which the tests of a program are run on each refinement and their record decides; a guard, a test that the library keeps for itself, tests that gate with 35 claims on a small program written for it (Softanza's library, commit c5c8f7628, measured on 29 November 2026). Part X shows that gate, and the cases of Haro's that Testoor runs.

## Where the usual way is better

A rule is checked at once, before any test runs, and needs no test to be written. Many programs have few tests for their settings, and a rule catches what a missing test cannot.

A rule says what is forbidden in the bank's own words, where a test says it through a run of the program. A treasurer reads `ONE_LIMIT` in a declaration more easily than a function that posts payments.

And a test checks only what it claims. The test of this chapter claims one thing about one account. A ceiling of 500,000 could break another part of the program that no claim speaks of.

## What is built, what is designed

Haro's court checks a refinement against the rules of its declaration. Testoor runs the tests of the program as the refinement leaves it, and gives a record and a number that a program can read. Every run of this chapter shows the two, one after the other.

In Softanza's library, a gate with a stage of evidence is built: it runs the tests of a program on each refinement, and their record decides. In Haro, a gate that asks Testoor's record as one of its stages, so that a refinement is kept on its rules and on its tests at once, is designed. Part X shows both.

## Try it yourself

Find the lowest ceiling of `main` that keeps the claim of this chapter true, with the daily limit of 1,000,000. Write a refinement to that ceiling, give it to the court, and run the test.

Then try to write the missing rule into the declaration of the language of ledgers, as a constraint in the way of `one_limit_per_account` in chapter 4: a daily limit must not pass the ceiling of its account. If the words of the declaration can say it, make the court again and give it the refinement of this chapter. If they cannot, write down what they would need. Answer that question yourself.

The next chapter tells where Testoor comes from: the tests of Softanza's own library, and the four things its programmers needed from a testing tool.
