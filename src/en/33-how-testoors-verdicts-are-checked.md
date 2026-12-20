---
id: how-testoors-verdicts-are-checked
part: 7
number: 33
title: How Testoor's verdicts are checked
subject: the verdicts of Testoor itself, stored once and judged again at each run of its tests
says: "Testoor's verdicts on a set of tests, whose right verdicts a person decided, are stored; each time Testoor's own tests run, it judges the same tests again and compares its new verdicts with the stored ones, so a change to Testoor that alters one verdict is seen at the next run of its tests."
stage:
  built: "Testoor's stored cases in Softanza's library, 136 files of expected output, judged again and compared byte for byte each time its tests run, with a test that compares Testoor's own reading rules for Haro with the rules stored in its newest Haro case (base/testoor/golden); testoor golden, which judges the cases of any folder again and prints the first line where each differs (Testoor's protocol, version 3, section 6.21); every run of this chapter"
  designed: "a second judge, written in another language, compared with the same cases: the same inputs must give the same bytes, in any language (base/testoor/golden/README.md)"
  next: "a stored case whose tour ends with the exit code 1 and prints no ending text, with the verdict a person decides for it (Testoor's protocol, version 3, section 6.21)"
status: draft
---

This chapter is about how Testoor's judge is checked. Testoor, this book's testing framework, calls one run of a test a tour; a claim is a result that a test says the program must give; and Testoor's judge, the part of Testoor that reads what a tour printed, gives each claim a verdict, and each tour a line that sums them up, or that says how the tour ended when it did not finish (chapter 13). A mistake in the judge could give wrong verdicts on any program it tests. I show one stored case, a tour's output kept with the verdict that a person decided for it; how Testoor judges it again and compares; and what happens when one of the rules that the judge reads with is taken out.

## What is usually done

Programmers often test a program whose output is long and exact against output stored once: the test runs the program, compares what it printed with the stored copy, and fails on any difference. The stored copy is called a golden file, or a snapshot, and tools such as Jest, for programs written in JavaScript, and insta, for Rust, keep them. The person who first stores the output must read it and judge it right, and a snapshot stored without that reading keeps a mistake just as it keeps a right result.

## The principle of this chapter

**Testoor's verdicts on a set of tests, whose right verdicts a person decided, are stored; each time Testoor's own tests run, it judges the same tests again and compares its new verdicts with the stored ones, so a change to Testoor that alters one verdict is seen at the next run of its tests.**

::: figure ch33-golden
Testoor judges stored cases again each time its own tests run, and a change that alters one verdict is seen.
:::

## Before the first command

Your working folder is the one of chapter 9, Haro's folder `spike` with this book's examples; Haro is Softanza's programming language, and Softanza the platform of this book's programs. This chapter uses two folders of the book's examples, `golden` and `golden-changed`: each contains the same case, one of Testoor's stored cases, copied byte for byte from Softanza's library, the collection of ready-made code that holds Testoor's own code. You keep the first as it is, and change the second. Type each command after the sign `>`, without the sign, in a command window opened in the working folder. Under each run, the page gives its day and the commit it used, a commit being one saved state of Haro's files; `exit:` gives the exit code, the number that a command gives back when it ends, when it is not 0.

## A stored case

This case is a folder of five files: what a tour printed, `output.txt`; how it ended, and the rules it was read with, `meta.json`; what Testoor read in the test before it ran, `record.json`; and the verdict that a person decided, written twice, as data in `expected.json` and as text for a person in `expected.txt`. Other cases contain a graph record as well (chapter 18). Read what this tour printed. The page numbers each line, as a program for editing text does; in the file, each line begins with the time at which it was printed, in milliseconds, set to multiples of 250 when the case was made, so that the verdict never depends on a clock.

```file golden/H7_a_reported_error_is_not_a_break/output.txt
```

The tour checked an operation written in three ways, as chapter 32 does. Its first claim was true, `[PASS]`. Its second claim, that the three ways raise no error, was not: `[FAIL]`, and under it the two lines that `Then` prints for a claim whose result was different (chapter 14), the result expected and the result got. The result got was the text of an error, `Error (R20)`. Now read the verdict that a person decided for it.

```file golden/H7_a_reported_error_is_not_a_break/expected.txt
```

`DIVERGED`: one claim kept, one diverged, and the tour finished. `triples_narrated.haro` is the file of the tour that the case was made from; `1 stops` counts its steps, `stops` being Testoor's word for the parts that `Scenario` opens; and `seed 5` is the starting number of its random choices (chapter 24). The error's text is the result of a claim, printed under that claim; the tour itself did not break.

## The rules for reading a tour

How Testoor reads a tour of a language is a set of rules, which the case's files call its `face`. The case stores the rules that its tour was read with, in `meta.json`.

```file golden/H7_a_reported_error_is_not_a_break/meta.json
```

| The part | What it says |
|---|---|
| `"exit":1`, `"hung":0`, `"stderr":""` | the tour ended with the exit code 1, was not stopped for running too long, and printed nothing on its error stream |
| `"wall_ms":1380`, `"seed":5`, `"unreadable":0` | the run took 1.38 seconds, its seed was 5, and Testoor could read the test's file |
| `"verdicts":"THEN "` | a line that begins with `THEN `, after its blanks, is a claim's line |
| `"ignore":"THEN  "` | a claim's line, which `Then` prints as `THEN` followed by two blanks, is not read for the way the tour ended |
| `"detail":["expected: ","got: "]` | nor are the lines that begin with `expected: ` and `got: `: they are details of a claim |
| `"endings":[…]` | the texts that say how a tour ended: `Haro refused this statement` and `Error (R` say that it broke, `TOTAL: ` that it finished |

To decide how a tour ended, the judge reads every line that these rules leave, and what the tour printed on its error stream, and looks for the texts of the endings in their order: the first that it finds names the ending. When it finds none, an exit code other than 0 says that the tour broke. This tour printed `TOTAL: ` on its last line, and `Error (R` only inside a line `got:`, which the rule `detail` leaves out: so it finished, whatever its exit code. Testoor's reading rules for Haro have held the rule `detail` since 29 November 2026, when this case was stored with it (Testoor's protocol, the document that describes its records, version 3, section 6.12).

## The case, judged again

`testoor golden` judges each case of a folder again, as Testoor judges any tour, and compares its verdict with the stored one: first `expected.txt`, then `expected.json`. The word after `golden` is the folder.

```run err
> testoor golden golden
SAME     golden/H7_a_reported_error_is_not_a_break
testoor golden: 1 case(s): 1 the same as their stored verdict, 0 different
```

`SAME`: today's judge gives the verdict that the person decided.

## A rule taken out

Save the `meta.json` of the second copy without the rule `detail`.

```save golden-changed/H7_a_reported_error_is_not_a_break/meta.json
{"exit":1,"hung":0,"stderr":"","wall_ms":1380,"seed":5,"unreadable":0,"face":{"name":"haro","ignore":"THEN  ","endings":[["Haro refused this statement","broke"],["Error (R","broke"],["TOTAL: ","finished"]],"verdicts":"THEN "}}
```

```run err
> testoor golden golden-changed
DIFFERS  golden-changed/H7_a_reported_error_is_not_a_break  expected.txt, line 1
  stored: DIVERGED    triples_narrated.haro  1 stops: 1 kept, 1 diverged  seed 5  (1.38 s)
  now:    BROKE       triples_narrated.haro  1 stops: 1 kept, 1 diverged  seed 5  (1.38 s)
testoor golden: 1 case(s): 0 the same as their stored verdict, 1 different
exit: 1
```

| The line | What it says |
|---|---|
| `DIFFERS … expected.txt, line 1` | the verdict that Testoor gives now differs from the stored one, from the first line of the text for a person; `testoor golden` prints the first line that differs |
| `stored: DIVERGED …` | the verdict that a person decided |
| `now:    BROKE …` | the verdict that Testoor gives with the rule taken out: `Error (R`, in the line `got:`, comes before `TOTAL: ` in the endings, so the tour broke |
| `exit: 1` | a case differs |

The counts are the same, one claim kept and one diverged, since both claims printed their lines; what changed is how the tour ended, and `BROKE` takes the place of the verdict at the head of the line.

## Testoor's code, checked against the case

The run above changed the rules stored in the case, not Testoor. Testoor's code is checked against the case in two ways. A test of Testoor's core, the main part of its program, compares the reading rules for Haro written in Testoor's code with the rules stored in this case, so the code losing the rule `detail` fails that test. And the judge's code, which turns the lines and the rules into a verdict, judges every stored case at each run of Testoor's tests: a change to it that alters one verdict shows as a case that differs.

## The choices of the design

Testoor stores no verdict that no person read. The first cases' expected files were written by an earlier version of the judge, and a person checked each with what the case was meant to show; the cases of version 2 of the protocol were written by hand from the protocol before any code. So says the golden harness, the part of Testoor's tests that reads the stored cases. A case whose verdict nobody read would keep the judge to its own mistakes.

A case holds none of the judge's code. A case contains what the tour printed, the rules it was read with, as data, and the verdict, so the judge can be written again, in another language, and compared with the same cases.

## The tests behind this chapter

Testoor's own tests are this chapter's subject. Each time they run, the golden harness judges every case of `base/testoor/golden` in Softanza's library and compares 136 files of expected output, byte for byte. All 195 tests of the core passed on 3 December 2026, at commit 756f13669 of Softanza's library, among them the test that compares Testoor's reading rules for Haro with this case's. Testoor's protocol, in its version 3, section 6.21, records eight one-line mistakes put on purpose into the file of Testoor's judge, one at a time, on 3 December 2026: all eight were found, seven by the stored cases, each making 2 to 74 of the 136 stored files differ, and the eighth, a tour that ends with the exit code 1 and prints no ending text read as finished, by another test of the core.

## Where the usual way is better

A snapshot tool stores and compares the output of any program, and updates every stored file with one command when a change is meant. Testoor's cases contain what its commands must write, and a person writes or reads each new case's expected files, which is slower than a command that stores whatever the program printed.

## What is built, what is designed

Testoor's stored cases are built, 136 files of expected output judged again and compared byte for byte each time its tests run, with a test that compares Testoor's own reading rules for Haro with the rules of its newest Haro case; so is `testoor golden`, run above, which judges the cases of any folder again and prints the first line where each differs.

Designed, in this book, means described in a document before any code is written. A second judge, written in another language and compared with the same cases, is designed: the cases' own description, `base/testoor/golden/README.md` in Softanza's library, says that "the same inputs must give the same bytes, in any language".

Next comes a stored case whose tour ends with the exit code 1 and prints no ending text, with the verdict a person decides for it: of the eight mistakes above, it is the one that the stored cases did not find.

## Try it yourself

Write that case by hand, in `golden-changed`. Copy the folder of the case into `golden-changed` under a new name, `H8_exit_code`; put back the rule `detail` in its `meta.json`; in its `output.txt`, keep only the first line, the one at the time 250, so that the tour prints its scenario and nothing else; and write in its `expected.txt` the verdict that you believe a person should decide. Run `testoor golden golden-changed`, and read where Testoor's verdict and yours differ.

The next chapter prints the record of Testoor's run of this book.
