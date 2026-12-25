---
id: the-same-run-twice
number: 9
title: The same run, twice
says: "A result that depends on chance or on the time can change while the program stays the same. The test sets both, and the run can be repeated."
status: draft
---

You run a test, and it is kept. You run it again a moment later, and it diverges, though nobody touched the program. Which of the two runs do you believe? I begin this part with that question, because a test that changes its answer cannot be trusted, whatever it claims.

::: figure s09-twice
On the left, chance and the time change from one run to the next. On the right, the test sets them, and every run is the same.
:::

## A gift for one customer in two

The shop offers a gift, and chance decides who gets it. The receipt also gives the time of the sale.

```file luck/shop.haro 5-14
```

`Random(1)` draws 0 or 1, as you toss a coin. `ClockNow()` gives the time, counted in thousandths of a second, written `ms`, from the moment when the program started. It comes from the file `testoor_clock.haro`, which the shop loads on its first lines.

Here is the test.

```file luck/gift_narrated.haro
```

Run it several times, and wait a few seconds between the runs.

```run
> testoor walk luck --prose
… luck/gift_narrated.haro  1 stops: …
…
```

The page cannot print the first word of that line, and this is the whole problem: it is sometimes `KEPT` and sometimes `DIVERGED`. Such a test is called **flaky**, a word for something that you cannot count on.

A flaky test does more harm than it seems. The first week, people run it again until it is kept. The next month, it finds a real mistake, and nobody looks any more.

## Why repeating is not enough

You may think of running the test twenty times in a row, and Testoor can do it, with `--repeat 20`. When two of the runs differ, it adds the word `FLAKY` to the line. Try it several times: on my computer, the word appeared about one time in two.

The reason is simple. Haro prepares its random numbers from the time of day, in whole seconds, and twenty small runs take about one second. The runs that fall in the same second toss the same coin. So a repeated test can look steady, and be flaky all the same.

Testoor has a surer way: it looks at the path. You know the first two commands from chapter 7: they make a copy that tells where it goes, and keep the record of its run.

```run err
> testoor probe luck --into luck-probed --out luck.graph.json
…
```

```run
> testoor walk luck-probed --graph luck.graph.json --ladder --json > luck.json
```

The third one is new. **`varies`** looks for the functions that can make two runs differ, and for the tests that went through them.

```run err
> testoor varies luck/shop.haro --logbook luck.json --out luck.varies.json
testoor varies: luck-probed/gift_narrated.haro reached chance: 1 function(s); NOT CONTROLLED: chance (it set no seed)
…
```

`reached chance` says that the test went through a function that draws at random. `NOT CONTROLLED` says that the test left the draw free. One run is enough to know it.

## The test sets the chance and the time

A program does not really draw at random. It calculates a list of numbers that look like chance, from a first number called the **seed**. The same seed gives the same list. So write the seed in the test, and set the clock too. The two functions that do it, `Seed` and `ClockTo`, come from the same file as `ClockNow`.

```save luck/gift_narrated.haro
load "shop.haro"
load "../shop/narrated.haro"

Seed(7)
ClockTo("frozen", 1500)

Scenario("A customer pays")
Then("there is a gift", Gift(), "a gift")
Then("the receipt gives the time", SaleTime(), "sold 1500 ms after the opening")
```

`Seed(7)` chooses the list number 7. `ClockTo("frozen", 1500)` stops the clock at 1500 ms, and this makes a second claim possible, about a time that nobody could guess before.

```run
> testoor walk luck --prose
KEPT        luck/gift_narrated.haro  1 stops: 2 kept  …
…
exit 0
```

Run it today, tomorrow, twenty times: on your computer the answer stays the same. Between Windows and Linux, the list behind a seed can be different. If your test diverges on the gift, try `Seed(1)`, then `Seed(2)`, until the customer gets one.

Then ask `varies` again, on a new copy.

```run err
> testoor probe luck --into luck-probed-2 --out luck-2.graph.json
…
```

```run
> testoor walk luck-probed-2 --graph luck-2.graph.json --ladder --json > luck-2.json
```

```run err
> testoor varies luck/shop.haro --logbook luck-2.json --out luck-2.varies.json
testoor varies: luck-probed-2/gift_narrated.haro reached chance: 1 function(s); the clock: 1 function(s)
…
```

The test still goes through chance, and now through the clock too, but `NOT CONTROLLED` has disappeared: it sets both. The shop itself is as it was, and for its customers, chance still decides.

## What to remember

- A flaky test changes its answer while the program stays the same. Correct it at once, before people stop reading it.
- `testoor varies` names the tests that go through chance or time without setting them, even when their answer looks steady.
- `Seed` sets the chance, `ClockTo` sets the time, and both are written in the test for everyone to read.

## Try it yourself

The other customer has no gift, and no claim speaks of it. Add a second scenario to `luck/gift_narrated.haro`, which claims that `Gift()` gives `"no gift"`. Write a second `Seed` just above this claim: the one at the top of the file has already given its first number.

Which seed? You cannot know before you try, so try 3, then 4, and so on. With `--prose --values`, Testoor prints what it got. When you read `2 stops: 3 kept`, you have tested the two sides of the coin.

Your test now gives the same answer each time. The next chapter says how strong that answer is.
