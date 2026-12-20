---
id: a-refusal-expected-by-its-name
part: 9
number: 39
title: A refusal expected by its name
subject: a test that expects a sentence to be refused, and the name of the rule that refuses it
says: "A case can expect a sentence to be refused, and a refusal is right only when the right rule makes it; Testoor reads the rule's name from the court's machine form, so a sentence refused under another name is a claim whose result was different."
stage:
  built: "a case's diagnose states the refusal by its code and its cites, which Testoor reads from the court's machine form, never from the words of its message; a sentence refused under another name, or with the same cites in another order, is a claim whose result was different, and testoor cases prints under it the name expected and the name the court gave, which --values shows (Testoor's protocol, version 3, section 6.18); every run of this chapter"
  designed: "one word beside each claim, such as exact, or near with its tolerance, saying how closely the claim compares (the plan for Testoor on Haro, phase 5)"
  next: "each case's expected refusal checked, before any run, against the codes that the language's declaration names, so a case that expects a name the language cannot give is named as such (the plan for Testoor on Haro, phase 2)"
status: draft
---

This chapter is about a test that expects a refusal. Haro, Softanza's programming language, makes from a language's declaration, the text in Haro that describes the language, the language's court: the program that accepts or refuses each sentence of the language, a sentence being a whole file written in it (chapter 37). Through its verb `diagnose`, the court gives any refusal in a machine form, a text for programs that names the rule which refused. A court that refuses a sentence is right only when the right rule refuses it, and a test that checks only that the sentence was refused passes when another rule refused it. I show such tests, written as Haro writes its files of cases, each case a sentence with the verdict that its court must give (chapter 38), one of them with a wrong name on purpose; and how Testoor, this book's testing framework, reads the rule's name and shows the name that the court gave. A claim, in this book, is a result that a test says the program must give, and Testoor calls one run of a test a tour.

## What is usually done

Programmers who test a program that refuses its input often check only that it refused: the program raised an exception, the signal that it could not go on; its exit code was not 0; or a message appeared. A test that checks the message's words fails when someone improves the words, so many programmers check less, and a refusal by another rule passes their tests.

## The principle of this chapter

**A case can expect a sentence to be refused, and a refusal is right only when the right rule makes it; Testoor reads the rule's name from the court's machine form, so a sentence refused under another name is a claim whose result was different.**

::: figure ch39-name
A refusal is right only when the right rule makes it; Testoor compares the rule's name from the court's machine form.
:::

## Before the first command

The working folder is Haro's folder `spike`, with this book's examples in it, as chapter 9 leaves it. This chapter uses the court of the ledger, the language for a bank's accounts of chapter 37, and two of its sentences, in the folder `ledger`: `bank_two_limits.ledger`, which puts two limits on one account, and `bank_no_rationale.ledger`, whose limit has no `RATIONALE`, the words that give a declaration's reason.

```file ledger/bank_no_rationale.ledger 7-11
```

Commands go in a command window opened in `spike`, each typed as the page shows it after `>`, without that sign. The page dates each run and names the commit of Haro's files it used, a commit being one saved state of those files.

## Four cases, one of them wrong

A case uses one of the court's two verbs: `check`, which gives the court's verdict in words for a person, or `diagnose`, which gives the same refusal in the machine form, written in JSON, a format of text for data: the refusal's name, its code, and its cites, the rules that it names (chapter 37). Save a file of four cases, in a new folder `my-cases`. Testoor finds the court in the folder above the file of cases, `spike`, and reads each path in `args` from there. The file's name, `court_cases.json`, is the one that `testoor walk --cases` looks for; `testoor cases` takes a file of any name. Two cases expect a sentence to be refused; two expect it to be refused under a name.

```save my-cases/court_cases.json
{"name": "the ledger's refusals, by their names",
 "cases": [
  {"id": "R1", "name": "two limits on one account are refused",
   "verb": "check", "args": ["ledger/bank_two_limits.ledger"], "refused": true},
  {"id": "R2", "name": "two limits on one account are refused as ONE_LIMIT",
   "verb": "diagnose", "args": ["ledger/bank_two_limits.ledger"],
   "diagnose": {"code": "ONE_LIMIT", "cites": ["right:one-limit-per-account"]}},
  {"id": "R3", "name": "a limit without its reason is refused",
   "verb": "check", "args": ["ledger/bank_no_rationale.ledger"], "refused": true},
  {"id": "R4", "name": "a limit without its reason is refused as ONE_LIMIT",
   "verb": "diagnose", "args": ["ledger/bank_no_rationale.ledger"],
   "diagnose": {"code": "ONE_LIMIT"}}
 ]}
```

Case R4 is wrong on purpose: a limit without its reason is refused, but not by the rule of one limit per account. Run the four with `testoor walk`, which runs every test of a folder; `--cases` reads files of cases, each through `testoor cases` (chapter 38), `--prose` asks for Testoor's report of the run as text for a person, and `--values` adds, under a claim whose result was different, the result expected and the result got (chapter 14).

```run
> testoor walk my-cases --cases --prose --values
DIVERGED    my-cases/court_cases.json  5 stops: 4 kept, 1 diverged  seed …  (… s)
    diverged  R4 a limit without its reason is refused as ONE_LIMIT  (… s)
        diverged  refused as ONE_LIMIT
            expected: ONE_LIMIT
            got:      RATIONALE, citing article:1
…
  claims: 4 kept, 1 diverged, 0 unreached, 0 unjudged
…
exit 1
```

| The line | What it says |
|---|---|
| `DIVERGED` | the tour's verdict: it finished, and a claim's result was different from the one expected (chapter 13) |
| `5 stops: 4 kept, 1 diverged` | five steps, `stop` being Testoor's printed word for a step of a tour: one for the language, which Testoor adds, and one for each case; four claims held, `kept`: Testoor's own claim that the court is there, and those of R1, R2 and R3 |
| `diverged  refused as ONE_LIMIT` | case R4's claim, that the sentence is refused as `ONE_LIMIT`, and its verdict |
| `expected: ONE_LIMIT` | the name that the case expected |
| `got:      RATIONALE, citing article:1` | the name that the court gave, and what it cited, read from its machine form through `diagnose` |
| `exit 1` | Testoor's last line: the exit code that it gives back, the number a command returns when it ends, 1 because a claim's result was different |

The court refused the sentence under `RATIONALE`, the rule that every account and every limit of a ledger give their reason. It cited `article:1`. A cite that begins with `right:` names a rule that the language's declaration writes, as chapter 37 shows; one that begins with `article:` names one of the six general rules that Softanza writes for every such language (chapter 3), here the first, which asks that each refusal name its rule and say it in words. Case R3, on the same sentence, held: the sentence is refused. Only the name says which rule refused it. A test that states only `refused` would have passed on R4's sentence, and on any change to the ledger that made some other rule refuse it.

## The name, not the words

Testoor reads the name from the court's machine form, through `diagnose`, and never from the words of its message. The words are for a person, and the ledger's author may improve them; a claim on the name holds through such a change. A case can state the words too, with the key `contains`, the words that the court's output must hold: such a claim holds as long as the words stay, and a claim on the name as long as the rule does.

A case's cites are compared whole, in their order: the same code with the same cites in another order is another refusal, and a case that gives no `cites` expects a refusal that cites nothing.

The right case R4 expects `RATIONALE`, citing `article:1`, the code and the cite that the court gave.

## The choices of the design

Testoor does not read a refusal's rule from its message. A message is rewritten more often than a rule, and two rules can have messages that share their words; the code is the rule's own name.

Testoor does not call a case with the wrong name a broken test. Its claim's result is different, as any claim of chapter 13 whose result differs from the one expected: the file of cases stands as written, and the person who reads the report decides whether the case or the court is wrong.

## The tests behind this chapter

A test of Testoor's core, the main part of its program, checks "a refusal expected by its words and by its name": a refusal under another name, or with the same cites in another order, is another refusal, and the name that the court gave is printed with the claim. It is one of the core's 195 tests, all of which passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. On 2 December 2026, in a copy of one of Haro's files of cases, a refusal's name was changed from `NO_HOLDER` to `NO_OWNER`: that case's claim failed, and no other claim's verdict changed. Testoor's protocol, a document of Softanza's library that describes Testoor's records, records the run in its version 3, section 6.18.

## Where the usual way is better

A test that checks only that a program refused its input is quick to write and needs no machine form; many programs give none, and a test of them can only read their words. A court made by Haro gives the machine form of any refusal, through its verb `diagnose`.

## What is built, what is designed

Built, and run above: a refusal stated by its code and its cites, read from the court's machine form; and, under a claim whose name was different, the name expected and the name given, printed by `testoor cases` and shown by `--values`.

Designed: one word beside each claim, such as exact, or near with its tolerance, the difference that a near claim allows. A refusal named by its code would be an exact claim, and the words of its message a near one. The plan for Testoor on Haro, a document of Softanza's library that orders Testoor's work with Haro in numbered phases, describes it in its fifth phase.

The plan's second phase is the next to build: each case's expected refusal checked, before any run, against the codes that the language's declaration names, so that a case expecting a name the language cannot give is named as such, not run and failed.

## Try it yourself

Correct case R4 in `my-cases/court_cases.json`, its code `RATIONALE` and its cites `["article:1"]`, and walk the folder again. Then add a case R5, with the verb `diagnose`, that expects `bank_two_limits.ledger` to be refused as `ONE_LIMIT` and gives no `cites`. Before you walk the folder, write down the verdict that you expect for R5, from the rule of whole cites above; then walk it, and read the line `got:`.

The next chapter runs every case on two builds of Haro, and adds a claim to each.
