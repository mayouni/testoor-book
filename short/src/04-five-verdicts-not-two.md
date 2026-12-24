---
id: five-verdicts-not-two
number: 4
title: Five verdicts, not two
says: "A claim can be true, different, never reached, impossible to judge, or left to a person: each one asks you to do something else."
status: draft
---

"Did the tests pass?" The question accepts two answers, yes or no, and two are not enough. We take two small tests in which everything happens at once, we run them, and we read together what became of each claim. You leave with five words, and with what to do for each.

::: figure s04-five
What became of a claim, in five verdicts. Each one asks you to do something different.
:::

## Two tests, on purpose

A **verdict** is what Testoor says about one claim after the run. To see all five in one page, here are two tests. The first one collects, on purpose, what you should avoid in a real test. They are in the folder `verdicts`, with a copy of the shop as it was in the introduction.

```file verdicts/finished_narrated.haro
```

The second claim is false, since the largest of 4, 10 and 6 is 10. The third one is about something that you see: is the receipt easy to read? It uses `ThenPerceived`, and it has a short name, `receipt-easy-to-read`. And in the second scenario, the claim is inside an `if`: it is checked only when the total is above 100.

The other test you know. It is the shop where nothing was sold.

```file verdicts/stopped_narrated.haro
```

## Read what became of each claim

```run
> testoor walk verdicts --prose
DIVERGED    verdicts/finished_narrated.haro  2 stops: 1 kept, 1 diverged, 1 unjudged, 1 unperceived  …
    diverged  Three prices  …
        diverged  their largest is 6
        unperceived  the receipt is easy to read
    unjudged  Prices above 100  …
        unjudged  the receipt says so
BROKE       verdicts/stopped_narrated.haro  1 stops: 1 kept, 1 unreached  …
    unreached  No price at all  …
        unreached  its largest is 0
owned 2 tours, run 2 …
  claims: 2 kept, 1 diverged, 1 unreached, 1 unjudged, 1 unperceived
…
exit 1
```

Six claims, and five different verdicts!

**`kept`**: the claim was checked, and it is true. Testoor counts these claims and does not list them, because they ask nothing of you.

**`diverged`**: the claim was checked, and the result is different from the one expected. The program or the test is wrong, and chapter 5 shows how to find out which.

**`unreached`**: the program stopped before this claim. You know nothing about it, neither good nor bad. Repair what stopped the program, then run again.

**`unjudged`**: the test ran to its end, and nothing checked this claim. The total was 20, so the program jumped over the line inside the `if`. With two words only, such a test passes, and a claim that nothing checked counts as a claim that is true. That is why this verdict matters.

**`unperceived`**: only a person can judge this claim, and the record waits for that person's word. A program cannot say whether a receipt is easy to read. You can.

## The claim that waits for you

Look at the shop's receipt for 4, 10 and 6: `total 20, largest 10`. Is it easy to read? Your verdict can be written down like the others, with your name and your words, and chapter 21 does it with a sound that only an ear can judge. What counts here is that Testoor keeps the claim in view, and never answers in your place.

Of the five verdicts, this is the one that I care about most. What is clear, or pleasant, for a person is for a person to say.

## What to do for each one

| Verdict | What happened | What you do |
|---|---|---|
| kept | the result is the one expected | nothing |
| diverged | the result is different | find which side is wrong |
| unreached | the program stopped before the claim | repair what stopped it, run again |
| unjudged | the claim's line did not run | make it run, or remove the claim |
| unperceived | a person must judge | look or listen, and say it |

A test file also has one word at the beginning of its line. `KEPT` means that every claim that a program can judge was checked and is true. `DIVERGED` means that it ran to its end and that at least one result was different, and `BROKE` that it stopped on the way. A file can also be marked `UNJUDGED` or `UNPERCEIVED`, when that is all there is to say about it.

## What to remember

- After a run, each claim has one of five verdicts: kept, diverged, unreached, unjudged, unperceived.
- Only `kept` says that a claim is true. The four others each ask for a different action.
- When a claim was not checked, you do not know whether it is true, and Testoor tells you so.

## Try it yourself

In `verdicts/finished_narrated.haro`, one number makes the claim about 100 run. Find it, change it, and run the folder again.

The claim should leave the line `unjudged`. Where does it go? It becomes `diverged`, because the receipt does not say "a big sale". Did you expect it? The mistake was there from the start, behind a claim that nothing checked. If you still read `unjudged`, the total is not above your number: choose a number below 20.

Of the five, `diverged` is the one that asks the most of you, because the mistake can be on either side. It has a chapter of its own.
