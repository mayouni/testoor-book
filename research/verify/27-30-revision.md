# Verification of the revision: chapters 27 to 30

Read: stzlib `_wtt` testoor/tr2-fixes at 60681ec3c; testoor-book main at 88410d3 with Part VI untracked, build/en of
2026-12-03 00:22; haro main 6152918 (the load rule and D56 the same at the pin 854f02b). Nothing run; the shrink steps
worked by hand from testoor_domain.zig. It checked only the claims new since `27-28.md` and `29-30.md`.

| Chapter | Checked | Wrong | Unsupported | Overclaim |
|---|---:|---:|---:|---:|
| 27 | 18 | 1 | 1 | 2 |
| 28 | 20 | 1 | 1 | 1 |
| 29 | 16 | 0 | 1 | 1 |
| 30 | 16 | 1 | 0 | 2 |

What each finding became (2026-12-03):

- 27, "a floor of grade 4 is checked there" (wrong: `testoor property` takes no floor; a floor is read from a run's
  manifest, `run.evidence.floor`, beside the impact record): the floor is said as the manifest's, given to `testoor run`
  (chapter 16), and a gate that asks grade 4 of these tests reads the record of `testoor property` itself.
- 27, the seed "changes when the test sets none" (overclaim: also when `--seed` sets none): both named.
- 27 and 29, the next step for `testoor exhaust` (unsupported: protocol 3 named it for `testoor property` only): the
  step is now written for both in protocol 3 section 4.7 (stzlib 4f6b7fab2).
- 27, "step" and `1 kept`: the step is the part that `Scenario` opens; `kept` is its one claim.
- 27, `Total()` "earns grade 4" from a record that names no function: the question says the record grades the claim
  without naming the function.
- 28, "the first input whose claim is different" (wrong: any run not kept is shrunk): "on which the claim did not hold".
- 28, the condition for the smallest (unsupported, and circular): "in general it need not be the smallest ... Here it is
  the smallest: `[0]`, the only list of the domain simpler than `[-1]`, passes."
- 28, "a test written in Haro that loads nothing": "that loads nothing of Softanza's library".
- 29, "tries every one, and says so" (overclaim: a refuted run writes `false`): "and, when the claim held on each, says so".
- 29, 30 of 36 on 29 November 2026 without a commit: at commit 69474e187 of Softanza's library.
- 30, `"findings": []` (wrong: it holds every finding of `haro check` in the function's lines): "`haro check` reported
  nothing in the function's lines: no error, warning or note".
- 30, "calls are Testoor's to follow" (overclaim): "the checker does not follow a function's calls, and Testoor does".
- 30, the type letter (overclaim: a function's name has none): "the first letter of a variable's name".
- 30, "outside source" meant both what is read and what is changed, where Testoor's record says source and effect: the
  page defines both and says "sources and effects" where it means both; the `0 may` row names the effect.
