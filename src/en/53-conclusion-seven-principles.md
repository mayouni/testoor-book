---
id: conclusion
part: 12
number: 53
title: Seven principles for the agentic era
subject: the seven principles of the book, what they give the gate of Refinement-Oriented Programming, and why they reach beyond one project
says: "Testing, thought again from the start, gives seven principles, and Refinement-Oriented Programming is built on them. Testoor applies them most fully to a program written in Haro, because Haro checks every sentence and every refinement, and marks what can make two runs differ. When AI agents write the code, the tours are what a person knows about it, the gate acts on their record, and it is still a person who reads the record and decides. That the same principles serve programs in other languages shows that they belong to testing in general, and not to one project."
stage:
  built: "every principle, by the runs and the cases of the part that bears its name (Parts II to VIII); six of the seven at the gate, on refinements that Haro checks (Part X); five of them on a program written in Python, with the Testoor program alone (Part XI)"
  designed: "a person's verdict at the gate, a claim that only a person can judge holding a proposal made with less than full trust until a person has judged it (Testoor's protocol, version 3, section 6.22); a grade of evidence asked for each tier at the gate (chapter 44); the proofs of Haro's checker stored by Testoor as grade 5 (chapter 30)"
  next: "the gate asking, for each tier, a grade of evidence over the functions that a refinement concerns (chapter 44)"
status: draft
---

This conclusion gathers the book into seven principles, and says what they are for. Testoor is the testing framework that the book is about. Softanza is the platform that it was made for, and Haro is Softanza's programming language. The agentic era is the time in which AI agents, programs that write code when a person asks them in ordinary words, write much of the code.

Refinement-Oriented Programming is Softanza's way of programming for that era. In it, a change enters a program only after a gate, a check that keeps the change or refuses it (chapter 2). A change proposed in that way is a refinement. Haro is also a language in which smaller languages are made. A file written in one of them is a sentence, such as a bank's ledger, the list of its accounts and of the limits on them. Each such language has a court, the program that checks its sentences (Part IX).

A test, as Testoor runs it, is a tour, and a claim is a result that a test says must come. Testoor gives each claim a verdict, its judgement on that claim, and writes a record of every run, a text and a file that say what happened.

**Testing, thought again from the start, gives seven principles, and Refinement-Oriented Programming is built on them. Testoor applies them most fully to a program written in Haro, because Haro checks every sentence and every refinement, and marks what can make two runs differ. When AI agents write the code, the tours are what a person knows about it, the gate acts on their record, and it is still a person who reads the record and decides. That the same principles serve programs in other languages shows that they belong to testing in general, and not to one project.**

## The seven principles together

Each principle came from asking again a question that testing tools usually settle by habit. Here they are in the order of the book, each with the habit that it replaces and one thing that the book shows.

| The principle | The habit that it replaces | What the book shows |
|---|---|---|
| Read the tests, do not rewrite them (Part II) | a new testing tool asks for the tests to be written again in its own way | Softanza's library writes its tests in three ways, and Testoor reads all three as tours (chapter 10); a team's oldest Python tests run unchanged on its first day (chapter 50) |
| Say exactly what happened (Part III) | a test passed or failed | five verdicts on a claim: true, a different result, not reached, could not be judged, waiting for a person (chapter 13); a test that makes no claim is never counted as passed (chapter 50) |
| See the program as a graph (Part IV) | a percentage of the lines that the tests ran | the graph, the program's functions and the calls between them, selects the tours that run a function that a change touches; when the graph cannot follow every call, every tour is selected (chapter 21) |
| Write down what changes between two runs (Part V) | a test that fails once and passes the next time is run again until it passes | Haro's checker marks each function that reads the time or chooses at random (chapter 22); a test that sets its clock, and its seed, the number that starts its random choices, is no longer listed (chapter 26) |
| Grade the evidence (Part VI) | every passing test counts the same | six grades, numbered 0 to 5, from a function that is only listed to a claim proved for all inputs, and runs that reach grade 4 (chapters 27 to 29); the first list of numbers on which a claim is false, made smaller step by step (chapter 28) |
| Test the tests (Part VII) | whether the tests would find a mistake is asked only for the costliest code | a mistake put on purpose into a copy of the program: a tour whose claims all stay true has not found it (chapter 31); Testoor's own verdicts compared, each time its tests run, with verdicts that a person decided (chapter 33) |
| Keep a person's verdict (Part VIII) | a person listens or looks before a release, and the tests' record says nothing of it | a person's verdict written in the record, with the person's name and words (chapter 35); four mistakes in sound, one of them speech that played at twice its speed, found by a person who listened while the tests passed (chapter 36) |

Read together, the seven say one thing: a test is evidence, and evidence must say what it shows, how it was made, and how strong it is.

::: figure concl-principles
The principles give the gate its record, and a person decides; Haro applies them most fully, and any language the first five.
:::

## What the gate gets

A gate decides with the evidence that it reads. Each principle makes that evidence say more. Part X shows six of the seven at work on a bank's ledger, the sentence that the book follows from chapter 2.

- **The tests that exist.** The gate runs the tests that it is given as they are, and never rewrites them (Part II).
- **A record that says what happened.** Where a mistake would cost much, a claim that could not be judged is enough to refuse an AI agent's refinement (chapter 44).
- **The graph.** It helps find the tours that a refinement concerns. The program's authors list the functions that read the value that the refinement changes; the graph adds the functions that call them; the tours that name one of them run (chapter 42).
- **The same run again.** Each refinement that is kept carries the record of its run and the seed of that run, so the same evidence can be run again, and the refinement undone (chapter 43).
- **More evidence where it matters.** A team asks more of a refinement on a costly value, and of one that an AI agent proposes: every claim true (chapter 44).
- **A gate that is itself tested.** Haro's own cases for refinements, one refused and one kept and then undone, run as a tour (chapter 41).

A person's verdict, the seventh principle, enters the record of a run that is given the people's verdicts (Part VIII). Its place at the gate is designed, as the last section says.

So Refinement-Oriented Programming depends on the seven principles. A gate that reads a record with two words, passed and failed, can keep a change that no test checked. A gate that reads Testoor's record can name the claim, the function and the evidence that decided.

## Why Haro does more

Testoor works on a program in any language that can print a line. On a program written in Haro it applies the principles most fully, because Haro knows three things about a program, and says them.

- **Haro checks every sentence and every refinement.** A language's court accepts a sentence, or names the rule that refuses it (chapters 37 and 39). A refinement is checked in the same way before any tour runs (chapter 41).
- **Haro marks what can make two runs differ.** Its checker, a program that reads code without running it, marks each function that reads the time, chooses at random, or reads from outside the program (chapter 22).
- **Haro gives the graph.** For a program written in Haro, Haro lists the functions and the calls that its compiler finds, and Testoor finds by itself which functions each tour runs (chapters 18 and 19).

For a program in another language, a team writes two small files that give Testoor the graph and what each test runs. Testoor then does what Parts II to IV show, gives the grades of chapter 27, and records the seed of each run (chapter 49).

## A person reads, and decides

When AI agents write the code, no person reads every line (chapter 1). What a person knows about the program is then what its tours show: which claims are true, which functions ran, and at which grade. The gate acts on that record, and the record is written for a person to read.

- The verdicts are the same for a person, a program and an AI agent: one small program gives them all (chapter 17).
- When a claim is false, Testoor lists the functions to suspect. For a function that no tour runs, it drafts a test of six lines, which holds no claim until a person writes one (chapter 47).
- A person who decides reads one page with four questions, and asks the team what the page does not say (chapter 52).

What Testoor prepares changes no verdict. The decision is a person's.

## Beyond one project

Testoor was made for Softanza. Part XI tests one program that has nothing of Softanza in it, written in Python, with the Testoor program alone, and the first five principles are at work in it. The team's old tests run as they are. Testoor gives the same five verdicts and the same record, with the seed of each run. The graph comes from a small tool of the team, and the grades from what the tests run. A floor, the least evidence that a run must give, refuses a change to the code that handles money until a claim about that code is true (chapter 50). The report is the same page (chapter 52).

What Haro adds is help in applying the principles: the graph without a tool, the functions that can make two runs differ found in the code, the inputs of a claim chosen by Testoor, and mistakes put in on purpose (chapter 49). The principles themselves are the same in both languages. That is why the book calls them principles of testing, and not the habits of one project.

## The book, tested the same way

Every example in this book is a claim of a tour that Testoor ran (chapter 34). On 20 December 2026, the book's 203 commands printed what its pages show, on Haro v0.86 with Haro's files at commit 854f02b, and with Testoor built from Softanza's library at commit cf63db163. The record `data/book-run.json` keeps the SHA-256 of both programs. The book applies the sixth principle, test the tests, to itself: its pages are tested, as its programs are.

## Three sentences for three readers

The book's cover carries three sentences: read the tests, name the paths, grade the evidence. A tour's path is the functions that it runs. The introduction named three kinds of readers, and each one can take one sentence.

| If you are | Your sentence | Where the book shows it |
|---|---|---|
| The person who writes programs | Read the tests: keep the tests that exist, make each say what it claims, and let Testoor run them as tours | Parts II and III |
| The person who checks programs, or the code that an AI agent wrote | Name the paths: ask which functions a change reaches, which tours pass through them, and which function no tour runs | Part IV |
| The person who decides | Grade the evidence: ask for a grade over what a change reaches, and for a higher one on the code where a mistake costs most | Part VI, chapters 50 and 52 |

The fourth reader, an AI agent, reads the same record as the other three. Its refinements meet the same rules, and stricter ones where a mistake would cost much (chapter 44).

## What is built, what is designed

Each principle is built, and its part shows it; so are the gate of Part X and the work on Python of Part XI.

Three things that this conclusion names are designed, which means that Testoor's documents describe them and that they are not built. A person's verdict at the gate: a claim that only a person can judge will hold a proposal made with less than full trust until a person has judged it. A grade of evidence asked at the gate for each tier, where the gate asks today that every claim be true (chapter 44). And the proofs of Haro's checker, stored by Testoor at the highest grade, grade 5 (chapter 30). The grade for each tier is the next part of the gate to be built.

Begin where chapter 9 begins: with one test that you already have, run as a tour, and the record of what happened.
