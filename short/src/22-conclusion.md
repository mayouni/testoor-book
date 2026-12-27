---
id: conclusion
number: 22
title: Seven principles
says: "Seven sentences to keep from this book, whatever the language of your program and whatever tool you use tomorrow."
status: draft
---

We began with a small shop that stopped on a day without a sale, and with four claims about it. You have learned commands, words and grades since then. You may forget most of them, because the commands are in these pages when you need them. Keep seven sentences. They are the reasons behind all the rest, and they do not depend on Testoor.

::: figure s22-principles
The seven principles in the order of the book. The first six make the evidence good. The seventh says who decides with it.
:::

## 1. Read the tests, do not rewrite them

The tests that you have contain years of knowledge about your program. A new tool should learn to read them, and not ask you to write them again. You saw Testoor read a story, a list of checks and notes in the code (chapter 3), then a program in Rust (chapter 13) and a set of pytest tests (chapter 14), and none of them was written again.

## 2. Say exactly what happened

*Passed* and *failed* are two words for a richer truth. A claim can be true, or different. It can also be a claim that the run did not reach, or passed over, or left for a person (chapter 4). Each of these asks something else of you, and a claim without an answer is not a claim that is true.

## 3. See the program as a graph

A function rarely works alone. Draw who calls whom, and you see what a change can reach (chapter 6), which functions each test runs (chapter 7), and which tests to run again (chapter 8). A percentage told you how much was tested. The drawing tells you *what* was not.

## 4. Write down what changes between two runs

A program that uses the time or chance can change its answer, and nothing in the answer tells you why. Let the test say what time it is, and which random numbers will come (chapter 9). Then a mistake that you have seen once can be seen again, and you can repair it.

## 5. Grade the evidence

One example, two hundred lists and a proof do not have the same weight. Give each one its name (chapters 10 and 11), and ask for more where a mistake costs more. A run in which all is true can still be too weak for the change that it must judge.

## 6. Test the tests

A test that never says no may be blind. Put a mistake into a copy of the program and see who notices (chapter 12). When somebody changes a test, look at the claims that have gone (chapter 19). And test what must be refused (chapter 21).

## 7. Keep a person's verdict

Some questions have no number for an answer. Is this receipt clear? Is this bell pleasant? The answer of a person is evidence too, when it has a name, a date and words (chapter 21). And when all the evidence is there, a person decides what to do with it (chapter 20).

## What the seven are for

Agents now write a large part of the code, and they will write more. And one day, somebody will ask you whether you are sure of your program. "I have read everything" will no longer be a possible answer.

You will be able to say something better. *This is what we claim. This is what ran. This is how strong the evidence is, and these are the two places where we have none. Every change was checked before it was kept, and those that matter most carry their author and their reason. And here is what we decided ourselves.*

This is what Softanza calls Refinement-Oriented Programming: a program that grows by changes that are written down, checked, and easy to undo. With the seven principles, the gate decides on good evidence.

> The agent proposes, the tests answer, and a person decides.

## Your first morning

Do not begin with a plan. Take one test that you already have, and run it with Testoor: chapter 3 shows how for Haro, chapter 13 for Rust and other languages, and chapter 14 for pytest. Read the answer slowly: how many claims, and what became of each one. Then ask which function no test runs (chapter 7), and what it does for the people who use your program.

You may well find something. This small shop has fewer than fifty lines, and it was hiding three mistakes: a day without a sale, an average that stopped on the prices 4, 10 and 6, and points for money that nobody paid.

When you want to go further, the book online, *Testoor*, has 52 chapters: how each part works, what was measured, and the larger example of a bank. It is free to read at `mayouni.github.io/ayouni/books/testoor/en/`.

The clock of Testour turns backwards, and it tells the right time. After each run, turn back too, and look at what was really true. Then go forward.
