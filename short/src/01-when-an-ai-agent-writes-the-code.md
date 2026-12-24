---
id: when-an-ai-agent-writes-the-code
number: 1
title: When an AI agent writes the code
says: "An agent can propose more changes than a person can read, so tests must say whether each change is good."
status: draft
---

An **AI agent** is a program that writes code when you ask it to, in ordinary words. You say "make the shop work when nothing was sold", and a moment later the code is there.

It is a great help, and it brings a new question: who checks the code? When a colleague writes ten changes in a week, you can read all ten and ask about the one that surprises you. An agent can write as many in an hour, and you cannot read them all with the same care.

In this chapter I give you three changes that an agent makes to our shop, and we run the same test on each. One is right. Two are wrong, and the test sees only one of them. Why it misses the other is the most useful thing that you will learn here.

## The first change is right

In the introduction, the shop stopped when nothing was sold. You ask the agent to repair it, and here is its new `Largest`, in the folder `change-1`.

```file change-1/shop.haro 11-22
```

It adds three lines at the top. `Len(vPrices)` counts the prices, and after `if`, the sign `=` asks a question: is that count equal to 0? If it is, the function gives 0 at once, and it no longer asks for a first price that is not there.

Is the repair good? Let's ask the test. The folder `change-1` also holds a copy of the test of the introduction, with the same four claims. Run it on the new program.

```run
> testoor walk change-1 --prose
KEPT        change-1/shop_narrated.haro  2 stops: 4 kept  …
…
exit 0
```

`KEPT` means that the test ran to its end and that all its claims were true. All four are kept, and the last number is 0.

## The second change hides a mistake

Now you ask the agent to rewrite `Total` so that it goes through the items by their number: item 1, item 2, and so on. The code comes back, short and tidy.

```file change-2/shop.haro 3-9
```

`for nItem = 2 to Len(vPrices)` repeats the next line for item number 2, number 3, and so on, up to the last. `vPrices[nItem]` is the price of that item.

Do you see the mistake? Take a moment before you read on.

```run
> testoor walk change-2 --prose --values
DIVERGED    change-2/shop_narrated.haro  2 stops: 3 kept, 1 diverged  …
    diverged  Three prices  …
        diverged  their total is 20
            expected: 20
            got:      16
…
exit 1
```

`DIVERGED` means that the test ran to its end, and that a claim got a result different from the one expected. With `--values`, Testoor also prints the two results: 20 was expected, and the program gave 16.

The difference is 4, and 4 is the first price. The function begins at item 2, so it never adds the first one, and every customer of the shop would pay too little.

A tired reader can miss that `2`. A test checks each claim again, in the same way, at every change.

## A wrong change, a silent test

Last, you ask for a receipt in words that a customer understands. Here is what the agent writes.

```file change-3/shop.haro 24-26
```

```run
> testoor walk change-3 --prose
KEPT        change-3/shop_narrated.haro  2 stops: 4 kept  …
…
exit 0
```

Four claims, all true. Is the change good?

No! Read the function again. `You pay` is followed by the *largest* price, and `Your largest item costs` is followed by the *total*: the two are exchanged. For prices of 4, 10 and 6, the customer reads "You pay 10", when the total is 20.

Why did the test not see it? Look at its four claims, in the introduction. Two are about `Total` and two are about `Largest`. None is about `Receipt`. The test never ran that function, so it could say nothing about it.

> A test speaks only for what it claims. Four true claims do not say that a program is right. They say that four things are true.

## Who does what

Here are the three changes, side by side.

::: figure s01-three-changes
The test confirms the first change, finds the mistake in the second, and is silent about the third.
:::

The drawing shows how to share the work between a program and a person.

**The tests check every change**, however many there are, because a run is short. **A person looks where the tests are silent**, and decides what they should claim.

For that, you must know where they are silent. This is where Testoor helps most: it shows you the functions that no test runs (chapter 7), it says how strong the evidence is for each one (chapter 10), and it puts mistakes into the program on purpose, to see whether your tests notice them (chapter 12).

This is how Softanza sees the programming of the coming years: agents write more and more of the code, programs check it, and a person decides. Of our three changes, you had to read only one, the receipt, and it was the one that no test could judge.

## What to remember

- An agent writes changes faster than a person can read them, so the tests must check each one.
- A claim that was true yesterday is checked again at every change, in the same way.
- A test speaks only for what it claims: look for the functions that no claim is about.

## Try it yourself

Take the receipt of the introduction, as it was before the agent changed it. On paper, write a claim about it: give `Receipt` the prices 4, 10 and 6, and write the exact line that it must give. Such a claim would have stopped you on the third change: the line is different, so you read it, and you see that its numbers are exchanged.

Keep your paper. In the next chapter you install Testoor and run your claim, and Testoor itself will tell you whether your line was exact.
