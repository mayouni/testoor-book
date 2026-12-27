---
id: introduction
number: 0
title: What a test says
says: "Testoor is a free program that runs your tests and tells you exactly what they show; you meet it on a small shop."
status: draft
---

Testoor is a free program that runs your tests and tells you exactly what they show. In this introduction I show you one test and one run, and we read together what Testoor says about it. Then I tell you where Testoor comes from, how this book is made, and on which page you should begin.

One small shop goes with us from the first page to the last. It is a **program**: a text, called code, that a computer follows. This one is written in Haro, a programming language that reads almost like English. Here is how it begins.

```file shop/shop.haro 1-9
```

This is a **function**: a piece of code with a name, to which you give something, and which gives you back a result. You give `Total` some prices, and it gives you their total.

Read it slowly. `func` begins the function, and `vPrices` is the list of prices that it is given. The first letter of a name says what it holds: `v` for a list of values, `n` for a number, `t` for a text, `b` for true or false. The total starts at 0. Then, `for` each price in the list, the price is added to the total. `return` gives the total back, and each `end` closes what was opened above it. A line that begins with `#` is a note for people, and the computer ignores it.

Two more functions follow in the same file. `Largest` finds the largest of the prices, and `Receipt` writes one line for the customer, with both numbers.

```file shop/shop.haro 11-23
```

In `Largest`, `vPrices[1]` is the first price of the list: Haro counts from 1. And in `Receipt`, `String` turns a number into text, so that it can be joined to other words with `+`. The sign `>` between two numbers means "is larger than".

## A test makes claims

How do you know that this program is right? You try it on prices whose results you know. That is what a **test** does: it is a second small program that runs the first one and checks its results.

```file shop/shop_narrated.haro
```

The first two lines bring in the shop, and the functions that a test is written with. `Scenario` names a situation. `Then` makes a **claim**: it says what must be true. Each claim has three parts: its text, the result that the program gives, and the result that you expect.

This test makes four claims: two about three prices, and two about a shop where nothing was sold.

## One run

To run the test, you type one line in a command window, the window where you start a program by typing its name. On Windows it is called PowerShell, and on Linux it is called Terminal. In this book, such a line is printed after the sign `>`, and what the program prints comes under it. For now, only read: you install Testoor in chapter 2.

```run
> testoor walk shop --prose
BROKE       shop/shop_narrated.haro  2 stops: 3 kept, 1 unreached  …
    unreached  No price at all  …
        unreached  its largest is 0
…
exit 1
```

`testoor` is the program, and `walk shop` asks it to run every test in the folder `shop`. `--prose` asks for a text that a person can read.

Now read it with me, one line at a time.

- **`BROKE`**: the test stopped before its end.
- **`2 stops`**: the test has two steps, its two scenarios. A stop is Testoor's word for a step, as a visitor stops at a place.
- **`3 kept`**: three claims were true.
- **`1 unreached`**: the run did not reach one claim, and the lines below name it. In the scenario "No price at all", it is the claim "its largest is 0".
- **`exit 1`**: Testoor ends with a number that other programs can read. It is 0 when all went well, and 1 here.

A `…` marks what this page leaves out, such as the time of the run, which changes every time.

::: figure s00-claims
One test, four claims. The program stopped on the fourth, and Testoor says so instead of calling the whole test a failure.
:::

What stopped the program? `Largest` begins by taking the first price of the list. When nothing was sold, the list is empty: it has no first price, and the program stops there.

Many testing tools would report one failed test, and you would have to look for the rest yourself. Testoor says more: three claims are true, one was never reached, and here is its name. A test tells you several things at once, and you should be able to read each of them. That is the idea of the whole book.

## Where Testoor comes from

Testing has its habits, and one of them is to reduce a test to a single word: passed, or failed. I wanted to think about it again from the beginning. What does a test claim? What did it really run? How far can I trust it?

The need was real. **Softanza**, the platform that Testoor belongs to, has a large library of code, and that library had to be tested. A platform is software that other software is made with. Testoor was born from that work, and it serves any program, in any language.

**Testoor** is named after Testour, a village in the north of Tunisia, built by families who came from Andalusia. The picture on the cover shows it. The hands of the clock of its Great Mosque turn backwards, and it tells the right time. Testoor also goes backwards: when a run is over, it returns to each claim, one by one, and tells you what was true.

**A tour** is a test as Testoor runs it. A test passes through some of your functions, as a visitor passes through some streets of a town. Chapter 7 shows you that path as a drawing.

**Haro** is Softanza's programming language, and most examples of this book are written in it. You do not need to know it: each new word is explained where it first appears.

## The five parts, and where to begin

::: figure s00-parts
The five parts of the book. Each one answers a question that the part before it leaves open.
:::

Testoor works with the tests that you already have, in Haro and in other languages. pytest is the tool that most Python programmers run their tests with. Find yourself in this table. If you begin with another chapter than the first, install the two programs with chapter 2 before you type a command.

| You are | Begin with |
|---|---|
| New to testing | This introduction, then every chapter in order |
| A Python programmer who uses pytest | Chapter 1, then chapter 14, then chapters 4 to 8 |
| A programmer in Rust or another language | Chapter 1, then chapter 13, then chapters 4 to 8 |
| The person who decides whether a program is ready | Chapters 1, 4, 10 and 16 |

Every command that is printed after the sign `>` was run on the day the book was made, and what you read under it is what the program printed. At the end of each chapter you will find three lines to remember and one exercise. Do the exercise before you go on. It takes a few minutes, and nothing is better than practice.

The first chapter asks why tests matter more today than ever: much of the code is now written by programs.
