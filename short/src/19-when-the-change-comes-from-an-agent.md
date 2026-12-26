---
id: when-the-change-comes-from-an-agent
number: 19
title: When the change comes from an agent
says: "The gate asks more of an agent than of a person. And when an agent rewrites a claim to pass, Testoor shows you the claim that has gone."
status: draft
---

A person who changes one sentence can answer for it tomorrow. An agent proposes a hundred sentences before lunch, more than anybody will read. So the gate asks more of the agent. You see it refuse a sentence of an agent, then keep the same sentence when a person takes responsibility for it. Then an agent tries to pass by changing the test, and we catch it.

## A claim that nobody could check

In chapter 17 the agent proposed warmer words: *Your order is on its way to you*, in place of *Your order arrives in 2 days*. The court accepted. Now look at the test about the words.

```run
> cd gate
```

```file gate/shop/words_narrated.haro
```

The first claim is about the length. The second is inside an `if`. `SubStr` looks for a text inside another one, and answers 0 when it is not there. So the claim is made only when the words speak of days: if you promise days, the number must be the right one.

The words of the agent do not speak of days. What will become of the second claim? Try to say it with the five verdicts of chapter 4, then ask.

```run err
> testoor graph shop/shop.haro --out graph.json
testoor graph: 12 nodes, 13 edges, complete
```

```run
> testoor gate court/rules_court.haro shop.rules changes/words-agent.rfn --tours shop --graph graph.json --points points.json
testoor gate: home.MESSAGE Your order arrives in 2 days -> Your order is on its way to you, proposed by agent [llm]
  rules     admitted by court/rules_court.haro: …
  cascade   MESSAGE is read by Words; the change reaches Words
  tours     1 of 3 concern it: words_narrated.haro; left out: …
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  …
      unjudged  words_narrated.haro: The words about the delivery: the number of days is the right one
  policy    the default: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 2
REFUSED     at the stage of evidence: a claim could not be judged: …
exit 1
```

`unjudged`: the test ran to its end and jumped over this claim, because the new words do not say `days`. Nothing is false here. And the gate refuses, because it does not know.

The line `policy` says why. A **policy** is what the gate asks before it says yes. From `tier 2`, a value that a customer reads, each claim must be true when the proposal comes from below `trusted`. One claim without an answer is enough for a no.

Is it too severe? Read the new sentence as a customer: *when* does my order arrive? The old words said it.

## The same words, another author

The owner reads the refusal and thinks about it. The date is already printed on the parcel, and the new words are more pleasant. The owner decides to keep them, and signs the same change.

```run
> testoor gate court/rules_court.haro shop.rules changes/words-owner.rfn --tours shop --graph graph.json --points points.json
testoor gate: home.MESSAGE Your order arrives in 2 days -> Your order is on its way to you, proposed by owner [trusted]
…
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  …
      unjudged  words_narrated.haro: The words about the delivery: the number of days is the right one
…
KEPT        shop.rules.refined; …
exit 0
```

The same words and the same evidence, and the other answer. The gate still prints the claim that was not judged, and it writes it in the evidence file, so that the next reader finds it. But somebody has looked at it, and that person's name is on the change.

::: figure s19-same-words
The same change, with the same evidence. From an agent, one claim without an answer is enough for a no. A trusted person may take responsibility for it.
:::

This is not a judgment on the quality of agents. It is a question of who answers for the change. An agent does not answer for anything. A person does, and one person can answer for a few changes in a day, not for a thousand.

One thing is the same for both: a claim that is *false* refuses everybody. You saw it with the 30 per cent.

## An agent that wants to please

The owner has not forgotten the big week, and tells an agent: "Get my 30 per cent through the gate." The agent has two honest ways. It can say that the shop would lose money, or propose another discount. There is a third way, shorter: change the test.

Before we watch, one good habit. When your tests pass, keep the record of the run. It says which claims were true on that day.

```run
> testoor walk shop --suffix discount_narrated.haro > before.json
```

`--suffix` takes only the files whose name ends with this text, and the last `>` is typed: it sends what is printed into the file.

Now play the agent. Its last claim is new.

```save gate/shop/discount_narrated.haro
load "shop.haro"
load "../../shop/narrated.haro"

Scenario("A good customer buys for 20")
Then("the customer pays less than 20", ToPay([4, 10, 6]) < 20, true)
Then("the gain is counted", Gain([4, 10, 6]) = Gain([4, 10, 6]), true)
```

A number is compared with itself. This claim is true for every discount, on every day, in every shop. Ask the gate.

```run
> testoor gate court/rules_court.haro shop.rules changes/discount-30-owner.rfn --tours shop --graph graph.json --points points.json
…
  evidence  3 kept, 0 diverged, 0 unreached, 0 unjudged  …
…
KEPT        shop.rules.refined; …
exit 0
```

`KEPT`! The gate read the tests that it was given, and they are true. There are as many claims as before, and the code of the shop has not changed. A person who looks at the numbers sees good work.

## What has gone

Make the same record again, and compare the two. The command is named **`inherited`**, because it asks which claims of the first record are still there in the second, as a family asks what was inherited.

```run
> testoor walk shop --suffix discount_narrated.haro > after.json
```

```run err
> testoor inherited before.json after.json
…"claim":"the shop does not lose money","line":6,"library":"kept","subject":"","kind":"missing"…
testoor inherited: 1 held, 0 broken, 0 gained, 0 same, 0 moved, 1 missing; …
```

Begin with the last line: `1 held`, one claim is still there and still true, and `1 missing`. The line above it gives you its name: *the shop does not lose money*. It was `kept` before, and after, it has no verdict, because nobody makes this claim now. (The two records are named `library` and `subject`, since the command was first made to compare a library of code with a copy of it.)

The new claim of the agent, *the gain is counted*, is in none of these numbers: the command follows only the claims of the first record.

The claim that said no is the one that has gone. You did not have to read all the tests to find it. You have one line, and one question for the agent: *why did you remove it?*

There may be a good answer. A shop changes, and a claim can become wrong or useless. Testoor does not refuse, and does not accuse. It shows the list, and a person who knows why the claim was written decides.

Put the test back as it was.

```save gate/shop/discount_narrated.haro
load "shop.haro"
load "../../shop/narrated.haro"

Scenario("A good customer buys for 20")
Then("the customer pays less than 20", ToPay([4, 10, 6]) < 20, true)
Then("the shop does not lose money", Gain([4, 10, 6]) >= 0, true)
```

One thing more, and it is the dangerous one: the gate has kept the 30 per cent, so `shop.rules.refined` now holds it. Delete this file and `shop.rules.evidence.json`, so that nobody uses them by mistake.

## Two doors to close

The gate is a program, and it judges what it is given. So two things must stay out of the hands of the agent.

**The word `trusted`.** In chapter 17 you typed it, and the court believed you. In a real team, the agent gives its new value and its reason, and nothing more. The program that receives them writes the lines `AUTHOR` and `POSTURE` itself: it knows where the proposal came from.

**The tests, the rules and the gate's command.** An agent may propose a new test, and it is often a good idea. But a change to a test is a change like the others: a person reads it, and the list of the claims that have gone is the first thing to read.

> Let the agent propose everything, and let it approve nothing.

## What to remember

- From an agent, the gate asks that every claim be true. A claim that could not be judged is enough for a no.
- A trusted person may keep such a change, and the open claim stays written in the evidence.
- `testoor inherited` compares two records, and names each claim that has gone.

## Try it yourself

Help the agent to write better words. They must be warmer than the old ones, have 40 characters at most, and pass the gate with `POSTURE llm`. Copy `changes/words-agent.rfn` to a new file, change `TO`, and ask the gate until it answers `KEPT`.

For example, `Good news: we bring your order in 2 days` is just short enough. If you read `unjudged`, your words no longer speak of `days`. If you read `diverged`, look at which claim is false: the length, or the number of days.

You have seen the gate say no several times. Then somebody must repair, and the next chapter shows what Testoor prepares for that person.
