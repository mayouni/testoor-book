---
id: would-your-tests-notice
number: 12
title: Would your tests notice a mistake?
says: "Testoor puts mistakes into a copy of the program, one at a time, and tells you which ones no test noticed."
status: draft
---

A smoke detector on the ceiling is silent for years. Does it work, or is its battery dead? You hold a little smoke under it, and you know. In this chapter we do the same with tests: we put a mistake into the program on purpose, and we listen.

::: figure s12-mutants
Testoor changes one result at a time in a copy of the program, and runs the tests. Each answer tells you something different.
:::

## Tests that look good

You asked an AI agent for tests of the repaired shop. It gave you this file, in the folder `weak`.

```file weak/shop_narrated.haro
```

```run
> testoor walk weak --prose
KEPT        weak/shop_narrated.haro  1 stops: 3 kept  …
…
exit 0
```

Three claims, three functions, and all is kept. `IsNumber` asks whether a value is a number. Read the three claims again, slowly. Would you accept this file?

## Put mistakes on purpose

First the two commands that you know: the copy that tells where it goes, and the record of its run.

```run err
> testoor probe weak --into weak-probed --out weak.graph.json
…
```

```run
> testoor walk weak-probed --graph weak.graph.json --ladder --json > weak.json
```

Then Testoor chooses where to put the mistakes. It takes the functions that your tests ran, and each place where they give their result, the word `return`.

```run err
> testoor mutants weak.json --graph weak.graph.json --root weak-probed --into weak-probed --out weak.plan.json
testoor mutants: 3 function(s) the tours ran …; 5 mutant(s) in 3 function(s), …
```

A **mutant** is the program with one mistake in it. The word comes from biology, where a mutation is a small change in a living being. Here there are five. The copy holds them all, and Testoor switches on one at a time. Your own shop is as you left it.

Now run the tests against each mutant.

```run err
> testoor mutate weak.plan.json --out weak.mutation.json
…
testoor mutate: mutant 1/5 Total line 8: killed by weak-probed/shop_narrated.haro …
testoor mutate: mutant 2/5 Largest line 13: unreached …
testoor mutate: mutant 3/5 Largest line 21: survived …
testoor mutate: mutant 4/5 Average line 30: unreached …
testoor mutate: mutant 5/5 Average line 32: survived …
testoor mutate: 5 mutant(s): 1 killed, 2 survived, 0 inert, 2 unreached, 0 unjudged; 1 of 1 tour(s) steady
```

Five mistakes, and the tests noticed one!

## Read the three answers

**`killed`**: a test diverged or stopped, so it noticed the mistake. This is what you want. `Total` gave a wrong result, and the claim "their total is 20" saw it at once.

**`survived`**: the tests ran the wrong line and stayed kept. Look at `Largest`, line 21. For a number, Testoor gives 1 minus the result, so 10 becomes -9. The claim says only that the largest *is a number*, and -9 is a number too. The claim is there, but it asks for too little.

**`unreached`**: no test ran that line. In chapter 4 the word was about a claim, and here it is about a line of the program. Line 13 is the answer of `Largest` when nothing was sold, and line 30 is the one of `Average`. The three claims all use the same list of three prices, so the day without a sale has no claim.

The last line of the run has two other words. `inert` counts the mistakes that changed nothing, and `steady` says that your test gives the same answer twice, as in chapter 9.

You see how the two last answers ask for two different repairs:

| The answer | What is missing | What you do |
|---|---|---|
| `survived` | a claim that is precise enough | write the exact result, or a rule |
| `unreached` | a situation | add a scenario |

Remember the grades. All three functions are `exemplified` here, because a test ran them and was kept. The grade says what was tried, and the mutants say whether the test notices a wrong result.

## Repair the tests

Two claims become exact, and one scenario is added.

```save weak/shop_narrated.haro
load "shop.haro"
load "../shop/narrated.haro"

Scenario("Three prices")
Then("their total is 20", Total([4, 10, 6]), 20)
Then("their largest is 10", Largest([4, 10, 6]), 10)
Then("their average is 6.67", Average([4, 10, 6]), 6.67)

Scenario("No price at all")
Then("its largest is 0", Largest([]), 0)
Then("its average is 0", Average([]), 0)
```

Run the same four commands, with a new copy.

```run err
> testoor probe weak --into weak-probed-2 --out weak-2.graph.json
…
```

```run
> testoor walk weak-probed-2 --graph weak-2.graph.json --ladder --json > weak-2.json
```

```run err
> testoor mutants weak-2.json --graph weak-2.graph.json --root weak-probed-2 --into weak-probed-2 --out weak-2.plan.json
…
```

```run err
> testoor mutate weak-2.plan.json --out weak-2.mutation.json
…
testoor mutate: 5 mutant(s): 5 killed, 0 survived, 0 inert, 0 unreached, 0 unjudged; 1 of 1 tour(s) steady
```

Five mistakes, and five noticed. The new tests are only two claims longer than the old ones.

## When an agent writes the tests

This matters more each day, because agents now write tests as well as programs. An agent that is asked for tests gives you tests that are kept, and it is easy to be kept when you claim little. Before you read them all, ask Testoor to put mistakes into the program. The ones that survive show you which claims to read first.

You can even give the result to the agent: "two mutants survived, in `Largest` line 21 and `Average` line 32: write the claims that kill them". It is a clear request, and you can check the answer.

> To trust a test, see it notice a mistake.

## What to remember

- A mutant is your program with one mistake in it. A good test notices it.
- `survived` asks for a more precise claim, and `unreached` asks for a new situation.
- This work takes time on a large program. Do it on the functions where a mistake costs the most.

## Try it yourself

`Receipt` is not in the list of the mutants, because no test of this folder runs it. Add a scenario to `weak/shop_narrated.haro` with one claim about the receipt of 4, 10 and 6. Before you run anything, write down the number of mutants that you expect.

Then run the four commands with a new copy, `weak-probed-3`, and with new names for the three files: `weak-3.graph.json`, `weak-3.json` and `weak-3.plan.json`. You should read `6 mutant(s): 6 killed`. If you read `5 mutant(s)`, one of the commands still has an old name. If one of them survived, your claim about the receipt asks for too little: give the whole line that the customer must read.

You began this part with a test that is kept. You now know whether it gives the same answer twice, how strong its evidence is, on how many inputs, and whether it notices a mistake. Until here the program was mine, and it was small. In Part IV, the program is yours.
