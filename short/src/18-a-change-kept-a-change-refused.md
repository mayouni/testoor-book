---
id: a-change-kept-a-change-refused
number: 18
title: A change kept, a change refused
says: "The rules can accept a change that breaks the shop. So the gate also runs the tests that the change concerns, and keeps the change only when they are true."
status: draft
---

The owner may change the discount, and wants 30 per cent for one big week. Every rule accepts it: 30 is a number, and the author is trusted. But the shop buys its goods for 75 per cent of the price at which it sells them. With 30 per cent less, it loses money on each sale to a good customer, and no rule says so. Something else knows it: a test. In this chapter the gate asks the rules, then the tests.

## The program and its tests

You should be in the folder `gate`. If you open a new window, go back to it.

```run
> cd gate
```

The program of the shop reads its values in the rules, with one small function for each value.

```file gate/shop/shop.haro 4-6
```

`NumberAfter` finds the number that is written after a word in the rules. It is in the file `reader.haro`, beside this one. Two other functions use the discount.

```file gate/shop/shop.haro 28-36
```

An order of 20 gives 18 to pay. The shop bought these goods for 15, so it gains 3. And here is the test.

```file gate/shop/discount_narrated.haro
```

The second claim is the one that knows what the owner forgot. In Haro, `>=` means "is not smaller than". The folder `shop` has two more files of tests: one about the delivery, and one about the words.

## Which function reads which value

The gate will run only the tests that the change concerns, as in chapter 8. There, you gave Testoor a function that had changed. Here a value has changed, so Testoor must know which function reads it. You tell it in a short file.

```file gate/points.json
```

`PERCENT` is read by the function `Percent`, and so on. `tier` is a number that you give to say how much a mistake would cost: 3 when it moves money, 2 when a customer reads it, 1 when only the team sees it. We use it in the next chapter.

The rest is in the graph, and you know the command.

```run err
> testoor graph shop/shop.haro --out graph.json
testoor graph: 12 nodes, 13 edges, complete
```

## Fifteen per cent

The command is long, but you know each of its parts: the court, the rules, the change, the folder of the tests, the graph, and the file that you have just read. Type it on one line. For the next ones, press the arrow that goes up: your window gives you the last command back, and you change one word.

```run
> testoor gate court/rules_court.haro shop.rules changes/discount-15-owner.rfn --tours shop --graph graph.json --points points.json
testoor gate: good_customer.PERCENT 10 -> 15, proposed by owner [trusted]
  rules     admitted by court/rules_court.haro: …
  cascade   PERCENT is read by Percent; the change reaches Percent, ToPay, AtHome, Gain
  tours     2 of 3 concern it: discount_narrated.haro, home_narrated.haro; left out: words_narrated.haro
  evidence  3 kept, 0 diverged, 0 unreached, 0 unjudged  …
  policy    …
KEPT        shop.rules.refined; its inverse in shop.rules.revert.rfn; its evidence in shop.rules.evidence.json
exit 0
```

Read it as a conversation.

- **`rules`**: the court is asked first. It accepts.
- **`cascade`**: what does the change touch? `Percent` reads the value, `ToPay` calls `Percent`, and two more functions call `ToPay`. One number, four functions.
- **`tours`**: two files of tests of the three run one of these functions. The third is about the words, and it can wait.
- **`evidence`**: the gate runs the two files. Three claims, all true.
- **`KEPT`**: the change is kept, with its way back and its evidence.

::: figure s18-stages
The gate asks two questions. The rules answer the first one, and the tests answer the second.
:::

On which rules did the tests run? On the new ones. The court wrote them in `shop.rules.refined`, and the program read that file. The tests saw the shop as it *would be* with 15 per cent, and your own file still says 10.

How does the program know which file to read? During a gate, Testoor writes the place of the new rules in a variable of the system named `TESTOOR_SUBJECT`. The program looks there first.

```file gate/shop/reader.haro 5-11
```

When you put a gate on your own program, give it these few lines. Without them, the tests would run on the old rules, and find every change good.

## Thirty per cent

Now the big week.

```run
> testoor gate court/rules_court.haro shop.rules changes/discount-30-owner.rfn --tours shop --graph graph.json --points points.json
testoor gate: good_customer.PERCENT 10 -> 30, proposed by owner [trusted]
  rules     admitted by court/rules_court.haro: …
…
  evidence  2 kept, 1 diverged, 0 unreached, 0 unjudged  …
      diverged  discount_narrated.haro: A good customer buys for 20: the shop does not lose money
…
REFUSED     at the stage of evidence: a claim's result was different; what the court wrote for it is removed, …
exit 1
```

The rules say yes, and the tests say no. The gate gives the reason in the words of the test: *the shop does not lose money*. The customer would pay 14 for goods that the shop bought for 15.

The owner is trusted, and was refused. The gate did not doubt the right to decide. It found that this decision goes against another one, that the same shop had written as a claim.

> The rules say who may change a value. The tests say what the change would do.

Look at the folder. The new rules with 30 per cent are removed, and `shop.rules.refined` still says 15, from the change that was kept. A refused change leaves nothing behind it.

## The evidence stays

Three months later, somebody asks why the discount is 15 per cent, and whether it was tested. The answer is in the file `shop.rules.evidence.json`, which the gate wrote. It holds the change, its author, the tests that ran, and each claim with its verdict. You do not have to read it. Give it to Testoor.

```run
> testoor gate --again shop.rules.evidence.json
testoor gate: good_customer.PERCENT 10 -> 15, proposed by owner [trusted]
…
THE SAME    3 claim(s), each in the state that shop.rules.evidence.json holds, …
exit 0
```

Testoor made the same run again and compared. `THE SAME`: the three claims are still true. If the program had changed since that day and one of them were false, you would read `DIFFERS`, with its name.

Keep a copy of this file with each change that you accept, in your repository for example, and a copy of the way back with it. The next change that you make from the same `shop.rules` takes their place.

## Go back

The way back passes the same gate. Give it the rules that were kept, and the change that undoes them.

```run
> testoor gate court/rules_court.haro shop.rules.refined shop.rules.revert.rfn --tours shop --graph graph.json --points points.json
testoor gate: good_customer.PERCENT 15 -> 10, proposed by owner [trusted]
…
KEPT        shop.rules.refined.refined; …
exit 0
```

The new file, `shop.rules.refined.refined`, is the same as your first `shop.rules`, down to the last character. The name has grown because you started from the file that was kept, and not from `shop.rules`.

## What to remember

- The gate asks the rules first, then the tests that the change concerns, on the values as they would be.
- It keeps a change when the claims are true. If not, it refuses it, names the false claim, and removes what was written.
- A kept change has its evidence in a file, and `--again` makes the same run on another day.

## Try it yourself

The owner still wants a big week. What is the largest discount that the gate will keep? Find it on paper: the goods of an order of 20 cost 15 to the shop. Then copy `changes/discount-30-owner.rfn` to a new file, write your number in `TO`, and ask the gate. Ask again with one more.

The gate keeps 25, where the shop gains exactly nothing, and refuses 26. If it refused 25, read the claim again: it says that the shop *does not lose money*. Is this what the owner wants to say? If the shop must gain something, the claim must say it, and only the owner can decide how much.

Twice, the change came from the owner. In the next chapter it comes from an agent, and the gate asks for more.
