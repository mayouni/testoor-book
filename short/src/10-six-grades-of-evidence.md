---
id: six-grades-of-evidence
number: 10
title: Six grades of evidence
says: "Each function gets a grade, from a function that no test runs up to a claim proved for every input. You ask for a higher grade where a mistake costs more."
status: draft
---

Take two functions of a shop. One was run once, by a test that was looking at something else. The other was tried on two hundred lists of prices. In most reports, both are "tested". I wanted Testoor to show the difference, so it gives each function a grade, and you decide which grade is enough.

::: figure s10-ladder
The six grades, from the weakest to the strongest. A test like those of Part I gives the third one.
:::

**Evidence** is what a run shows about your program. It is what a judge looks at before deciding, and the word has the same meaning here.

## The first three grades

The folder `graded` has the shop and three tests. Make the copy that tells where it goes, then run it, as in chapter 7.

```run err
> testoor probe graded --into graded-probed --out graded.graph.json
…
```

```run
> testoor walk graded-probed --graph graded.graph.json --ladder --prose
KEPT        graded-probed/largest_narrated.haro  1 stops: 1 kept  …
DIVERGED    graded-probed/receipt_narrated.haro  1 stops: 0 kept, 1 diverged  …
    diverged  The receipt of three prices  …
        diverged  it gives the total only
KEPT        graded-probed/total_narrated.haro  1 stops: 1 kept  …
…
  ladder: 2 exemplified, 1 observed, 1 named, of 4 owned
…
exit 1
```

Four functions, and three different grades:

| Grade | What it says | Here |
|---|---|---|
| `named` | the function exists, and no test ran it | `Average` |
| `observed` | it ran, but only in tests that were not kept | `Receipt` |
| `exemplified` | a test ran it, and all the claims of that test were true | `Total`, `Largest` |

Testoor sometimes prints the grade as a number. It counts from 0, for `named`, so `exemplified` is 2, and the highest grade is 5.

`Receipt` did run, from its first line to its last. But the only test that ran it says that something is wrong, so its grade stays low.

## The three grades above

**`exemplified`** contains the word *example*, and it says no more than that: `Largest` is right for 4, 10 and 6. What about the other lists of prices?

- **`generalised`**: the claim was true for many inputs, which Testoor chose. An **input** is what you give to a function, here a list of prices.
- **`exhausted`**: the claim was true for every input inside a limit that you set, for example all the lists of three prices from 0 to 2.
- **`proved`**: the claim is true for every input, and a program called a checker established it by reading the code.

Chapter 11 gives you the first two. For the third, you need to see what a checker does, so here is a small function that writes a label.

```file label/label.haro
```

Haro has a checker of its own. It only reads the file.

```run
> haro check label/label.haro
label/label.haro
  2:12  error  haro/no-coercion
          text + integer — Error (NO_COERCION) the moment this line runs
…
```

`2:12` is the place: line 2, character 12. A text and a number cannot be joined with `+`, so this line stops the program for every total that you will ever give it. You could try a thousand totals and learn nothing more. Here the checker found a mistake. When it establishes in the same way that a claim is true for every input, the grade is `proved`.

The repair is `"total " + String(nTotal)`: the number becomes a text, and it is the total that the function receives, in place of 20.

## Ask for the grade that you need

Must every function be proved? No! It would cost you weeks for a function that writes a title. Ask for more where a mistake costs more: money, health, a person's data.

You write this demand in a file, and Testoor applies it. Here is the one of our shop.

```file graded/money.json
```

It is written in JSON, a common way of writing data for programs. Read only the second line. `min_grade` is the lowest grade that you accept, here `exemplified`. `"over": "impact"` applies it to the functions that a change reaches, the ones of chapter 8. Below, `tours` lists the tests to run, `total` and `largest`.

Someone changes `Average`. First write down what the change reaches, then run the tests under the demand.

```run err
> testoor impact graded.graph.json --changed Average > average.impact.json
…
```

```run
> testoor run graded/money.json --graph graded.graph.json --impact average.impact.json --prose
KEPT        graded-probed/total_narrated.haro  1 stops: 1 kept  …
KEPT        graded-probed/largest_narrated.haro  1 stops: 1 kept  …
owned 2 tours, run 2 …
  claims: 2 kept, 0 diverged, 0 unreached, 0 unjudged
…
  evidence: NOT MET -- Average is named, below the floor's min_grade exemplified; …
…
exit 1
```

`NOT MET` means that the demand is not satisfied. The word `floor` is Testoor's name for the demand: a level below which you do not go. `Average` is below it.

Look at this run carefully. Every claim is true, and Testoor still answers `exit 1`, the number that says no. The two tests are fine, but neither runs the function that changed. In chapter 1, this is the answer that we needed for the receipt.

> A run where all is true can still be too weak for the change that it must judge.

## What to remember

- Testoor grades the evidence of each function: `named`, `observed`, `exemplified`, `generalised`, `exhausted`, `proved`.
- An example gives `exemplified`, in the middle of the six. It is enough for many functions, and you choose where to ask for more.
- With `min_grade`, a run says no when a changed function has less than the grade that you asked for.

## Try it yourself

Make the demand satisfied. Copy `market/average_narrated.haro` into the folder `graded`, delete the folder `graded-probed`, and make the copy again with the first command of this chapter.

Then add your test to `graded/money.json`, on a new line after the one of `largest`. Write it yourself, on the model of the two others, and compare:

```text
   {"file": "graded-probed/average_narrated.haro", "cwd": "graded-probed", "argv": ["haro", "average_narrated.haro"]}
```

Two tests are separated by a comma, so the line of `largest` now ends with one. Write down the impact again, and run the last command. You should read `evidence: met` and `exit 0`. If Testoor says that it cannot read the file, look at the commas: one between two tests, and none after the last. If you still read `NOT MET`, the copy is the old one: delete it and make it again.

`Average` now has the grade `exemplified`, for the prices 4 and 6. Keep these two numbers in mind, because the next chapter tries others.
