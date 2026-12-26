---
id: a-program-in-rust-or-in-another-language
number: 13
title: A program in Rust, or in another language
says: "A test speaks to Testoor with a few short lines that it prints; for Rust, a small tool prints them for you."
status: draft
---

Until now the shop was in Haro. Your program is perhaps in Rust, in Python, in Java, in a language of your company. What can Testoor do for it? I wanted one answer for all of them, so I looked for the one thing that every language can do: print a line of text.

::: figure s13-lines
Whatever the language, a test prints the same short lines, and Testoor reads them.
:::

If you begin the book here, install Testoor and get the examples first: steps 2, 3 and 4 of chapter 2.

## Three kinds of line are enough

Here is a test in Python that uses nothing: no library, no tool. You can read it even if you never wrote Python. `print` writes a line, and `if` chooses which one.

```file three-lines/total_test.py
```

The test prints three lines, between square brackets.

| The line | It says to Testoor |
|---|---|
| `[testoor plan 1]` | I promise one claim |
| `[testoor stop Three prices]` | here begins a step, with its name |
| `[testoor ok their total is 20]` | this claim is true; `fail` in place of `ok` says that it is false |

The first line matters more than it seems. If the test promises five claims and stops after three, Testoor knows that two are missing. Without that promise, nobody would see it.

Testoor also needs to know how to start the test. You write it in a small file, the **manifest**: the list of the tests to run, and how to start each one. If Python is on your computer, run it.

```file three-lines/tours.json
```

```run
> testoor run three-lines/tours.json --prose
KEPT        three-lines/total_test.py  1 stops: 1 kept  …
owned 1 tours, run 1 …
  claims: 1 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

The words are those of the introduction, and Haro had no part in this run. In Haro, `Then` prints these lines for you. In your language, you can write a function that does the same, once, and all your tests use it.

## The shop in Rust

**Rust** is a language made for programs that must be fast and safe. Its programmers build and test their work with **cargo**, a tool that comes with it. If you do not use Rust, read this part without typing: what matters is what Testoor says.

The folder `shop-rust` holds the shop once more. Here are its three functions.

```file shop-rust/src/lib.rs 1-17
```

`u32` is a whole number that is never below zero, and `&[u32]` is a list of them. You know the rest: `total`, `largest`, `receipt`.

A Rust programmer writes small tests at the end of the same file, and larger ones in a folder named `tests`. The shop has both. This is the larger one.

```file shop-rust/tests/customer.rs
```

`assert_eq!` checks that two things are equal, and stops the test when they differ. Nothing here speaks to Testoor, and you will change nothing.

## A tool that prints the lines for you

**cargo-testoor** adds one command to cargo. You install it once.

```text
cargo install --git https://github.com/mayouni/testoor cargo-testoor
```

Then go into the folder of the program. The command `cd` does that, and the commands that follow are typed there.

```run
> cd shop-rust
```

```run err
> cargo testoor manifest --out tours.json
…
cargo testoor: 2 tour(s) from 2 built test program(s)
```

The tool wrote the manifest for you: one tour for the small tests, and one for the file `customer.rs`. Now run them. `--values` asks for what was expected and what came.

```run
> testoor run tours.json --prose --values
KEPT        shop::tests  1 stops: 2 kept  …
DIVERGED    tests/customer.rs  1 stops: 1 kept, 1 diverged  …
    diverged  tests/customer.rs  …
        diverged  the_receipt_of_no_price
            expected: no panic
            got:      index out of bounds: the len is 0 but the index is 0
…
  claims: 3 kept, 1 diverged, 0 unreached, 0 unjudged
…
exit 1
```

Each function marked `#[test]` became a claim, with the name that its programmer gave it. Three are true, and one is not. In Rust, a **panic** is a program that stops because of an error. Here the program asked for the price number 0 in a list that has none. Rust counts from 0, so it is the first price.

Do you recognise it? It is the mistake of the introduction: on a day without a sale, `Largest` takes the first price of an empty list. The language changed, and the same thought led to the same mistake.

## The drawing, and the grades

The **graph** of a program is a drawing of which function calls which (chapter 6). The tool reads your files and writes it.

```run err
> cargo testoor graph --out lines.txt
cargo testoor: 2 files, 3 functions, 4 tests in them
```

```run err
> testoor graph --lines lines.txt --out graph.json
testoor graph: … complete: …
```

With the graph, Testoor gives each function a grade, which says how strong its evidence is (chapter 10). Three of them appear here. `exemplified`: a test ran the function, and that test was kept. `observed`: it ran, but only in a test that was not kept. `named`: no test ran it.

```run
> testoor run tours.json --graph graph.json --ladder --prose
…
  ladder: 1 exemplified, 2 observed, 0 named, of 3 owned
…
```

`total` is `exemplified`. `largest` and `receipt` are only `observed`: the one tour that runs them has a claim that is false. Every function was run, and two of the three still ask for work.

You can also ask which tests to run after a change. It is done as for pytest, and chapter 14 shows it step by step.

## What Haro adds

For a program in Haro, Testoor does more, because Haro lets it go inside the program.

| What you get | Rust and Python | Haro |
|---|---|---|
| the verdicts, claim by claim | yes | yes |
| the graph, the grades up to `exemplified` | yes, with the tool | yes |
| the tests to run after a change | yes, with the tool | yes |
| a rule tried on many inputs (chapter 11) | with other tools, such as Hypothesis in Python | yes |
| mistakes put on purpose (chapter 12) | with other tools, such as cargo-mutants in Rust | yes |

In any other language, the lines that you print give you the first row, the verdicts. I do not ask you to change your language: begin on the program that you have.

## What to remember

- A test in any language speaks to Testoor with three kinds of line: its plan, its steps, and each claim.
- For Rust, `cargo testoor manifest` prepares everything, and your tests stay as they are.
- The verdicts and the grades have the same meaning in every language.

## Try it yourself

Repair the shop. In `shop-rust/src/lib.rs`, let `best` begin at `0` in place of `prices[0]`. Make the manifest again, because Rust must build the program again, then run the tests with the grades.

You should read `4 kept` and `3 exemplified`. If one claim is still false, you ran the old program: make the manifest first.

In chapter 5, the shop makes price cuts, which are below zero, and a search that begins at 0 gives a wrong answer. Why is it right to begin at 0 here? The answer is in one word of the first line of `largest`: `u32`.
