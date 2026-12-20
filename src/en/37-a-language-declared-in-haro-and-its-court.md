---
id: a-language-declared-in-haro-and-its-court
part: 9
number: 37
title: A language declared in Haro, and its court
subject: a language declared in Haro, its court, and the verdicts that a test of the language can state
says: "The ledger of a bank is declared in 88 lines of Haro: an account says who holds it, its currency and its ceiling, a daily limit applies to one account, and an account may have one limit only; Haro makes from this declaration the ledger's court, which accepts a ledger of two accounts and one limit, and refuses a ledger with two limits on one account, naming the rule it breaks."
stage:
  built: "Haro declares a language in its own text, its kinds, menus, constraints and refusals, and makes from the declaration the language's court, a program that accepts or refuses its sentences: check gives the first line ok and the counts of an accepted sentence, or the refusal's words; diagnose gives a refusal in a machine form, its code and what it cites; the declaration names the language's file of cases (Haro, chapter 4); every run of this chapter"
  designed: "a graph record given by a declaration, as a program gives one, named by the plan for Testoor on Haro as its seventh phase (the plan for Testoor on Haro, phase 7)"
  next: "sentences made from a language's declaration, up to a given length, and sentences one change away from each, judged by its court: grade 4 for a whole language (the plan for Testoor on Haro, phase 3)"
status: draft
---

This chapter is about a language as the subject of a test. Haro, the programming language of Softanza, the platform of this book's programs, is a language of languages (chapter 4): it declares a language in its own text, and makes from the declaration the language's court, the program that accepts or refuses the language's sentences. The language here is a ledger, the record of a bank's accounts and of the limits on them. A sentence of the ledger is a whole file, written in the ledger's own words, such as `DEFINE ACCOUNT main AS (...)` for an account. I read the ledger's declaration, run its court on two sentences, and show the five things about a sentence that a test of the language can state, among them a refusal's words and a refusal's name. Testoor, this book's testing framework, judges such tests in the next chapter.

## What is usually done

Programmers who make a language, a compiler or a reader of a format test it with examples: a source file, and the output or the error message that the tool must print for it. The compiler of Rust keeps thousands of such files beside their expected output, and LLVM, a set of tools for making compilers, has a tool, lit, that runs files whose expected output is written in the test file itself. Each project writes its own program to run them.

## The principle of this chapter

**The ledger of a bank is declared in 88 lines of Haro: an account says who holds it, its currency and its ceiling, a daily limit applies to one account, and an account may have one limit only; Haro makes from this declaration the ledger's court, which accepts a ledger of two accounts and one limit, and refuses a ledger with two limits on one account, naming the rule it breaks.**

::: figure ch37-ledger
The ledger's declaration gives the court, which accepts a ledger of two accounts and one limit and refuses two limits on one account.
:::

## Before the first command

Chapter 9 prepares the folder in which this part's commands run, Haro's folder `spike` with this book's examples. In it stand the ledger's declaration, `ledger_v23.haro`, the court that Haro made from it, `ledger_court.haro` (chapter 4 shows how `forge.haro` makes it), and sentences of the ledger, in the folder `ledger`. Each command is typed after the sign `>`, without the sign, in a command window opened in `spike`. Below each run, the page gives its day and the commit of Haro's files that it used, a commit being one saved state of them.

## The language names itself

A declaration of 88 lines makes the ledger. Its kinds are the account and the limit, each with its seats, the parts that a declaration of that kind fills, such as an account's holder, its currency and its ceiling, the most that its balance may hold. Its menus are the closed lists of words that a seat may hold. Then come its constraints, the rules that a whole sentence must keep; its refusals, the names under which the court refuses what it cannot read, such as a word other than `ACCOUNT` and `LIMIT`; and its voice, the words in which the court reads a ledger back. Read its first two declarations.

```file ledger_v23.haro 10-23
```

`DEFINE LANGUAGE ledger` names the language, its version and the version of its grammar, the rules of how its sentences are written, and the extension of its sentences' files, `.ledger`. `COURT`, despite its word, names a file and not the court program: the language's file of test cases, sentences each with the verdict that the court must give. The declaration names its tests itself, and the next chapter runs them. `DEFINE MENU currencies` gives the ledger's two currencies, `xof` and `eur`, and the words and the name, `CODE`, of the refusal of any other.

Every declaration ends with `RATIONALE`, its reason, in words; the ledger refuses a declaration that gives none. The first one says that the ledger is declared under a constitution: the general rules that it stands under, which the last declaration of the file lists (chapter 3).

An account may have one limit only. The declaration says so in a constraint.

```file ledger_v23.haro 41-46
```

`ON limit` says that the constraint applies to each limit. A limit has a seat `on`, the account that it applies to, which a sentence fills as `ON main`; `WHEN` gives the condition under which the constraint is broken, an earlier limit whose `on` is this limit's `on`, so the second of two limits on one account is the one refused. `MESSAGE` gives the words of the refusal, the court filling `{name}` with that second limit, `{other}` with the first and `{on}` with the account; `CODE` gives its name, `ONE_LIMIT`; and `CITES` the rule that the refusal names, `right:one-limit-per-account`, written by the declaration and passed on by the court as it stands. In the `RATIONALE`, a posting is an entry of money on an account, and the walker the court reading the sentence from its first line to its last.

## A sentence accepted

Read a sentence of the ledger.

```file ledger/bank.ledger
```

Two accounts, `main` and `petty`, and one limit on `main`. Give it to the court with `check`, the court's verb that judges a sentence.

```run
> haro ledger_court.haro check ledger/bank.ledger
ok
name main
rationale The bank's own account, where the day's cash lands
holder the treasury
currency xof
ceiling 5000000
count ACCOUNT 2
count LIMIT 1
```

The first line is the court's verdict: `ok`, the sentence is accepted. The five lines after it describe the first account, `main`, seat by seat, and the last two count the accounts and the limits, 2 accounts and 1 limit.

## A sentence refused, by its words and by its name

The folder `ledger` also holds `bank_two_limits.ledger`, a ledger of one account, `main`, with two limits on it. Its second limit is the one refused.

```file ledger/bank_two_limits.ledger 14-18
```

```run
> haro ledger_court.haro check ledger/bank_two_limits.ledger
ledger (line 14): LIMIT daily_cash_bis and LIMIT daily_cash both stand on main: one limit an account
exit: 0
```

The first line is not `ok`: the sentence is refused, at its line 14, in the words of the constraint's `MESSAGE`. The last line, `exit: 0`, is the page's and not the court's. It shows the exit code, the number that a program gives back when it ends: 0, which says that all went well, even though the court refused the sentence. In PowerShell, the command `$LASTEXITCODE` prints it after a run. The court did its work, and its verdict is in what it prints. `diagnose`, the court's second verb, gives the same refusal in a machine form, JSON, a format of text for data (chapter 16).

```run
> haro ledger_court.haro diagnose ledger/bank_two_limits.ledger
{"diagnostics": [{"code": "ONE_LIMIT", "severity": "error", …"cites": ["right:one-limit-per-account"]…
```

| The part | What it says |
|---|---|
| `"code": "ONE_LIMIT"` | the refusal's name, the `CODE` of the constraint |
| `"severity": "error"` | the sentence is refused |
| `"cites": ["right:one-limit-per-account"]` | the rule that the refusal names, the constraint's `CITES` |

The words and the name say the same refusal, for two readers. The words are for a person, and their author may improve them; the name is for a program, and changes only when the author changes the constraint's `CODE`.

## What a test of the language can state

From these runs, a test of the ledger can state five things about a sentence:

| What a test states | Read from |
|---|---|
| the sentence is accepted | the first line of `check` is `ok` |
| it holds so many accounts, or so many limits | the line `count KIND N` |
| it is refused | the first line of `check` is not `ok` |
| the court says these words | the words anywhere in what the court prints |
| it is refused under this name, citing these | the first diagnostic of `diagnose`: its code and its cites |

The third is the weakest: a court that halts on a mistake in its own code also prints a first line that is not `ok`. The fifth says which rule refused the sentence (chapter 39). Haro keeps such statements beside the language, in the file that `COURT` names, and the next chapter reads that file as tests.

## The choices of the design

A language is not tested through its words alone. A test that expects a refusal's message fails when its author improves the wording, and passes when another rule refuses the sentence with similar words; the name of the refusal, from the machine form, says which rule refused it.

Testoor does not read the court's exit code as its verdict. The court ends with 0 when it has judged, whatever it judged; its verdict is the first line that it prints.

## The tests behind this chapter

Haro's guard, its own test program, `spike/haro_forge.py` in Haro's folder, runs the courts of its languages on their cases at each new version of Haro. Testoor's own tests check how it reads a court's lines and its machine form, among them "a sentence accepted: the first line and the counts, judged from the court's lines" and "a refusal expected by its words and by its name". On 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code, the 195 tests of Testoor's core, the main part of its program, passed.

## Where the usual way is better

A file of examples beside its expected output needs no declaration and no court: any tool can be tested that way, whatever made it. A language declared in Haro gains its court and the names of its refusals from its declaration, and a language made otherwise writes those by hand.

## What is built, what is designed

Haro's part is built and runs above: a language declared in Haro's own text, the court made from the declaration, the verbs `check` and `diagnose`, and the file of cases that the declaration names.

The plan for Testoor on Haro, a document of Softanza's library that orders Testoor's work with Haro in numbered phases, designs in its seventh phase a graph record given by a declaration: a file that lists the declaration's parts as dots and the links between them as lines, as Testoor writes one for a program (chapter 18). That phase is designed: the plan describes it.

The plan's third phase is the next to build: Testoor writing sentences of the language from its declaration, up to a given length, and sentences one change away from each, and the court judging every one; when all are judged as the declaration says, the claim reaches grade 4 of Testoor's grades of evidence, true for every input inside a limit (chapter 29), for a whole language.

## Try it yourself

Do the third phase by hand. Write three sentences one change away from `ledger/bank.ledger`, as new files in the folder `ledger`, with the extension `.ledger`: one with a third currency, `usd`, on `petty`; one with a limit `ON` an account that is not declared; one with the `RATIONALE` of the limit taken out. Before you run `check` and `diagnose` on each, write down the name under which you expect the court to refuse it, and find in the declaration where that name is written. One of the three names is in no line of the declaration: chapter 39 shows where it comes from.

Then a question for you: the court described only the first account, `main`. What can a test of `bank.ledger` state about `petty` from what the court prints, and what can it not?

The next chapter reads the ledger's file of cases as tests.
