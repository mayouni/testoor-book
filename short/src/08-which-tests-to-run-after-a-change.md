---
id: which-tests-to-run-after-a-change
number: 8
title: Which tests to run after a change
says: "Testoor picks the tests that the change can reach; the others can wait, and when it cannot be sure, it picks them all."
status: draft
---

The shop has a handful of tests, so you run them all, every time, and you are right. The tests of a large program can take an hour. Then people run them at night, or once a week, and a mistake lives until then. Testoor can choose, after a change, the tests that this change can reach. I show you how it chooses, when it refuses to choose, and why I made it so.

::: figure s08-impact
`Total` changed. These arrows follow the change, against the direction of the calls: to `Average`, to `Receipt`, and to three tests of four.
:::

## Four tests

If you did the last exercise, your folder `market` has a test of the receipt. If not, save it now.

```save market/receipt_narrated.haro
load "shop.haro"
load "../shop/narrated.haro"

Scenario("The receipt of three prices")
Then("it gives the total, then the largest", Receipt([4, 10, 6]), "total 20, largest 10")
```

And draw the graph, as in chapter 6.

```run err
> testoor graph market/shop.haro --out shop.graph.json
testoor graph: 4 nodes, 3 edges, complete
```

## Total has changed

You changed `Total`. Which tests must run? Answer first, with your finger on the drawing of chapter 6, and only then ask Testoor.

```run
> testoor impact shop.graph.json --changed Total --tours market --list
average_narrated.haro
receipt_narrated.haro
total_narrated.haro
```

**`impact`** means: what does this change touch? You give it the graph, the function that changed, and the folder of the tests, and `--list` asks for the names only.

Three tests of four. The test of `Total` is there, of course, but the two others never name `Total`: Testoor found them by reading the arrows backward, from `Total` to `Average` and to `Receipt`, then to the tests that use those.

And the test of `Largest` can wait. Nothing that it runs has changed, so it would give today the result that it gave yesterday.

## Largest has changed

```run
> testoor impact shop.graph.json --changed Largest --tours market --list
largest_narrated.haro
receipt_narrated.haro
```

Two tests, and two others can wait: half of the work, for the same knowledge.

On four tests, you save nothing that you can feel, but on four thousand, this is the difference between asking your tests after each change and asking them once a night. And when an agent makes a change every minute, a test that runs at night comes too late.

## When Testoor cannot be sure

Now the shop gets a function that answers questions. It is in the folder `ask`.

```file ask/shop.haro 32-34
```

You give `Ask` the *name* of a function, as a text, in `tQuestion`. The word `call` then runs the function that has this name, with the prices. `Ask("Largest", …)` calls `Largest`, and `Ask("Total", …)` calls `Total`. Which arrow do you draw from `Ask`? You cannot say, because it depends on the text that somebody will give, one day, while the program runs.

Testoor cannot know either, and it says so.

```run err
> testoor graph ask/shop.haro --out ask.graph.json
testoor graph: 5 nodes, 3 edges, not complete: … Ask …
```

**`not complete`**: one function calls by a name that is known only when the program runs, and Testoor gives you its name, `Ask`. See what follows for the choice of the tests.

```run
> testoor impact ask.graph.json --changed Largest --tours ask --list
ask_narrated.haro
total_narrated.haro
```

Both tests of the folder are chosen, even the test of `Total`, which has nothing to do with `Largest`. Testoor sees an arrow that it cannot draw, so it leaves nothing out.

I made this choice on purpose. When a tool forgets one test, it is your customers who discover the mistake, while a tool that runs ten tests too many costs you a minute. Between the two, I do not hesitate.

> A test left out by mistake costs more than ten tests run for nothing. When Testoor is not sure, it chooses them all.

## In your own work

You will not type the names of the functions yourself. If your program is in a repository, a store that keeps every version of your files, a command gives the list of the lines that you changed, and `testoor impact` reads it with `--diff`.

For a program in Python or in Rust, Testoor goes further: it chooses by what each test really ran in its last run. Chapter 14 shows it on pytest tests.

Whatever the choice, run all the tests from time to time: once a day, or before you deliver. The choice saves your minutes between two complete runs, and the complete runs stay.

## What to remember

- After a change, `testoor impact` lists the tests that the change can reach, by reading the graph backward.
- When the graph is not complete, Testoor chooses every test: it never leaves one out in silence.
- Run the chosen tests at each change, and all the tests before you deliver.

## Try it yourself

`Receipt` changes. On paper, write the list of the tests to run, then ask Testoor. You should read one name only, `receipt_narrated.haro`. If your paper also has the test of `Total` or of `Largest`, you followed the arrows forward: a change goes backward, to the functions that call `Receipt`, and there are none.

Then the question that matters. Move the file `market/receipt_narrated.haro` to another folder and ask again. The list is empty. Does it mean that the change is safe? Think of chapter 7 before you decide. An empty list says that no test can judge this change, so it asks you to write one. Then put `receipt_narrated.haro` back in its place.

You now know what a run shows you, claim by claim and function by function. Part III takes up what the average taught us in chapter 7: a test can be kept, and the program can still be wrong. It shows how to measure the trust that a test deserves.
