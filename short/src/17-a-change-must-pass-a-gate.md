---
id: a-change-must-pass-a-gate
number: 17
title: A change must pass a gate
says: "A change can be written down with its author and its reason. A program then checks it against the rules, keeps it or refuses it, and writes the way back."
status: draft
---

The shop gives 10 per cent less to its good customers. Somebody wants 15. It is one number to change in one file, it takes three seconds, and it changes what every good customer pays. Who may do it? Why was it done? How do you go back? In this chapter, the change itself says who and why, and a program checks it. When the program accepts the change, it also writes how to go back.

This part uses Haro, and the two programs of chapter 2.

## The rules of the shop

Some values are decided by people, and change more often than the program does. So the shop keeps them outside its program, in a file of their own. Open the folder of this part.

```run
> cd gate
```

```file gate/shop.rules
```

You can read it without me. `DEFINE` begins a rule and gives it a name: `good_customer` is a discount of 10 per cent, and `home` is a delivery that costs 3, takes 2 days, and says one sentence to the customer. Each rule ends with its `RATIONALE`, the reason why it exists.

This file is written in a very small language, made for this shop, that knows two words: `DISCOUNT` and `DELIVERY`.

Haro is a language in which you can make such languages. You describe one in a page, and Haro writes the program that checks it. Haro calls that program a **court**, because it hears a request and answers with a decision and a reason. The court of the shop is in the folder `court`, ready to use.

## Who may change what

The page that describes the language says one thing more, and it is the one that we need.

```file gate/court/shop_rules.haro 26-37
```

`POINTS` lists the values that may change: the percentage of a discount, the price of a delivery, and its message. A `knob` is a number that you turn up or down, and a `field` is a text.

`FLOOR` says, for each value, the lowest level of trust that may change it. We need two levels here:

- `trusted` is a person to whom the shop gives this right, here the owner;
- `llm` is an AI model, the part of an agent that writes the text. The three letters stand for *large language model*.

So an agent may propose new words for the customer, and it may not touch a price. The shop decided this once, in writing, before anybody asked for a change.

## A change, written down

Here is the request for 15 per cent, as an agent writes it.

```file gate/changes/discount-15-agent.rfn
```

| The line | It says |
|---|---|
| `DEFINE REFINE` | a change begins here, with the name that its author gives it |
| `TARGET` | which value: the `PERCENT` of `good_customer` |
| `KIND` | what the value is: a `knob`, for a number, or a `field`, for a text |
| `FROM` and `TO` | the old value, and the new one |
| `AUTHOR` | who proposes the change |
| `POSTURE` | the level of trust of this proposal, here `llm` |
| `REASON` | why the author wants it |
| `RATIONALE` | why the author thinks that it is allowed |

A change written in this way is called a **refinement**. The word is on the cover of this book: in *Refinement-Oriented Programming*, the way of working that Softanza proposes, a program does not change by a silent edit. It changes by refinements, and each one passes a gate.

::: figure s17-gate
A refinement arrives with its author and its reason. The gate keeps it and writes the way back, or refuses it and says why.
:::

## The agent asks

Give the request to the court. `refine` means: judge this refinement of these rules.

```run
> haro court/rules_court.haro refine shop.rules changes/discount-15-agent.rfn
rules (line 1): trust: posture :llm below the required floor :trusted for 'good_customer.PERCENT' …
…"todo": "an actor of posture :trusted or above may propose the same change; …
```

Refused. The first line is for you: this proposal comes from an AI model, `llm`, and the floor of this value is `trusted`. The second line is long and it is for programs, so I show you only its last part, `todo`, which says what to do next: *an actor of posture trusted may propose the same change*. An agent can read this line, and bring the request to the right person.

The owner did not have to be there to say no. The program gives the same answer, with its reason, at any hour.

## The owner asks

The owner of the shop likes the idea, and proposes it. Two lines are different, the one that names the author and the last one.

```file gate/changes/discount-15-owner.rfn 4-6
```

```run
> haro court/rules_court.haro refine shop.rules changes/discount-15-owner.rfn
admitted: good_customer.PERCENT 10 -> 15 [trusted] (structural + constraint + derivation + governance + trust passed); inverse in shop.rules.revert.rfn
```

**`admitted`** means accepted. Then the court names its five checks. In plain words:

1. `structural`: the rules of the shop are written correctly;
2. `constraint`: this value exists, it was really 10, and 15 is a number;
3. `derivation`: with 15 in its place, the rules are still correct;
4. `governance`: the change has an author and a reason;
5. `trust`: its author may change this value.

Your file `shop.rules` still says 10. The court never touches it: it writes the new rules beside it, in `shop.rules.refined`. To use them, you put this file in the place of the old one.

## The way back is already written

Read the end of the answer again: `inverse in shop.rules.revert.rfn`. The court has also written the change that undoes this one.

```file gate/shop.rules.revert.rfn 1-6
```

From 15 back to 10. It is a refinement like the others, and the same court judges it.

```run
> haro court/rules_court.haro refine shop.rules.refined shop.rules.revert.rfn
admitted: good_customer.PERCENT 15 -> 10 [trusted] …
```

Think of the last time that a change went wrong, on a Friday evening. Somebody had to remember the old value. Here the way back is on the disk, because it was written in the same second as the change.

> A change is easier to accept when you can already undo it.

## Words are another matter

The agent has a second idea: a warmer sentence for the customer.

```run
> haro court/rules_court.haro refine shop.rules changes/words-agent.rfn
admitted: home.MESSAGE Your order arrives in 2 days -> Your order is on its way to you [llm] …
```

Accepted, with the same author and the same level of trust. The floor of a message is `llm`: here the agent may propose. The court does not judge agents in general. It judges one change, to one value, and each value has its own floor.

Did you read the new sentence? It is warmer. It has also lost something that the customer wants to know. The court cannot see it, since all its rules are respected. Keep it in mind until chapter 19.

## What this gate is for

It watches over the values that people decide: a percentage, a price, a limit, a sentence. For a change in the code itself, use the command of chapter 15. The two work together: one is for the program, the other for the values that you give it.

And do not put all your values behind a gate. Take those where you would ask *who changed this?* on a bad day.

## What to remember

- A refinement is a change written down: which value, from what to what, by whom, and why.
- Each value has a floor, the lowest level of trust that may change it. The court refuses a proposal below it, and says what to do next.
- The change that undoes it is written at the same time.

## Try it yourself

The agent wants a cheaper delivery: 2 in place of 3. Copy `changes/discount-15-agent.rfn` to `changes/delivery-2-agent.rfn`, and write the new request yourself. The value is `home.PRICE`. Before you give it to the court, say what the court will answer.

It must refuse, with the word `trust`. If you read `constraint`, look at `FROM`, which must be the price of today, 3, and at the name of the value. Now make a second copy, for the owner, with `AUTHOR "owner"` and `POSTURE trusted`. This one must be `admitted`.

You typed the word `trusted` yourself, and the court believed you. An agent could type it too! Chapter 19 closes this door. But first, another question: the owner may choose 15 per cent. May the owner choose 30?
