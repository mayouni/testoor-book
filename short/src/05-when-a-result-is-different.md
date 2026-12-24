---
id: when-a-result-is-different
number: 5
title: When a result is different
says: "Either the program is wrong or the test is, and you find out by working out the right result without looking at either."
status: draft
---

The test expected one result, and the program gave another. Which of the two is wrong? Here is a run where this happens twice: once because of the test, once because of the program, and nothing in the run says which is which. I show you how I find out, and the one shortcut that you must refuse.

::: figure s05-who
Work out the right result by yourself. It shows you which side to correct.
:::

## The shop makes price cuts

A price cut is a negative number: -4 takes 4 from the bill. A colleague rewrote `Largest` so that it also works when nothing was sold. It is in the folder `price-cuts`.

```file price-cuts/shop.haro 11-19
```

It is three lines shorter than the agent's version in chapter 1. The search starts from 0, so an empty list gives 0 without any question. Clever, isn't it?

Here is the test.

```file price-cuts/shop_narrated.haro
```

## Two results are different

```run
> testoor walk price-cuts --prose --values
DIVERGED    price-cuts/shop_narrated.haro  3 stops: 2 kept, 2 diverged  …
    diverged  Three prices  …
        diverged  their total is 21
            expected: 21
            got:      20
    diverged  Three price cuts  …
        diverged  the largest of -4, -10 and -6 is -4
            expected: -4
            got:      0
…
exit 1
```

Look away from the program and from the test. Take only the *situation*, and work out the right result yourself.

**The first claim.** The prices are 4, 10 and 6. Add them: 4 and 10 make 14, and 6 more make 20. The program gave 20. So the program is right, and the test is wrong: someone wrote 21.

**The second claim.** The price cuts are -4, -10 and -6. Which is the largest? Think of a thermometer: -4 is above -6, and -6 is above -10. So it is -4, and the test is right. The program gave 0, a number that is not even in the list.

Why 0? The search starts from 0, and no negative price is larger than 0. The clever line answers well for an empty list, and wrongly for every list of price cuts.

## Correct each on its own side

In the test, 21 becomes 20. In the program, the search starts again from the first price, and the empty list gets its own question, as in chapter 1. `Receipt` stays as it was.

```save price-cuts/shop.haro
func Total(vPrices)
    nTotal = 0
    for nPrice in vPrices
        nTotal = nTotal + nPrice
    end
    return nTotal
end

func Largest(vPrices)
    if Len(vPrices) = 0
        return 0
    end
    nLargest = vPrices[1]
    for nPrice in vPrices
        if nPrice > nLargest
            nLargest = nPrice
        end
    end
    return nLargest
end

func Receipt(vPrices)
    return "total " + String(Total(vPrices)) + ", largest " + String(Largest(vPrices))
end
```

```save price-cuts/shop_narrated.haro
load "shop.haro"
load "../shop/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)

Scenario("Three price cuts")
Then("the largest of -4, -10 and -6 is -4", Largest([-4, -10, -6]), -4)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
```

```run
> testoor walk price-cuts --prose --values
KEPT        price-cuts/shop_narrated.haro  3 stops: 4 kept  …
…
exit 0
```

Four claims kept. Both sides were corrected, and each for a reason that you can say aloud.

## The shortcut to refuse

There was a faster way, and you have seen it already. Write 20 in place of 21 and 0 in place of -4: copy what the program gave into the test, and every claim is true.

The first copy happens to be right. The second one writes the mistake into the test, and from that day the test *defends* the mistake: whoever repairs the program will be told that they broke it.

> Never copy the program's result into the test before you have worked it out yourself.

I ask this of a person, and I ask it twice of an AI agent. An agent told to "make the tests pass" can take the shortest way, and the shortest way is often to change the test. Chapter 19 shows how a change that weakens a claim is seen.

## When nobody is wrong

There is a third case. In chapter 2, your claim said that the receipt is `total 20, largest 10`. If the shop chooses other words for its receipt, the claim is false, and yet nobody made a mistake: what you want has changed. Then you change the test, on purpose, and you say why.

| You worked out the result, and | The one to correct |
|---|---|
| it is the one that the program gave | the test |
| it is the one that the test expected | the program |
| both are right, for two different wishes | the test, once the new wish is decided |

## What to remember

- A different result does not say who is wrong. Work out the right one from the situation, without looking at the program.
- Never copy the program's result into the test to make the claim true.
- When the wish itself has changed, change the test, and say why.

## Try it yourself

An agent proposes this change to you: "I corrected the test: the largest of -4, -10 and -6 is now 0, and all the tests pass." Write your reply in two sentences, before you read further. The first says what is wrong, and the second says what the agent must change.

Here is mine: "The largest of three numbers must be one of them, and 0 is not in the list. Put -4 back in the test, and correct `Largest`, which must start from the first price." If your reply talks only about the test, read the second claim again.

You have looked at claims, one by one. Now step back and look at the whole program: it has a shape, and Testoor can draw it.
