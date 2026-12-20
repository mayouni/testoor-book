---
id: haro-a-language-of-languages
part: 1
number: 4
title: Haro, a language of languages
subject: a declared language
says: "In Haro, a person makes a new language for one subject by describing that subject. For the book of accounts of a bank, called its ledger, the description says three things: the kinds of things that the ledger holds, here accounts and daily limits; what each must record, such as an account's currency; and the rules between them, such as one daily limit for each account. This description is called a declaration. Each text written in the new language is called a sentence, such as the list of one bank's accounts, and Haro makes from the declaration a program that checks each sentence: it accepts the sentence, or refuses it and says which rule it breaks. Haro calls that program a court."
stage:
  built: "a declaration is judged by Haro's meta-court; Haro's forge makes from it the language's court and its grammar; the court accepts a sentence, refuses one with the name of the rule it breaks, and reads a sentence back in the words the declaration gives; every run of this chapter"
  designed: "the forge making, from the same declaration, the rest of what Haro's ninth principle lists: a printer, a knowledge graph, a grammar of questions, a runtime and one program for the whole language"
  next: "sentences made from a declaration, and judged by its court, as a test of the whole language"
status: draft
---

This chapter is about what makes Haro, the programming language of Softanza, the platform that this book's programs are built with, a language of languages: in Haro, a person makes new languages. Chapters 2 and 3 used one of them, the language of ledgers, in which a bank writes its accounts; and they used a program called a court, which checked every refinement, a change written down with its author, before the change was kept. Here is where both come from. I show the declaration of the language of ledgers. I show Haro judging that declaration, then making from it the court. And I show the court at work on a ledger it accepts, a ledger it refuses, and a ledger it reads back in the bank's own words. As in the introduction, a command is typed in a command window, after the sign `>`, and what the program prints is under it.

## What is usually done

Programs exchange many texts with a fixed shape: a file of settings, an order, an invoice, a list of accounts. To check such a text, programmers do one of two things.

They write a program that reads the text and checks it, line by line. When the shape of the text changes, a programmer changes that program by hand.

Or they describe the shape in a schema: a description of the parts that the text must have and of the type of each part, which a ready-made program, called a validator, applies. JSON Schema is one of them, for texts written in JSON, a way of writing data as text that programs read easily. A schema says that an account has a currency, and that the currency is a word; a rule between two parts, such as one limit for each account, is usually written in code, apart from the schema.

## The principle of this chapter

**In Haro, a person makes a new language for one subject by describing that subject. For the book of accounts of a bank, called its ledger, the description says three things: the kinds of things that the ledger holds, here accounts and daily limits; what each must record, such as an account's currency; and the rules between them, such as one daily limit for each account. This description is called a declaration. Each text written in the new language is called a sentence, such as the list of one bank's accounts, and Haro makes from the declaration a program that checks each sentence: it accepts the sentence, or refuses it and says which rule it breaks. Haro calls that program a court.**

The ledger of chapter 2 was a sentence of such a language. Here is the language.

::: figure ch04-court
Haro makes a court from a declaration; the court checks a sentence and accepts it, or refuses it with the name of the rule that it breaks.
:::

## The declaration of a language

The language of ledgers is declared in one file, `ledger_v23.haro`. Here is its main part: the two kinds of things that a ledger holds, and one rule between them.

```file ledger_v23.haro 27-46
```

Read it in three parts.

The first `DEFINE` declares the kind `account`. Its `VERB` is the word that opens it in a ledger, `ACCOUNT`. Its `SEATS` are what each account must record: who holds it, a text; its currency, chosen from a list of currencies that the declaration gives earlier; and its ceiling, the highest amount that it may hold, a number. A seat is Haro's word for one part that a declaration of that kind fills.

The second `DEFINE` declares the kind `limit`. Its seat `on` must name an account, and the declaration says what the court will say if it does not: the message, and its code, `NO_ACCOUNT`.

The third `DEFINE` is a rule between the two kinds: a constraint. Its `WHEN` says when it applies: when an earlier limit applies to the same account as this one. Then the court refuses the ledger, with a message, a code, `ONE_LIMIT`, and the name of the rule of the bank that it rests on, which `CITES` gives. Its last line gives the reason in the bank's words; the walker that it names is the program that reads a ledger from top to bottom.

Every declaration ends with its `RATIONALE`, its reason, in the bank's words. Words between braces, such as `{name}`, are replaced by the names of the ledger when the court speaks. The file holds more, which this chapter and others show: the list of currencies, at the end of this chapter; three refusals for words that a ledger may not use; the values that may change, in chapter 2; the way a ledger is read back, below; and the bank's charter, in chapter 3.

## Judged before it exists

A declaration is a text too, and Haro judges it before it makes a language from it. The program that judges declarations is Haro's meta-court, `haro.haro`: the court of declarations.

::: plate The declaration of the language of ledgers, judged
```run
> haro haro.haro ledger_v23.haro
ok
language ledger
version 0.23
…
declarations 2
…
refusals 3
menus 1
…
```
In words: the meta-court accepts the declaration, and counts what it declares: a language named `ledger`, two kinds, three refusals and one list of words.
:::

`ok` comes first: the declaration is a correct declaration. Then the meta-court reads it back: the name of the language and its version, then what it declares. Two kinds, `account` and `limit`. Three refusals with a name. One menu: a list of words, here the currencies, `xof`, the West African CFA franc, and `eur`, the euro. The three refusals are declared further down the file, for a word that the language does not know and for a name that refers to nothing. The lines that the page prints as `…` give the declaration's other parts and counts.

## The court, made from the declaration

Now make the court. Haro's forge is a program that reads a declaration and writes the language's court.

::: plate The court of the language of ledgers, made from its declaration
```run
> haro forge.haro ledger_v23.haro .
forged ledger: 2 kinds, 0 forms, 3 refusals -> ledger_court.haro, ledger.gbnf
```
In words: the forge reads the declaration and writes two files in the current folder: the court, `ledger_court.haro`, and the grammar, `ledger.gbnf`.
:::

The point at the end of the command is the folder where the forge writes, here the current one. It counts two kinds, no forms, a kind of declaration that this language does not use, and three refusals, and it writes two files.

`ledger_court.haro` is the court: a program in Haro that carries the declaration as tables and checks a sentence against them. Every run of chapters 2 and 3 used it. The court that this command writes is identical to the one that Haro keeps in its folder `spike`; from here on, this chapter runs the court that you just made.

`ledger.gbnf` is the grammar of the language: a description of its shape, in a form that another program can follow when it makes an AI model write text, so that a model asked to write a ledger writes text of the right shape. An AI model is a program that has learned from very large amounts of text, and then writes text of its own.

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

Here is another ledger. It holds the account `main` and the limit of chapter 2, and it adds a second limit on `main`. Here are its lines 14 to 18.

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

The record carries the code, `ONE_LIMIT`, its severity, `error`, which means that the ledger is refused, the message, the file and the line, and the rule of the bank that the declaration cites. Every refusal of a language made with Haro has such a name. A test can expect it, and Part IX shows how.

## The ledger, read back

The declaration also says how a ledger is read back as sentences of ordinary English, in the words that the bank chose; Haro calls this the voice of the language.

::: plate The ledger, read back in the bank's words
```run
> haro ledger_court.haro narrate ledger/bank.ledger
bank.ledger is a ledger of 3 declarations.
main is held by the treasury in xof, up to 5000000. The bank's own account, where the day's cash lands
petty is held by the branch in xof, up to 200000. The branch's cash box
daily_cash holds main to 1000000 a day under the rule amount <= daily; broken, it says: A posting above the day's limit waits for the treasurer. No single day empties the treasury
That is the whole ledger.
```
In words: the court reads the ledger back as five sentences. The first and the last are given by the declaration; each of the three between them tells one thing that the ledger declares.
:::

A treasurer who does not read Haro reads this.

## The choices of the design

A court is not written by hand. The court is made from the declaration, so a rule is written once: change the declaration, make the court again, and the court and the rule cannot disagree.

A language declared with Haro cannot do everything. The eleventh of Haro's founding principles says that the languages declared with Haro are total: in them, nothing can repeat forever, and nothing asks the computer to act outside the language, such as reading a file or sending a message. A sentence of such a language cannot run forever and cannot act outside itself; a computation that needs more is written in Haro itself, at the level where programs are written, and named in the declaration.

No refusal is without a name. Every refusal that a declaration writes has a code, and the court gives that code each time.

## The tests behind this chapter

The language of ledgers is tested by Haro itself. Its file of cases, `v23/court_cases.json`, holds ten cases, each one a test of Haro's own, named by a letter and a number: among them the ledger of this chapter accepted, with two accounts and one limit (case L1); the declaration read by the meta-court, with its charter of four general rules, its four values that may change and its way of reading a ledger back (case L2); and the ledger with two limits refused, with the code `ONE_LIMIT` and the right it cites (case L6). Haro's guard, the program that tests Haro itself, runs every court of its languages on two versions of Haro's program, one made to run fast and one that checks its own work at every step, and the two must print the same thing.

## Where the usual way is better

A schema and its validators are what most programs of the software industry use. They exist for every programming language, teams of programmers know them, and they need no new language to learn.

A checking program written by hand can check anything. A language declared with Haro is limited on purpose, and a check that needs to repeat without a known end, or to ask another system, must be written in Haro itself, outside the declared language.

And a team that already has its formats described in a schema has nothing to translate. A declaration in Haro is a second description, until it replaces the first.

## What is built, what is designed

A declaration is judged by Haro's meta-court. Haro's forge makes from it the language's court and its grammar. The court accepts a sentence, refuses one with the name of the rule it breaks, and reads a sentence back in the words that the declaration gives. Every run of this chapter shows it.

The ninth of Haro's founding principles lists more that a declaration should give, among them a printer, which writes a ledger out again as text after a change, and a graph of what the sentences declare. Today the forge makes the court and the grammar, and the court reads a ledger back in the bank's words, as this chapter shows; the printer and the graph are designed.

## Try it yourself

Copy `ledger/bank.ledger` to `ledger/my_bank.ledger`, and add a third account: a savings account held by the branch, in the currency `usd`, the United States dollar, with a ceiling and a reason. Give it to the court:

```text
> haro ledger_court.haro check ledger/my_bank.ledger
```

Read the refusal, and find, in the declaration, the lines that the court applied. Here they are: the list of currencies, which Haro calls a menu.

```file ledger_v23.haro 19-23
```

Then decide whether the bank should accept a third currency. The menu's own reason says that a third currency is a refinement of the menu, by a trusted actor, a proposal of the highest level of trust. The menu is not among the four values that may change in chapter 2, which are an account's ceiling, a limit's daily amount, its rule and its message: what would you add to the declaration so that such a refinement can be checked by the gate, the check that every change must pass? Answer that question yourself.

The next chapter asks what the court cannot see: a change that respects every rule of the declaration, and still breaks the program.
