---
id: haro-every-change-a-refinement
part: 1
number: 3
title: Haro, the language in which every change is a refinement
subject: Haro
says: "In Haro, a refinement is a text of six lines, printed whole in this chapter, that names the value, its old and new amounts, who proposes it and why; Haro checks it in several stages, one of which asks who may propose it, and keeps it or refuses it; when an AI agent proposes to raise an account's ceiling and the rule written for that value does not let an AI agent change it, Haro refuses the change and says which rule it breaks, as Part X shows."
stage:
  built: "a refinement is a sentence of Haro's language of refinements, checked by its own court; the gate refuses a proposal below a point's floor and says why, what to do next and which rule it applies; a point whose floor allows an AI model accepts its proposal; every run of this chapter"
  designed: "every named thing of a Haro program a point by the language, and refinements given to Haro as a second kind of source (Haro's tenth principle)"
  next: "the same gate on the points of a Haro program, with the program's tests as one of its stages"
status: draft
---

This chapter is about Haro, Softanza's programming language, and the rule that makes it the home of Refinement-Oriented Programming: every change is a refinement. I show the gate of the last chapter refusing a change that an AI agent proposed, and I read its refusal line by line. I show the same agent's proposal accepted on another value. And I show that a refinement is itself a sentence of a language, which Haro checks like any other.

## What is usually done

In most programs, who may change a value is decided by who may edit the place where it is kept: a file, a table of a database, a screen of settings. A person receives an account, and the account receives permissions, such as reading a file or editing it. Programmers call this access control.

An AI agent that works for a person usually works with that person's account, and so with that person's permissions. What the person may change, the agent may change.

When a change is refused, the program usually says that the person lacks a permission, in a message written for the person who set the permissions, not for the one who asked.

## The principle of this chapter

**In Haro, a refinement is a text of six lines, printed whole in this chapter, that names the value, its old and new amounts, who proposes it and why; Haro checks it in several stages, one of which asks who may propose it, and keeps it or refuses it; when an AI agent proposes to raise an account's ceiling and the rule written for that value does not let an AI agent change it, Haro refuses the change and says which rule it breaks, as Part X shows.**

Haro's own principles say it in two sentences: "Every named thing is a refinement point by the language", and "A refinement is a sentence of Haro". The rest of this chapter shows what the second sentence means today.

## An AI agent's proposal

Aicha is Softanza's AI agent. Here is a refinement that it proposes: the same change of the ceiling of the account `main` as in chapter 2, from 5,000,000 to 9,000,000.

```file ledger/ceiling_llm.rfn 3-8
```

Only two lines differ from the refinement of chapter 2. `AUTHOR` is `aicha`. And `POSTURE` is `llm`: the proposal was composed by an AI model, the lowest of Haro's four levels of trust. Remember the floor of a ceiling, from chapter 2: `external`.

## Refused, with its reason

Give the proposal to the court.

::: plate The same change, proposed by an AI agent, refused
```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/ceiling_llm.rfn
ledger (line 3): trust: posture :llm below the required floor :external for 'main.CEILING' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", "message": …
```
In words: the court refuses the proposal at the trust stage, because its posture, `llm`, is below the floor of the ceiling, `external`. It cites the rule that it applied, and writes the same refusal as a record for a program.
:::

The refusal comes in two forms, one under the other, as Testoor's record does in the introduction. The first line is for a person. It names the language, `ledger`, and the line of the proposal where the problem is, line 3. It names the stage that refused, `trust`. It says why: the posture `llm` is below the floor `external` of the point `main.CEILING`. And between brackets it names the rule: article 6 of the bank's charter, the trust hierarchy.

## Reading the refusal

The second line is a record for a program, in the format JSON of the introduction. Here it is whole, one field to a line, as you would print it to read it.

| Field | What it holds |
|---|---|
| `code` | `TRUST_FLOOR`: the name of the refusal, the same each time, for a program to test |
| `severity` | `error`: the change is not kept |
| `message` | the sentence of the first line |
| `span` | the file of the proposal, `ledger/ceiling_llm.rfn`, and its line, 3 |
| `cites` | the rules applied: `rule:trust-floor` and `article:6` |
| `language` | `ledger` |
| `why` | "the point's floor is declared by the language (REFINE's FLOOR; trusted when none is declared): a proposal below it is refused by construction, not by convention" |
| `todo` | "an actor of posture :external or above may propose the same change; or lower the point's floor in the language's REFINE" |

Read the last two fields again. The refusal says why the rule exists, and what to do next: have the change proposed at a higher level of trust, or change the floor in the declaration of the language, which is itself a change with its own floor.

Haro gives every refusal those parts: what was refused, why, what to do next, and where to learn about the rule. And it gives each refusal a name, here `TRUST_FLOOR`. Part IX shows why a name matters to a test.

## The floor is set point by point

Aicha is not refused everywhere. Here is another of its proposals: new words for the message of the daily limit, the sentence that the bank says when a payment passes the day's limit.

```file ledger/message_llm.rfn 3-8
```

The floor of a message is `llm`, the lowest level: the bank's declaration lets an AI model propose words. Give the proposal to the court.

```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/message_llm.rfn
admitted: daily_cash.MESSAGE A posting above the day's limit waits for the treasurer -> This posting passes the day's limit; the treasurer will look at it [llm] (structural + constraint + derivation + governance + trust passed); inverse in ledger/bank.ledger.revert.rfn
```

Accepted. The same author, at the same level of trust, is refused on the ceiling and accepted on the message. The decision belongs to the point, and the point's floor was written by the bank, in its declaration.

## A refinement is a sentence

A refinement is written in a language of its own, the language of refinements, and Haro checks it with that language's court before the gate looks at it. Save a refinement that forgets its reason:

```save ledger/no_reason.rfn
DEFINE REFINE raise AS (
  TARGET "main.CEILING", KIND knob,
  FROM "5000000", TO "6000000",
  AUTHOR "aicha", POSTURE llm
) RATIONALE "A ceiling is a knob"
```

And give it to the court:

```run
> haro ledger_court.haro refine ledger/bank.ledger ledger/no_reason.rfn
rfn (line 1): REASON is required on REFINE raise
```

The court did not reach the trust stage. It stopped on the text: `rfn`, the language of refinements, requires a `REASON`, and this one has none. A refinement that is not a correct sentence is not a refinement.

This is what Haro's principle means when it says that a refinement is a sentence of Haro. The same parser that reads a ledger reads a refinement, and the same kind of court judges both.

## What I chose not to do

I refused to make the level of trust a property of a person. A posture says where a proposal comes from: the same person, writing a proposal with an AI model, proposes at the level `llm`. Haro's grammar says it in four words: "origin is not identity".

I refused a refusal without its reason. Every refusal names its stage, its rule, why the rule exists and what to do next, so that whoever proposed the change, a person or an agent, can act on it.

I refused to let an AI model change a rule. In the bank's declaration the rule of a limit has the floor `trusted`; Haro's grammar notes add that a rule is never changed by a proposal composed by a model, "not by convention, by construction".

## The tests behind this chapter

Every run of this chapter is made each time the book is made, in Haro's own folder of examples at the commit that the book names, in a fresh copy.

The two proposals of Aicha are cases of Haro's own tests, in the file of cases for the language of ledgers: case L7, the ceiling refused at the trust stage with a record that cites article 6, and case L10, the message accepted. Haro runs them on two versions of its own program, one made to run fast and one that checks its own work at every step, and the two must print the same thing. Testoor runs the same cases as tours, on both versions; Part IX shows it.

## Where the usual way is better

Permissions given to an account are the standard of the software industry. Every operating system and every database has them, every team knows how to set them, and the tools to inspect them exist.

A floor for every point is more to write and more to keep up to date. A program with a thousand values needs a thousand decisions about who may change them.

And the posture of a proposal is a line of its text. In the cases of this chapter, whoever prepares the proposal writes that line. The program that receives a proposal from an AI model must write `llm` itself, and must not leave that line to the agent; an account's permissions, set by the system, do not depend on such care.

## What is built, what is designed

A refinement is a sentence of Haro's language of refinements, checked by its own court. The gate refuses a proposal below the floor of its point, and says why, what to do next and which rule it applies. A point whose floor allows an AI model accepts that model's proposal. Every run of this chapter shows it, on the language of ledgers.

Haro's tenth principle goes further: every named thing of a Haro program is a point by the language, and Haro takes refinements as a second kind of source beside programs. Its stage is design. The gate works today on the points that a language made in Haro declares, as in this chapter.

## Try it yourself

Write a refinement, with its reason, in which Aicha, at the posture `llm`, raises the ceiling of `main` to 6,000,000. Save it as `ledger/small_raise.rfn` and give it to the court, as in this chapter. It is refused: read the `todo` of the refusal.

Now change only its posture to `external`, and give it to the court again. It is accepted.

Nothing in the text stopped you from writing `external`. Decide who, in a real bank, should write the posture of a proposal that an AI agent made, and how the court could know that it was written by them. That question is left to you, and Part X comes back to it.

The next chapter shows where the language of ledgers comes from: a declaration, from which Haro makes the court that judged every proposal of this chapter.
