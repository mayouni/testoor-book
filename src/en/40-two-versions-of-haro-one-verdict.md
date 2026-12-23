---
id: two-versions-of-haro-one-verdict
part: 9
number: 40
title: Two versions of Haro, one verdict
subject: every case of a language run on Haro's two builds, which must print the same verdict
says: "Haro's program exists in two builds, one made to run fast and one that checks, as it runs, each index against the size of what it indexes and each number against the size that holds it, and the two must print the same on every sentence; Testoor runs each case on both builds and adds one claim, that the two printed the same bytes, and on Haro's 134 cases every such claim held."
stage:
  built: "with --twin, testoor cases and testoor walk --cases run each case on Haro's program and on its checked build, and add to each case one claim, that the checked build printed the same bytes on its standard output (Testoor's protocol, version 3, section 6.18); Haro's own guard runs every court on both builds at each new version of Haro (Haro's folder, spike/haro_forge.py); every run of this chapter"
  designed: "the same files of cases walked on Haro's builds for two operating systems, Windows and Linux, and their records compared claim by claim (Testoor's protocol, version 3, section 6.18)"
  next: "the gate's evidence stage reading the evidence of a language's cases at the language's refinement points, when a change to the language is proposed (the plan for Testoor on Haro, phase 6)"
status: draft
---

This chapter is about one verdict from two programs. For each language that it declares, Haro, Softanza's programming language, makes a program, the language's court, which accepts or refuses the language's sentences. A sentence is a whole file written in the language (chapter 37). The program `haro`, which runs a court, comes in two builds, a build being the program that a compiler makes from source code: two versions of one program, made from the same commit of Haro's files, one made to run fast and one that checks, as it runs, its indexes into lists and its numbers against the sizes that hold them. A sentence must get the same verdict from both. I show how Testoor, this book's testing framework, runs every case of a language on the two builds and adds one claim to each case, and the count that this gives on Haro's ten files of cases. A case is a sentence with the verdict that its court must give (chapter 38); a claim is a result that a test says the program must give; and Testoor calls one run of a test a tour.

## What is usually done

A program written in a language such as C or Zig is often built in two ways: one with its checks turned off, for speed, and one that checks each index into a list and each number that grows past the size that holds it, which programmers call an overflow. Teams run their tests on the checked build, to find the mistakes it catches, and give the fast one to their users; they seldom test that the two print the same output.

## The principle of this chapter

**Haro's program exists in two builds, one made to run fast and one that checks, as it runs, each index against the size of what it indexes and each number against the size that holds it, and the two must print the same on every sentence; Testoor runs each case on both builds and adds one claim, that the two printed the same bytes, and on Haro's 134 cases every such claim held.**

::: figure ch40-builds
Each case runs on Haro's two builds, and one more claim says that the two printed the same bytes.
:::

## Before the first command

Every command of this chapter goes in a command window, after the sign `>`, which is not typed. The program `haro` is written in Zig, a programming language made for building programs of this kind. From `https://ziglang.org/download/`, download Zig in its version 0.15.2, unpack it, and add its folder to your path, as chapter 9 shows for Haro. Its source is in the folder `vm` of Haro's folder, the copy of Haro's repository that chapter 9 makes, at the commit, the saved state of Haro's files, that chapter 9 checks out. Build both builds from that one commit, so that they differ only in their checks. From `spike`:

```text
> cd ..
> cd vm
> zig build -Doptimize=ReleaseFast -j2
> zig build -Doptimize=ReleaseSafe -j2 -p zig-out-safe
> cd ..
> cd spike
```

`cd ..` goes up to Haro's folder, `cd vm` into the program's source, and the last two commands back to `spike`. `-Doptimize=ReleaseFast` asks for the fast build, which goes to `vm/zig-out/bin`; `-Doptimize=ReleaseSafe` asks for a build that keeps its checks, and `-p zig-out-safe` puts it apart, in `vm/zig-out-safe/bin`; `-j2` lets each build run two jobs at a time. Put the folder of the fast build, `vm/zig-out/bin`, first on your path, as chapter 9 shows, so that `haro` is the fast build of that commit. From `spike`, the checked build is `../vm/zig-out-safe/bin/haro.exe`, or `../vm/zig-out-safe/bin/haro` on Linux.

The commands below run in `spike`, with this book's examples, as chapter 9 leaves it; each run on the page names its day and the commit of Haro's files it ran on.

## One case, two builds

`--twin` names Haro's checked build. With it, `testoor cases` runs each case on both builds, and adds one claim to the case. It prints its lines in the form that Testoor's protocol sets (chapter 17): `[testoor stop ...]` opens a step, a part of the tour, `stop` being Testoor's printed word for a step and not for a halt, and `[testoor ok ...]` gives a claim that held. `…` alone on a line stands for lines left out.

```run err
> testoor cases v23/court_cases.json --twin ../vm/zig-out-safe/bin/haro.exe
[testoor plan 36]
[testoor stop (the language) ledger]
[testoor ok its court ledger_court.haro is in .]
[testoor stop L1 the clean ledger is a sentence: two accounts, one limit]
[testoor ok the first line holds 'ok']
[testoor ok the sentence holds 2 ACCOUNT]
[testoor ok the sentence holds 1 LIMIT]
[testoor ok the checked build prints the same bytes]
…
```

The file of cases is one tour, with one step for its language and one for each case. Its second line is a claim of Testoor's own, that the language's court stands in the folder of the command, written `.`. The tour of the ledger, the bank's language of chapter 37, held 26 claims in chapter 38; it holds 36 now, `[testoor plan 36]`: one more for each of its ten cases, `the checked build prints the same bytes`. The claim compares, byte for byte, everything that the two builds printed for the case on their standard output, the stream on which a program prints its results, and not only the verdict. Chapter 37 shows that output in full for case L1's sentence, eight lines.

## Ten files, two builds

Run every file of cases with both builds, as chapter 38 did with one. `testoor walk` finds every file named `court_cases.json` under the folder, and `--prose` asks for its report as text for a person.

```run
> testoor walk . --cases --twin ../vm/zig-out-safe/bin/haro.exe --prose
KEPT        ./v23/court_cases.json  11 stops: 36 kept  (… s)
KEPT        ./v24/court_cases.json  11 stops: 41 kept  (… s)
KEPT        ./v25/court_cases.json  9 stops: 30 kept  (… s)
KEPT        ./v26/court_cases.json  17 stops: 69 kept  (… s)
KEPT        ./v27/court_cases.json  12 stops: 45 kept  (… s)
KEPT        ./v28/court_cases.json  15 stops: 43 kept  (… s)
KEPT        ./v32/court_cases.json  17 stops: 58 kept  (… s)
KEPT        ./v33/court_cases.json  19 stops: 60 kept  (… s)
KEPT        ./v35/court_cases.json  25 stops: 83 kept  (… s)
KEPT        ./v40/court_cases.json  8 stops: 18 kept  (… s)
owned 10 tours, run 10 (two figures, never summed)
  claims: 483 kept, 0 diverged, 0 unreached, 0 unjudged
…
exit 0
```

Each folder is named for the version of Haro that first made its language, and each line is one tour: its steps are one for the language and one for each case, so the ten tours hold 134 cases among their 144 steps. 349 claims in chapter 38, 483 now: 134 more, one for each case, and every one kept, `kept` being Testoor's word for a claim that held. For each of the 134 cases, the fast build and the checked build printed the same bytes.

## What the claim catches

The checks of the checked build are those of Zig, so the mistakes that they catch are in Haro's program itself, the part written in Zig that reads and runs a court: an index past the end of a list, or a number grown past the size that holds it. Where the checked build halts on such a mistake, the fast build may go on with a wrong value. The checked build then writes the mistake on its error stream, which the claim does not compare, nor does it compare the exit code; but it prints nothing more on its standard output. When it halts before the end of the output, the claim sees the bytes missing from that point on, and fails, naming the case. When the two print the same bytes, the fast build's verdict on that sentence is the checked build's too.

## The choices of the design

Testoor does not compare only the verdicts of the two builds. The claim compares every byte that each printed for the case, its first line and all the lines after it, so a difference in a count or in a word is seen even when both builds accept the sentence.

The claim of the two builds is not a test of its own. It is one more claim of each case, in the same tour, so a case that fails on one build fails in the report beside its other claims.

## The tests behind this chapter

Haro's guard, the test program that Haro keeps in `spike/haro_forge.py`, runs every court of its languages on both builds at each new version of Haro, and its rule is that the two print the same bytes. On Testoor's side, the 195 tests of its core, the main part of its program, which check how a file of cases is read and judged, all passed on 3 December 2026, at commit 756f13669 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, a document of Softanza's library that describes Testoor's records, records in its version 3, section 6.18, a walk of 2 December 2026 on both builds: on an earlier commit of Haro's files, 31ffd05, whose ten files of cases are the same as those of the commit above, the same 483 claims, all kept.

## Where the usual way is better

Running the tests on the checked build alone catches most of what the checks are for, with one run of each case. The claim of the two builds costs a second run of every case, and finds something only when the two print different bytes.

## What is built, what is designed

`--twin`, run above, is built: each case run on Haro's program and on its checked build, with one more claim, that the checked build printed the same bytes. Haro's own guard holds its courts to the same rule.

Designed, and described in Testoor's protocol, in its version 3: the same files of cases walked on Haro's builds for two operating systems, Windows and Linux, and their records compared claim by claim.

The plan for Testoor on Haro, a document of Softanza's library, orders that work in numbered phases. Its sixth phase, the gate of a language, comes next. The gate is the check that a proposed change to a language must pass before it is kept (chapter 2): Haro judges such a change, a refinement of one of the values that the language declares open to change, its refinement points, in five stages, one of which judges the evidence for the change. In the sixth phase, that stage reads the evidence of the language's cases at those points.

## Try it yourself

Chapter 39 saved `my-cases/court_cases.json`, four cases on the ledger's refusals, one of them, R4, expecting the wrong name. Run `testoor cases my-cases/court_cases.json --twin ../vm/zig-out-safe/bin/haro.exe`. How many claims does it hold? The count depends on the cases that the file holds now: four as chapter 39 saved it, five if you added R5 there. Does the claim of the two builds hold on R4, whether or not you corrected it?

Then a question for you: the claim of the two builds compares bytes. In the eight lines that chapter 37 shows for one sentence, which line could differ between two builds without either being wrong, and what would a claim of that line need to say?

The next part takes Testoor to the gate.
