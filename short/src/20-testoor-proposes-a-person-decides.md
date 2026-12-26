---
id: testoor-proposes-a-person-decides
number: 20
title: Testoor proposes, a person decides
says: "After a no, Testoor lists the functions to read first. For a function without a test, it writes a draft and leaves the claim to you."
status: draft
---

A gate that only says no is tiring. After the no, somebody must find what is wrong, and that takes more time than the run. Testoor can prepare this work: it says where to look, and it begins the test that is missing. Then it stops, at a precise place, and in this chapter you will see why it stops there. We even find a real mistake in the shop.

::: figure s20-share
Testoor prepares, from what it has seen in the runs. The two decisions stay with a person.
:::

## Where to look first

Take the 30 per cent again. To say where to look, Testoor must know what each test really ran, so make the copy that notes it, as in chapter 7.

```run
> cd gate
```

```run err
> testoor probe shop --into shop-probed --out probed.json
…
testoor probe: 5 file(s), 12 function(s) and method(s) probed; the record holds 12 node(s), complete
```

Now the gate, on this copy. At the end of the command, `--logbook` keeps the record of the run in a file.

```run
> testoor gate court/rules_court.haro shop.rules changes/discount-30-owner.rfn --tours shop-probed --graph probed.json --points points.json --logbook run.json
…
      diverged  discount_narrated.haro: A good customer buys for 20: the shop does not lose money
…
REFUSED     at the stage of evidence: a claim's result was different; …
exit 1
```

And ask Testoor to **`explain`** this record.

```run err
> testoor explain run.json --graph probed.json --root shop-probed
…"proposes":"only: nothing here changes a verdict; …"suspects":[{"id":"Gain",…"line":34,…"promise":"What the shop gains: it bought these goods for 75 per cent of their price.",…{"id":"ToPay",…"line":29,…"promise":"What a good customer pays: the total, less the discount.",…
testoor explain: 1 red tour(s), 1 red claim(s), 2 suspect(s) named; proposals only, no verdict changed
```

The long line is made for a program or an agent, and I cut it for you. It names two **suspects**, the functions that the test names and that really ran. For each one it gives the line in the file, and its promise, the note that is written above it. `Gain` comes first, because no other function calls it: if it is wrong, only this claim can tell you.

Read the two functions, on lines 34 and 29. `Gain` does what it promises, and so does `ToPay`. The program is right! What is wrong is the change: 30 per cent is too much for this shop.

Testoor could not tell you that, and it does not pretend to. It says *begin here*, and a person who reads two short functions finds the rest. In a program of four thousand functions, you save a lot of time when you know which two to read first.

## A function without a test

Now the opposite case, where the tests are silent. Which functions does no test run? Chapter 16 gave you the page that answers.

```run
> testoor walk shop-probed --graph probed.json --ladder --json > walk.json
```

```run
> testoor report walk.json --graph probed.json
…
## 2. What no tour ran
…
| Points | shop.haro | 44 | no function of the graph | owed |
…
```

One function: `Points`. Read it.

```file gate/shop/shop.haro 43-46
```

A customer collects points, one for each unit of money that is paid. Ask Testoor for a **draft** of its test.

```run err
> testoor draft probed.json --node Points --root shop --load shop.haro --out shop/points_draft.haro
testoor draft: six lines for Points (shop.haro:44), written to shop/points_draft.haro; the claim is the person's to write
```

```file gate/shop/points_draft.haro
```

Testoor has loaded the program, opened a step, and copied the promise of the function. It calls the function, and it tells you that one parameter is missing: the prices, that you must choose. When you give them, the draft prints the answer. The last line is empty of any claim, and it says so: *the claim is the person's*.

## Why it stops there

Testoor could go further. It could call `Points` with the prices 4, 10 and 6, see that the answer is 20, and write for you: "the points are 20". The test would pass. You would have one more test, and a better number on the page.

Do not accept such a test. It says that the program does what the program does.

Write the claim yourself, from the promise and not from the program. The customer buys for 20, has 10 per cent less, and pays 18. One point for each unit *paid*: that makes 18. I write the test in the form that you know, with `Scenario` and `Then`, in a new file. You can delete the draft.

```save gate/shop/points_narrated.haro
load "shop.haro"
load "../../shop/narrated.haro"

Scenario("The points of a good customer who buys for 20")
Then("one point for each unit paid", Points([4, 10, 6]), 18)
```

```run
> testoor walk shop --suffix points_narrated.haro --prose --values
DIVERGED    shop/points_narrated.haro  1 stops: 0 kept, 1 diverged  …
…
            expected: 18
            got:      20
…
exit 1
```

A real mistake. The function counts the points on the total before the discount, and gives 20 points to a customer who paid 18. It was there all the time, in a function about which no test made a claim. The test that a tool would have written from the program, "the points are 20", would have protected this mistake for years.

You know this rule from chapter 5. Here, a tool would have broken it for you.

> A claim must come from what you want, never from what the program does.

Who is right, the program or the claim? You know the question from chapter 5. Perhaps the owner likes to be generous, and prefers 20. Then the promise above the function must change, and the claim with it. Only the owner can say.

## Who does what

You have now met the whole idea of this book, so let me put it in one table.

| The work | Who does it |
|---|---|
| Write the code, propose a change, write a first test | a person or an agent |
| Run the tests, count, compare, keep the record | Testoor |
| Choose the tests, show what no test ran, say where to look | Testoor |
| Keep or refuse a change, by the rules that the team wrote | the gate |
| Say what the program must do, and what is worth a test | a person |
| Accept what no rule and no test can judge | a person |

The agent is fast, and Testoor is exact. The last two lines need somebody who knows the shop and its customers, and who can answer for the decision.

## What to remember

- `testoor explain` names the functions to read first after a false claim. It does not name the cause.
- `testoor draft` prepares the test of a function, and leaves the claim to you.
- Write the expected result from the promise, not from what the program prints.

## Try it yourself

The owner has decided: one point for each unit that is really paid. Correct `Points` in `shop/shop.haro`. One word is enough, and the function that you need is in the same file. Then run all the tests of the shop with `testoor walk shop --prose`. You must read `6 kept, 0 diverged`.

A second step. Draw the graph again with `testoor graph shop/shop.haro --out graph.json`, and give the gate the 15 per cent of the owner. Before you read the answer, write down two things: the name that will join the line `cascade`, and what the gate will say of your new claim.

`Points` joins the list, and the gate refuses: your claim expects 18, and with 15 per cent the customer pays 17. The discount is good. It is your claim that is too narrow, because it was written for 10 per cent. Keep its words, and change the result that it expects:

```text
Then("one point for each unit paid", Points([4, 10, 6]), ToPay([4, 10, 6]))
```

The gate now keeps the 15 per cent. This is not a number compared with itself, as in chapter 19. The claim compares two functions, as the promise asks, and it would have found the mistake of this chapter.

You can now let agents work on your program, and know what each change did. The last chapter takes you to four places where the same idea serves: a sound, a small language, several versions of one function, and this book.
