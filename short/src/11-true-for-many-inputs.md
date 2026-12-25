---
id: true-for-many-inputs
number: 11
title: True for many inputs
says: "You state a rule in place of one example. Testoor tries hundreds of inputs, and when one breaks the rule, it gives you the smallest that it can find."
status: draft
---

When I choose an example, I choose the one that I have in mind, and it is often the one that I had in mind when I wrote the program. The mistake is elsewhere, in the case that I did not imagine. So let's give the choice to someone who has no habits: Testoor chooses the prices, and you only say what must be true.

::: figure s11-many
You write the rule and say which inputs are possible. Testoor tries them, and brings back the smallest one that breaks the rule.
:::

## From an example to a rule

An example says: "the average of 4 and 6 is 5". To say something about any list, you need a sentence that stays true when the prices change. Think of the average of some prices. Can it be above the largest of them? Never. This is a **rule**, and it needs no result calculated in advance.

```file many/average_property.haro
```

`TestoorInput("prices")` receives the list that Testoor chose. The rest you know, and `<=` means "is smaller than or equal to". The file `testoor_input.haro` comes with this book.

## Testoor chooses the prices

You must still say what a list of prices can be. In chapter 7 you saw that an empty list stops the average, so begin with one to three prices, each from 1 to 100.

```run err
> testoor property many/average_property.haro --domain "prices list 1..3 of int 1..100"
testoor property: average_property did not hold: counterexample {"prices":[1,1,2]}, the run's state unreached, after 10 shrink(s) from {"prices":[13,48,84]}, the input 11 of those tried …
```

`--domain` describes the inputs: a list of one to three whole numbers, `int`, from 1 to 100. Testoor also prints a line for other programs, which this page leaves out. Read the answer from its end.

- **`the input 11 of those tried`**: ten lists were fine, and the eleventh was not.
- **`from {"prices":[13,48,84]}`**: this is the eleventh list, as Testoor found it.
- **`after 10 shrink(s)`**: to **shrink** is to make smaller. Ten times, Testoor found a smaller list with the same problem.
- **`counterexample {"prices":[1,1,2]}`**: the smallest list that it found. A **counterexample** is an example that breaks a rule.
- **`unreached`**: you know this word from chapter 4. The program stopped before the claim, and a rule that cannot be checked counts as broken.

So the shop cannot give the average of 1, 1 and 2. Did you expect it?

## Why the program stops

Keep the counterexample: write it as an ordinary test, and let Haro run it alone.

```save many/found_narrated.haro
load "shop.haro"
load "../shop/narrated.haro"

Scenario("The prices 1, 1 and 2")
Then("their average is 1.33", Average([1, 1, 2]), 1.33)
```

```run
> haro many/found_narrated.haro
…
Line 30 Error (DECIMAL_INEXACT) : this quotient has no exact decimal -- round it, …
…
```

A quotient is the result of a division. The total is 4, and 4 divided by 3 is 1.3333, with a 3 that never ends. Haro does not want to give you a number that is a little false without telling you, so it stops and asks you to round it: how many decimals do you want?

Now take the three prices of this book, 4, 10 and 6. Their total is 20, and 20 divided by 3 does not end either. **Our shop stops on the prices that we have used since the first page!** The average had a test, the test was kept, its grade was `exemplified`, and none of us saw it, because the average of 4 and 6 is a whole number.

I like this mistake, because nobody was careless. An example was missing, and it was not one that you would think of.

## Repair, and try again

A price has two decimals. The folder `repaired` has the new `Average`, and it also answers for the day without a sale.

```file repaired/shop.haro 28-33
```

`Divide(a, b, 2)` divides and keeps two decimals. The same rule stands in the same folder, and this time we let the empty list in: `0..10`.

```run err
> testoor property repaired/average_property.haro --domain "prices list 0..10 of int 1..100" --tries 200
testoor property: average_property held on 200 inputs, seed 5: grade 3, generalised …
```

Two hundred lists, and the rule held for each one. The grade is `generalised`, number 3. `seed 5` is the seed of chapter 9: with the same seed, Testoor chooses the same lists, so you and I read the same result.

The counterexample must not be lost. Copy `many/found_narrated.haro` into the folder `repaired`, and run `testoor walk repaired --prose`: it is kept now, and it will watch this case for you after every change.

## Every input, inside a limit

Two hundred lists are many, but they are not all of them. When the limit is small, Testoor can try them all.

```run err
> testoor property repaired/average_property.haro --domain "prices list 0..3 of int 0..2"
testoor property: average_property held on 40 of 40 inputs, every value of the domain: grade 4, exhausted inside the bound …
```

There are 40 lists of at most three prices, each 0, 1 or 2. You can count them: 1 empty list, 3 of one price, 9 of two, 27 of three. The rule is true for all of them, and the grade is `exhausted`.

It may seem a small world, but it is a good place to look for mistakes: no price, one price, two equal prices. A list of three was enough to find ours.

A rule has its limits too. Imagine an `Average` that always gives 0. It is never above the largest, so our rule is satisfied, and yet the function is wrong. Keep your examples beside your rules: "the average of 4 and 6 is 5" would find it at once.

## What to remember

- A rule is a claim that stays true when the inputs change. You write it once, and Testoor chooses the inputs.
- When the rule breaks, Testoor gives you a small counterexample. Keep it as a test, beside the repaired program.
- `generalised` means many inputs, and `exhausted` means all of them inside the limit that you set.

## Try it yourself

Write a second rule, about `Total` and `Largest`. Which of the two can never be below the other? Say it first in your own words.

Then copy `repaired/average_property.haro` to `repaired/total_property.haro`, and change its last line. Here is mine:

```text
Then("the total is not below the largest", Total(vPrices) >= Largest(vPrices), true)
```

Run it with the prices `1..100`, in lists of `1..10`: it must hold. If Testoor does not understand the command, check the quotation marks around the description that follows `--domain`. Then run it with `-20..20`, so that price cuts are allowed.

It breaks, and the counterexample is `[-1,0]`: the total is -1, and the largest is 0. Who is wrong, the program or the rule? Use the method of chapter 5 before you read on. The program is right, since a price cut takes money away, and it is the rule that was too bold. It is true for prices, and only for prices.

You now know how to find a mistake in the program. The next chapter looks for the mistakes in the tests.
