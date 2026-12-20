---
id: proved-by-a-checker
part: 6
number: 30
title: Proved by a checker
subject: a claim that a checker establishes without running the program
says: "Haro's checker proves some claims without running the program, for all inputs: for example, that a line which adds a text to a number fails at every run; it also finds each function whose own lines call an outside source that it knows, such as the clock; a proof that a function always ends is designed, and grade five is the name that Testoor's record gives to such a proof."
stage:
  built: "Haro's checker names as an error, without running the program, a line whose run fails for every input because both its sides show their type, such as a text added to a number (haro check); it marks each function whose own lines print, write a global or call one of sixteen functions that reach outside the program, such as Clock() (haro check --facts); Testoor follows the calls and lists the functions that can make two runs differ, so that a function it lists in neither count reaches none of the sources and effects that the checker names, directly or through its calls (testoor varies); every run of this chapter"
  designed: "in Haro, a function declared total, which the checker proves to end, and one declared with uses, which it proves to touch only the doors that it names (Haro's design, its rulings D56); in Testoor, grade 5, a proof kept with the exact bytes of the code that it proves, the checker's facts its first source (the plan of Testoor's grades, its fifth step)"
  next: "the first proofs of Haro's checker, a function accepted as total and one accepted with no uses, kept by Testoor as grade 5, one field for each function in its graph"
status: draft
---

This chapter is about a claim that a checker establishes without running the program. Haro is the programming language of Softanza, the platform of this book's programs, and Haro's checker is the part of Haro that reads a program without running it. Testoor, this book's testing framework, gives each function a grade, a number from 0 to 5 that says how strong the evidence about it is (chapter 27). Grades 1 to 4 come from runs, in which a claim, a result that a test says the program must give, was true for one input, for many, or for every input inside a limit. I show what Haro's checker establishes for every input at once, and how Testoor uses it; I say which proofs are designed, which means that a document describes them before their code is written; and I give the grade that Testoor's record gives to a proof. An outside source, in this chapter, is anything outside the program that a function reads, such as the clock or a file; an effect is a change that a function makes outside itself, such as printing or starting another program.

## What is usually done

Programmers use proofs every day without calling them proofs. A compiler that refuses to multiply a text by a number, in a language such as Java, proves that no run of the program will do it, for any input; that is what its types are for, the type of a value being its kind, such as a text or a number. Some teams go further and prove what a function does: in Dafny, a programming language made at Microsoft, a function is written with the result that it must give, and the checker proves it for every input; the seL4 kernel, the small core of an operating system, was proved with another checker of proofs, Isabelle, at a cost its authors counted in years of work. Most teams test, and prove nothing beyond what their compiler checks.

## The principle of this chapter

**Haro's checker proves some claims without running the program, for all inputs: for example, that a line which adds a text to a number fails at every run; it also finds each function whose own lines call an outside source that it knows, such as the clock; a proof that a function always ends is designed, and grade five is the name that Testoor's record gives to such a proof.**

::: figure ch30-proof
Haro's checker proves some claims for all inputs without running the program; grade 5 is the name that Testoor's record will give such a proof.
:::

## Before the first command

Chapter 9 prepares the working folder, Haro's folder `spike` with this book's examples, and installs Haro and Testoor in it. This chapter reads the program of the folder `shop`, four functions on a list of prices (chapter 18), and you save two short files in a new folder of the working folder, `proof`. Open a command window in the working folder, and type each command after the sign `>`, without the sign; under each run, the page gives its day and the commit, one saved state of Haro's files, that it used.

## A mistake at every run

Save a function that writes a price as a line of text. `func` begins it and `end` closes it; `return` gives its result; `+` joins two texts. In a file of Haro, the first letter of a variable's name is its type letter, `n` for a number and `v` for a list (chapter 9), and the checker reads it: `nPrice` holds a number.

```save proof/label.haro
func Label(nPrice)
    return "price " + nPrice
end
```

Which input makes it fail? Ask Haro's checker, with `haro check`, before anything runs. In what Haro prints, `…` stands for what the page leaves out: a part of a line, or whole lines.

```run
> haro check proof/label.haro
proof/label.haro
  2:12  error  haro/no-coercion
          text + number — Error (NO_COERCION) the moment this line runs
          In a .haro file a value changes type only when asked: String(x) makes text
          of a number, Number(t) a number of a text. Both sides of this expression
          show their type -- a literal, a type letter, or a call that answers one
          type -- so the run's refusal is certain here.
…
  1 error, 0 warn, 0 perf, 0 note   in 1 file(s)
…
exit: 1
```

| The line | What it says |
|---|---|
| `2:12  error  haro/no-coercion` | line 2, from its twelfth character: a mistake, the rule `no-coercion`, a value changed to another type without being asked |
| `text + number — Error (NO_COERCION) the moment this line runs` | the line adds a text to a number, and fails each time that it runs |
| `Both sides of this expression show their type` | `"price "` is a literal, a text written in the program, and `nPrice` shows its type by its letter |
| `the run's refusal is certain here` | so the failure does not depend on the number given |
| `exit: 1` | `haro check` ends with the exit code 1, the number that it gives back when it found an error |

No test ran `Label()`, and none needs to: for every number given as `nPrice`, this line fails. The checker proved it from the text of the program. `haro check` names the error and gives back 1: a gate that must stop a change on such a mistake reads that number. The correction writes the number as a text first, with `String()`.

```save proof/label_fixed.haro
func Label(nPrice)
    return "price " + String(nPrice)
end
```

```run
> haro check proof/label_fixed.haro
  0 error, 0 warn, 0 perf, 0 note   in 1 file(s)
…
```

No mistake of this kind, for any number.

## A search for what can vary

Chapter 22 used the checker's facts to find what can make two runs differ. Here the same facts are read the other way: which functions do none of the things that the checker looks for. `haro check --facts` writes, for each function, what it found in the function's own lines. Its line `impurity` names what it looks for: a write to a global, a variable of the whole program whose name begins with `$`; printing with `see`; and a call to one of sixteen functions that reach outside the program, among them `clock`, `random`, `fopen`, which opens a file, and `system`, which starts another program, written there in small letters. A function that it marks carries a field `impure` with its reason (chapter 22); a function that it does not mark has none. Ask it about the program of the folder `shop`.

```run
> haro check --facts shop/prices.haro
…
"impurity": "direct only: a function that writes a $global, prints with see, or calls random, clock, date, time, epochtime, read, write, fopen, fwrite, fread, remove, system, eval, loadlib, loadlibfile or input, in its own lines; calls are not followed",
"functions": [
  {"file": 0, "name": "Total", "class": null, "line": 3, "end_line": 10, "findings": [], "calls_static": [], "calls_dynamic": [], "calls_late": [], "compiled": true, "reaches_uncompiled": false},
  {"file": 0, "name": "Largest", …"findings": [], "calls_static": [], …},
  {"file": 0, "name": "Average", …"findings": [], "calls_static": ["Total"], …},
  {"file": 0, "name": "Receipt", …"findings": [], "calls_static": ["Largest", "Total"], …
…
```

| The part | What it says |
|---|---|
| `"impurity": "direct only: …"` | what the checker looks for, in each function's own lines; `calls are not followed`: the checker does not follow a function's calls, and Testoor does (chapter 22) |
| `"name": "Total"` | the function that the line is about; its line has no field `impure` |
| `"findings": []` | `haro check` reported nothing in the function's lines: no error, warning or note |
| `"calls_static": ["Total"]` | the functions that this one calls, read from its text: `Average()` calls `Total()` |

None of the four functions carries `impure`: in its own lines, none does any of the things that the checker looks for. Testoor follows the calls, as chapter 22 shows.

```run err
> testoor varies shop/prices.haro
{"testoor":"varies",…"functions":4,"vary":0,…
testoor varies: 0 of 4 functions can make two runs differ (); 0 may, the facts giving one reason; 0 reach a call by a name built while running; 0 impure functions of the facts not in the graph
```

| The part | What it says |
|---|---|
| `"functions":4,"vary":0` | four functions in the program's graph, Testoor's record of which function calls which (chapter 18), and none that can make two runs differ |
| `0 of 4 functions can make two runs differ ()` | the same, for a person; the brackets hold the count of each kind, by chance or by the clock, and are empty here |
| `0 may, the facts giving one reason` | no function marked for an effect, which may also hide a source, since the checker gives one reason (chapter 22) |
| `0 reach a call by a name built while running` | no function calls through a name that the graph cannot follow |

`0 of 4`, and `0 may`: none of the four functions reaches, directly or through its calls, any of the sources or effects that the checker names. Nothing was run to find this: the checker read each function, for every input at once, and Testoor followed each call. The result rests on two conditions that Testoor's record names (chapter 22): the program's graph holds every call, and the checker gives one reason for each function, the first that it meets, so a function marked because it prints may also read the clock.

It finds only what the checker's list names. A function that reads an environment variable, a named value that a program passes to the programs it starts, with `SysGet()`, is outside that list: Testoor's input file does so, in `TestoorInputText()` (chapter 28), and `testoor varies` does not count it, though the input it reads changes at each run of `testoor property`.

## What a proof says

A proof is a claim established for every input, from the text of the program, without a run. The first result above is a proof of a narrow kind: a line that fails for every input. The second is a search, for every input at once, of the sources and effects that the checker knows. Neither says whether `Total()` adds correctly; tests say that, for the inputs they give, and chapters 27 to 29 grade how many.

Haro's design goes further, with two words written on a function. A function declared `total`, the word and not the function `Total()`, is one that the checker would prove to end: no `while`, loops only over a list or a range known before they start, no function calling itself, and calls only to functions declared `total` too. A function declared with `uses` names the outside things that it may touch, and the checker would prove that it touches no other; with `uses` built, a function that the checker accepts with no `uses` is proved to reach nothing outside the program, and so is every function it calls. Both are designed, decided by Haro's author in Haro's charter, `doc/CHARTER.md` in Haro's repository, ruling D56: a function written that way would carry its proof with it.

Testoor is designed to keep such a proof as grade 5, `proved` (chapter 27): a claim proved for every input, kept with the exact bytes of the code that it proves, so that, once the code changes, the proof no longer counts.

## The choices of the design

Testoor does not check a proof. A proof is a checker's work, Haro's or another prover's; Testoor is designed to keep what the checker established, with the code that it was about, and a proof of other bytes is not kept.

A function is not called proved because its tests passed. Grade 4 tried every input inside a limit; grade 5 needs no limit, and no run gives it.

## The tests behind this chapter

Testoor's own tests check what this chapter says of Testoor, and Haro's own tests, in Haro's repository, check what its checker names. A test of Testoor's core, the main part of its program, checks that Testoor follows the checker's facts along the graph: "the facts followed on the graph: every caller varies, by what, through which chain". All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code.

## Where the usual way is better

In many languages, the compiler's types already prove more than Haro's checker shows here, and every programmer of those languages has them. And Dafny proves what a function computes, where the facts of this chapter find the sources and effects that the checker knows: a proof of a function's result is a larger thing, with a larger cost.

## What is built, what is designed

What this chapter ran is built. With `haro check`, Haro's checker names as an error, without running the program, a line whose run fails for every input because both its sides show their type, such as a text added to a number. With `haro check --facts`, it marks each function whose own lines print, write a global or call one of sixteen functions that reach outside the program. And `testoor varies` follows the calls and lists the functions that can make two runs differ, so that a function it lists in neither count reaches none of the sources and effects that the checker names, directly or through its calls.

Designed means that a document describes a thing before its code is written. In Haro, `total`, which the checker would prove to end, and `uses`, which it would prove to touch only the outside things that it names, are designed, in Haro's ruling D56. In Testoor, grade 5, a proof kept with the exact bytes of the code that it proves, with the checker's facts as its first source, is designed: the fifth step of the plan of Testoor's grades, `base/testoor/TESTOOR_EVIDENCE_LADDER.md` in Softanza's library.

What comes next is the first proofs of Haro's checker, a function accepted as `total` and one accepted with no `uses`, kept by Testoor as grade 5, one field for each function in its graph.

## Try it yourself

Add to `proof/label_fixed.haro` a second function, `Stamp()`, that returns `"at " + String(Clock())`, and run `testoor varies proof/label_fixed.haro`. Which function can make two runs differ now, and which cannot?

Then a question for you: `testoor varies` does not list `Total()`, and its claim held for every list of up to three items of 0 or 1 (chapter 29). Is that a proof that `Total()` adds correctly? Say what is proved, what is tried, what is searched for, and what is none of these.

The next part tests the tests themselves.
