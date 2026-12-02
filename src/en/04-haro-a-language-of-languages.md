---
id: haro-a-language-of-languages
part: 1
number: 4
title: Haro, a language of languages
subject: a declared language
says: "In Haro, a person makes a new language for one subject by describing that subject. For the book of accounts of a bank, called its ledger, the description says three things: the kinds of things that the ledger holds, here accounts and daily limits; what each must record, such as an account's currency; and the rules between them, such as one daily limit for each account. This description is called a declaration. Each text written in the new language is called a sentence, such as the list of one bank's accounts, and Haro makes from the declaration a program that checks each sentence: it accepts the sentence, or refuses it and says which rule it breaks. Haro calls that program a court."
stage:
  built: "a declaration is judged by Haro's meta-court; Haro's forge makes from it the language's court and its grammar; the court accepts a sentence, refuses one with the name of the rule it breaks, and reads a sentence back in the words the declaration gives; every run of this chapter"
  designed: "the forge making, from the same declaration, the rest of what Haro's ninth principle lists: a printer, a knowledge graph, a grammar of questions, a narration, a runtime and one program for the whole language"
  next: "sentences made from a declaration, and judged by its court, as a test of the whole language"
status: draft
---

This chapter is about the second thing that Haro does, and the one that gives it its description: Haro is a language of languages. I show the declaration of the language of ledgers, which chapters 2 and 3 used. I show Haro judging that declaration, then making from it the court that judged every refinement of those chapters. And I show the court at work on a ledger it accepts, a ledger it refuses, and a ledger it reads back in the bank's own words.

## What is usually done

Programs exchange many texts with a fixed shape: a file of settings, an order, an invoice, a list of accounts. To check such a text, programmers do one of two things.

They write a program that reads the text and checks it, line by line. When the shape of the text changes, a programmer changes that program by hand.

Or they describe the shape in a schema: a description of the parts that the text must have and of the type of each part, which a ready-made program, called a validator, applies. JSON Schema is the best known for texts in the format JSON. A schema says that an account has a currency, and that the currency is a word; a rule between two parts, such as one limit for each account, is usually written in code, apart from the schema.

## The principle of this chapter

**In Haro, a person makes a new language for one subject by describing that subject. For the book of accounts of a bank, called its ledger, the description says three things: the kinds of things that the ledger holds, here accounts and daily limits; what each must record, such as an account's currency; and the rules between them, such as one daily limit for each account. This description is called a declaration. Each text written in the new language is called a sentence, such as the list of one bank's accounts, and Haro makes from the declaration a program that checks each sentence: it accepts the sentence, or refuses it and says which rule it breaks. Haro calls that program a court.**

The ledger of chapter 2 was a sentence of such a language. Here is the language.

## The declaration of a language

The language of ledgers is declared in one file, `ledger_v23.haro`. Here is its heart: the two kinds of things that a ledger holds, and one rule between them.

```file ledger_v23.haro 27-46
```

Read it in three parts.

The first `DEFINE` declares the kind `account`. Its `VERB` is the word that opens it in a ledger, `ACCOUNT`. Its `SEATS` are what each account must record: who holds it, a text; its currency, chosen from a list of currencies that the declaration gives earlier; and its ceiling, a number. A seat is Haro's word for one part that a declaration of that kind must fill.

The second `DEFINE` declares the kind `limit`. Its seat `on` must name an account, and the declaration says what the court will say if it does not: the message, and its code, `NO_ACCOUNT`.

The third `DEFINE` is a rule between the two kinds: a constraint. When a limit stands on an account that an earlier limit already stands on, the court refuses it, with a message, a code, `ONE_LIMIT`, and the right that it cites.

Every declaration ends with its reason, in the bank's words. The file holds more: the list of currencies, the refusals of words the ledger does not know, the points that may change and their floors (chapter 2), the voice in which a ledger is read back, and the bank's charter of four articles (chapter 3).

## Judged before it exists

A declaration is a text too, and Haro judges it before it makes a language from it. The program that judges declarations is Haro's meta-court, `haro.haro`.

::: plate The declaration of the language of ledgers, judged
```run
> haro haro.haro ledger_v23.haro
ok
language ledger
version 0.23
…
declarations 2
forms 0
expressions 0
refusals 3
menus 1
…
```
In words: the meta-court accepts the declaration, and counts what it declares: a language named `ledger`, two kinds, three refusals and one list of words.
:::

`ok` comes first: the declaration is a correct declaration. Then the meta-court reads it back: the name of the language and its version, then what it declares. Two kinds, `account` and `limit`. Three refusals with a name. One list of words, the currencies.

## The court, made from the declaration

Now make the court. Haro's forge is a program that reads a declaration and writes the language's court.

::: plate The court of the language of ledgers, made from its declaration
```run
> haro forge.haro ledger_v23.haro .
forged ledger: 2 kinds, 0 forms, 3 refusals -> ledger_court.haro, ledger.gbnf
```
In words: the forge reads the declaration and writes two files in the current folder: the court, `ledger_court.haro`, and the grammar, `ledger.gbnf`.
:::

The point at the end of the command is the folder where the forge writes, here the current one. It writes two files.

`ledger_court.haro` is the court: a program in Haro that carries the declaration as tables and checks a sentence against them. Every run of chapters 2 and 3 used it. The court that this command writes is the same file, byte for byte, as the one that Haro keeps in its folder; from here on, this chapter runs the court that you just made.

`ledger.gbnf` is the grammar of the language, in a form that the text generator of an AI model reads, so that a model asked to write a ledger writes text of the right shape. Part IX comes back to it.

## A sentence accepted

Give the court the ledger of chapter 2.

```run
> haro ledger_court.haro check ledger/bank.ledger
ok
…
count ACCOUNT 2
count LIMIT 1
```

`ok`: the ledger is a sentence of the language. The court reads back the first account, then counts: two accounts, one limit.

## A sentence refused

Here is another ledger. Its first lines are those of chapter 2, and it adds a second limit on the account `main`.

```file ledger/bank_two_limits.ledger 14-18
```

Give it to the court.

::: plate A ledger with two limits on one account, refused
```run
> haro ledger_court.haro check ledger/bank_two_limits.ledger
ledger (line 14): LIMIT daily_cash_bis and LIMIT daily_cash both stand on main: one limit an account
```
In words: the court refuses the ledger at line 14, where the second limit begins, and says the rule in the words of the declaration.
:::

The message is the one the declaration wrote, with the names of this ledger put in. To see the refusal as a record for a program, ask for its diagnosis.

```run
> haro ledger_court.haro diagnose ledger/bank_two_limits.ledger
{"diagnostics": [{"code": "ONE_LIMIT", "severity": "error", "message": …
```

The record carries the code, `ONE_LIMIT`, the message, the file and the line, and the right that the declaration cites. Every refusal of a language made in Haro has such a name. A test can expect it, and Part IX shows how.

## The ledger, read back

The declaration also gave the language a voice: a way of reading a ledger back as sentences of ordinary English, in the words that the bank chose.

::: plate The ledger, read back in the bank's words
```run
> haro ledger_court.haro narrate ledger/bank.ledger
bank.ledger is a ledger of 3 declarations.
main is held by the treasury in xof, up to 5000000. The bank's own account, where the day's cash lands
petty is held by the branch in xof, up to 200000. The branch's cash box
daily_cash holds main to 1000000 a day under the rule amount <= daily; broken, it says: A posting above the day's limit waits for the treasurer. No single day empties the treasury
That is the whole ledger.
```
In words: the court reads the ledger back as five sentences, the first and the last given by the declaration, one for each thing the ledger declares.
:::

A treasurer who does not read Haro reads this.

## What I chose not to do

I refused to write a court by hand. The court is made from the declaration, so a rule lives in one place: change the declaration, make the court again, and the court and the rule cannot disagree.

I refused a declared language that can do anything. Haro's eleventh principle says that the languages declared in Haro are total: no loop without an end, no function that calls itself, no call to the machine. A sentence of such a language cannot run forever and cannot act on the world; a computation that needs more is written in Haro itself, at the level where programs are written, and named in the declaration.

I refused a refusal without a name. Every refusal that a declaration writes has a code, and the court gives that code each time.

## The tests behind this chapter

Every run of this chapter is made each time the book is made, in Haro's own folder of examples at the commit that the book names, in a fresh copy.

The language of ledgers is tested by Haro itself. Its file of cases, `v23/court_cases.json`, holds ten cases: among them the ledger of this chapter accepted, with two accounts and one limit (case L1); the declaration read by the meta-court, with its charter, its four articles, its four points and its voice (case L2); and the ledger with two limits refused, with the code `ONE_LIMIT` and the right it cites (case L6). Haro's guard runs every court of its languages on its two versions, and the two must print the same thing. That the forge writes the same court as Haro's own was measured on 2 December 2026, at the commit that the book names.

## Where the usual way is better

A schema and its validators are a standard of the software industry. They exist for every programming language, every team can use them, and they need no new language to learn.

A checking program written by hand can check anything. A language declared in Haro is limited on purpose, and a check that needs a loop without a known end, or a call to another system, must be written in Haro itself, outside the declared language.

And a team that already has its formats described in a schema has nothing to translate. A declaration in Haro is a second description, until it replaces the first.

## What is built, what is designed

A declaration is judged by Haro's meta-court. Haro's forge makes from it the language's court and its grammar. The court accepts a sentence, refuses one with the name of the rule it breaks, and reads a sentence back in the words that the declaration gives. Every run of this chapter shows it.

Haro's ninth principle lists more that a declaration should give: a printer, a knowledge graph, a grammar of questions, a narration, a runtime, and one program for the whole language. Today the forge makes the court and the grammar, and the court carries the narration; the rest is designed.

## Try it yourself

Copy `ledger/bank.ledger` to `ledger/my_bank.ledger`, and add a third account: a savings account held by the branch, in the currency `usd`, with a ceiling and a reason. Give it to the court:

```text
> haro ledger_court.haro check ledger/my_bank.ledger
```

Read the refusal, and find, in the declaration, the line that the court applied.

Then decide whether the bank should accept a third currency. The declaration's own reason says that a third currency is a refinement of the list of currencies, by a trusted actor. The list is not among the four points of chapter 2: what would you add to the declaration so that such a refinement can be checked by the gate? That question is left to you.

The next chapter asks what the court cannot see: a change that respects every rule of the declaration, and still breaks the program.
