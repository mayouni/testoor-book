---
id: what-each-test-runs
number: 7
title: What each test runs
says: "A test passes through some of the functions; Testoor calls that path a tour, and shows you the functions that no tour visits."
status: draft
---

In chapter 1, a test kept its four claims while the receipt was wrong, because the receipt was outside its path. How could you have known? You ask Testoor to follow the tests, and it tells you which functions each of them ran, and which ones no test ran at all.

::: figure s07-tours
Three tests walk through the shop. Two of them go through `Total`. Nobody visits `Receipt`.
:::

## Three tests, all true

The shop of the folder `market` has three small tests, one for each of `Total`, `Largest` and `Average`. Here is the last one.

```file market/average_narrated.haro
```

```run
> testoor walk market --prose
KEPT        market/average_narrated.haro  1 stops: 1 kept  …
KEPT        market/largest_narrated.haro  1 stops: 1 kept  …
KEPT        market/total_narrated.haro  1 stops: 1 kept  …
owned 3 tours, run 3 …
  claims: 3 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

Everything is kept. If you stop reading here, you believe that the shop is tested.

## A copy that tells where it goes

To know where a test passes, Testoor makes a copy of the folder and adds one line at the start of each function. That line says "I was here" each time the function runs. Such a line is called a **probe**, as the small instrument that a doctor uses to see what is inside.

```run err
> testoor probe market --into market-probed --out probed.graph.json
testoor probe: market copied into market-probed, 4 file(s)
testoor probe: 4 file(s), 4 function(s) and method(s) probed; …
```

Your own files are not touched: the probes are in the new folder, `market-probed`, and you can delete it when you want. The command also writes the graph of the copy, in `probed.graph.json`.

Now run the tests of the copy, and give Testoor the graph.

```run
> testoor walk market-probed --graph probed.graph.json --ladder --prose
KEPT        market-probed/average_narrated.haro  1 stops: 1 kept  …
KEPT        market-probed/largest_narrated.haro  1 stops: 1 kept  …
KEPT        market-probed/total_narrated.haro  1 stops: 1 kept  …
owned 3 tours, run 3 …
  claims: 3 kept, 0 diverged, 0 unreached, 0 unjudged
  graph: 4 owned, 0 mentioned, 3 reached …
  ladder: 3 exemplified, 0 observed, 1 named, of 4 owned
…
exit 0
```

The claims are the same. Two lines are new.

`graph: 4 owned, … 3 reached`: the shop has four functions, and the tests ran three of them. `mentioned` counts the functions that a test names without running them: there is none here.

`ladder: 3 exemplified, … 1 named`: this is the same fact, said as a grade. A function is **exemplified** when a test ran it and kept its claims. It is only **named** when no test ran it: Testoor knows its name, and nothing more. Between the two, `observed` is for a function that ran only in a test that did not keep its claims. Chapter 10 shows all the grades.

One function is missing. Which one?

## The page that gives its name

Keep the record of the run in a file. `--json` asks for a text that programs read, and here the sign `>`, in the middle of the line, sends that text to the file `run.json`.

```run
> testoor walk market-probed --graph probed.graph.json --ladder --json > run.json
```

Then ask for the report.

```run
> testoor report run.json --graph probed.graph.json
# Evidence report: market-probed
…
## 2. What no tour ran
…
| function | file | line | called by | owed or capped |
|---|---|---:|---|---|
| Receipt | shop.haro | 24 | no function of the graph | owed |
…
## 4. The tours
…
| tour | state | kept | diverged | unreached | unjudged | functions run |
|---|---|---:|---:|---:|---:|---:|
| market-probed/average_narrated.haro | kept | 1 | 0 | 0 | 0 | 2 |
| market-probed/largest_narrated.haro | kept | 1 | 0 | 0 | 0 | 1 |
| market-probed/total_narrated.haro | kept | 1 | 0 | 0 | 0 | 1 |
…
```

There it is: `Receipt`, line 24 of the file `shop.haro`. **`owed`** means that a test is owed to it, and that you can write one. The other word of that column, `capped`, is for functions that Testoor cannot follow completely; the shop has none.

In the second table, look at the first line. The test of the average ran *two* functions, and it names only one. The other is `Total`, which `Average` calls. This is why Testoor speaks of a **tour**: a visitor who goes to the mosque also walks through the streets that lead to it, and a test also runs the functions that its own function needs.

## What a visit proves

`Average` was visited, its claim is true, and its grade is `exemplified`. Is it right? Let's ask it for the average of a day when nothing was sold.

```file visited/empty_narrated.haro
```

```run
> testoor walk visited --prose
BROKE       visited/empty_narrated.haro  1 stops: 0 kept, 1 unreached  …
    unreached  No price at all  …
        unreached  its average is 0
…
exit 1
```

The program stops! `Average` divides the total by the number of prices, and nobody can divide by zero. The first test ran every line of this function and saw nothing, because it tried two prices, 4 and 6, and never an empty list.

So a visit tells you that a function was tried, on the values that the test gave. For other values, you need other claims, and chapter 11 shows how to try hundreds of them at once.

Many teams reduce this knowledge to one number: "75% of our code is tested". Here it is exact, three functions of four, and see how little it helps you! The name of the fourth function is what you need, and Testoor gives you the name.

## What to remember

- A tour is the path of a test through the functions of a program, including those that it does not name.
- The report lists by name the functions that no tour ran: begin your next tests there.
- A function that was visited was tried on the values that the test gave, and on those only.

## Try it yourself

`Receipt` is owed a test. Write it, in a file `market/receipt_narrated.haro`, on the model of `average_narrated.haro`. You already know its claim: it is the one of your paper, in chapter 1.

Then make a new copy, and run its tests:

```text
testoor probe market --into market-probed-2 --out probed-2.graph.json
testoor walk market-probed-2 --graph probed-2.graph.json --ladder --prose
```

You should read `4 exemplified` and `0 named`. If you still read `1 named`, check the end of your file's name: it must be `_narrated.haro`.

There is also a mistake left in the shop, and it is yours: the average of no price. Before you correct it, decide what the shop should say on a day without a sale. No program can decide that for you.

Your functions are visited. In the next chapter one of them changes, and we choose the tests to run again.
