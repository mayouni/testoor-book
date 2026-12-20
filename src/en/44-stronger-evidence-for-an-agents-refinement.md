---
id: stronger-evidence-for-an-agents-refinement
part: 10
number: 44
title: Stronger evidence for an agent's refinement
subject: the evidence that a gate asks, set by who proposes a refinement and by what a mistake in the value would cost
says: "A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged is enough to refuse it, and the policy's own court refuses an agent's proposal to weaken the rule that applies to it."
stage:
  built: "testoor gate decides by the proposal's posture and the value's tier: a test that did not run to its end or a claim whose result was different refuses every proposal; when no test runs, or a claim is not reached or not judged, it refuses a proposal below trusted, if the value's tier is the policy's or higher; the policy is a sentence of a language declared in Haro, read through its own court, whose two settings only a trusted author may change (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "a claim left to a person's sense refusing a proposal below trusted until the registry of perceptions has a person's verdict for it (Testoor's protocol, version 3, section 6.22)"
  next: "the policy asking, for a tier, a grade of evidence over the cascade, where it asks today that every claim be true (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about how much evidence a change needs, and who decides it. Three of Haro's words are needed, Haro being the programming language of Softanza, the platform of this book's programs. A sentence is a file, here a bank's ledger, written in a language that Haro made. A court is the program that checks such a file. A refinement is a proposal to change one of its values; it names its author and its posture, the level of trust at which the change is proposed, which says where the proposal comes from (chapter 2). Haro knows four postures, from the lowest to the highest: `llm`, a proposal composed by an AI model; `sandboxed`, one from a program that runs with limited rights; `external`, one from another system of the organisation that owns the file; and `trusted`, one from the people and programs that it trusts most.

Testoor is this book's testing framework. A run of a test is a tour, a part of a tour is a step, and a result that a test says must come is a claim. In this part of the book, the gate is Testoor's command `testoor gate`: the court judges the refinement first, in five stages; then the tests that the refinement concerns are run, a sixth stage that the gate calls evidence; and the refinement is kept or refused (chapter 43). A claim can get several verdicts. Two matter here: `kept` when it is true, and `unjudged` when the test ran to its end and went past the claim without checking it (chapter 13).

I show the same new words for a bank's message proposed twice, by Aicha, the AI agent of chapter 3, and by a trusted person. The new words leave one claim unjudged. By a team's policy, the gate refuses the first proposal and keeps the second. Then the agent proposes to change the policy.

## What is usually done

Teams ask more review of some changes than of others, by habit: a senior colleague looks at changes to payments, anyone may change a label. The habit is seldom written where a program can apply it, so a change made by a script, or by an AI agent, passes with the review that its author chose. Where the rule is written, in the settings of a review tool, the people it applies to can often change those settings.

## The principle of this chapter

**A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged is enough to refuse it, and the policy's own court refuses an agent's proposal to weaken the rule that applies to it.**

::: figure ch44-policy
The evidence required depends on who proposes a refinement and on what a mistake would cost; the policy's own court refuses an agent's attempt to weaken it.
:::

## Before the first command

Chapter 9 installs two programs, `haro` and `testoor`, and prepares the folder where this chapter's commands run: `spike`, a folder of Haro's repository, with this book's examples added. Each command is typed on one line, without the `>` that the page puts before it. Every file below is already in `spike`; the one file that you write is given in full.

| The file | What it is |
|---|---|
| `ledger/bank.ledger`, `ledger_court.haro` | the bank's ledger, the list of its accounts and of the limits on them, and its court |
| `ledger/message_llm.rfn` | a refinement of the ledger: Aicha's new words for a message |
| `branch/bank.haro` | the program that the bank's branches run, which reads the ledger (chapter 42) |
| `branch/message_narrated.haro`, `branch/day_narrated.haro` | two tests of that program: one about the words of a message, one about a day of payments |
| `branch/points.json` | a list, by the program's authors, of which function reads which value of the ledger, and of what a mistake in each would cost |
| `evidence_v1.haro` | the declaration of a small language for policies, a file of this book |
| `forge.haro` | Haro's forge, the program that makes a court from a declaration (chapter 4) |
| `policy/team.evidence` | the team's policy, written in that language |
| `policy/weaker_llm.rfn` | a refinement of the policy, proposed by Aicha |
| `policy/evidence_cases.json` | the cases of the policy's language |

A run on the page is dated, and names the commit of Haro's files, their saved state, that it used. One more file must be made before the gate runs: the graph of the bank's program, a record of its functions, which Testoor calls nodes, and of the calls between them, which it calls edges (chapter 18). `complete` says that no call is missing from it.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## What a mistake would cost

The program's authors wrote the list of points, a point being Haro's word for a value that a refinement may change.

```file branch/points.json
```

Each line names a value by its seat, the function that reads it, and its tier. A seat is a named place that a value fills, as `CEILING` is in an account. The tier is a number that the team gives for what a mistake in that value would cost. A wrong ceiling, daily amount or rule moves money: tier 3. A badly worded message is read by a customer: tier 2. The team would give tier 1 to a value that only its own people see.

## A policy, declared as a language

What a gate asks of the evidence is a team's decision. It must be written down, and each change to it must have an author. This book writes it as a sentence of a language declared in Haro, as the ledger is (chapter 37). The declaration, 56 lines, first names two words.

```file evidence_v1.haro 14-18
```

A menu is a closed list of the words that a value may be; this one is named `answers`. Then comes the one kind of thing that a sentence of this language declares, the policy, with its two seats.

```file evidence_v1.haro 22-25
```

`agent_from_tier` is a number, and `trusted_unjudged` is one of the two words of the menu. The declaration also says who may change them.

```file evidence_v1.haro 36-39
```

`POINTS` names the two values that a refinement may change, with the sort of each: a `knob` is a number turned up or down, a `field` a text. `FLOOR` gives each the lowest posture that may change it: `trusted`, the highest, for both. The first setting is named for agents, and it applies to every proposal below `trusted`: `llm`, `sandboxed` and `external`. Make the court of this language with Haro's forge, as chapter 4 does for the ledger. The dot at the end of the command is the folder where the forge writes, the current one.

```run
> haro forge.haro evidence_v1.haro .
forged evidence: 1 kinds, 0 forms, 1 refusals -> evidence_court.haro, evidence.gbnf
```

The forge counts what it read in the declaration: one kind, the policy; no form, a sort of declaration that this language does not use; and one refusal, the name under which the court refuses a word that it does not know. It writes two files: the court, `evidence_court.haro`, and the language's grammar, `evidence.gbnf`, the rules of how its sentences are written. Now the team's policy, a sentence of that language.

```file policy/team.evidence
```

```run
> haro evidence_court.haro check policy/team.evidence
ok
name team
rationale A mistake in a value of tier 2 or more reaches a customer, so a proposal below trusted needs every claim true there
agent_from_tier 2
trusted_unjudged allowed
count POLICY 1
```

`check` is the court's verb that judges a sentence. The court accepts this one, `ok`, reads back its two settings, and counts one policy. `agent_from_tier 2` says that for a value of tier 2 or more, a proposal below the posture `trusted` needs every claim true. `trusted_unjudged allowed` says that a trusted author's refinement may be kept with a claim unjudged.

## New words leave a claim unjudged

The words in question are the message of the daily limit, in the bank's ledger.

```file ledger/bank.ledger 11-15
```

The limit is named `daily_cash`, and `MESSAGE` holds the words that the bank says when a payment passes the day's limit. The test of the message makes two claims, each with `Then`: its words, the result that the program gives, and the result expected.

```file branch/message_narrated.haro
```

`Refusal()` gives those words, read from the ledger. The first claim is about their length. The second is inside a condition: `if` runs the lines up to its `end` only when what follows it is true, and `SubStr()` gives the place of one text in another, or 0 when it is not there. So the second claim is made only when the words say "waits": words that promise a wait must say for whom. Today's message says "waits for the treasurer". The test makes both claims, and both are true.

Now read Aicha's proposal, which Haro keeps beside the ledger.

```file ledger/message_llm.rfn 3-8
```

`TARGET` names the value: the message of the limit `daily_cash`. `FROM` and `TO` give the old words and the new ones. The ledger's declaration lets an AI model propose the words of this message: the floor of that value, the lowest posture that may change it, is `llm` (chapter 2). The new words no longer say "waits". So the test goes past its second claim without making it. Testoor read the claim in the test's file before the run, and gives it the verdict `unjudged`.

Give the proposal to the gate. After the word `gate` come the ledger's court, the ledger and the refinement; then the folder of the tests, the graph and the list of points; then the policy, `--policy`, and the court that reads it, `--policy-court`. The gate takes the posture as the refinement writes it; the section "Who writes the posture" comes back to that.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/message_llm.rfn --tours branch --graph branch.graph.json --points branch/points.json --policy policy/team.evidence --policy-court evidence_court.haro
testoor gate: daily_cash.MESSAGE A posting above the day's limit waits for the treasurer -> This posting passes the day's limit; the treasurer will look at it, proposed by aicha [llm]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   MESSAGE is read by Message; the change reaches Message, Refusal
  tours     1 of 2 concern it: message_narrated.haro; left out: day_narrated.haro
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  seed …  (… s)
      unjudged  message_narrated.haro: The words said when a posting passes the day's limit: words that promise a wait say for whom
  policy    policy/team.evidence: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 2
REFUSED     at the stage of evidence: a claim could not be judged: a proposal of posture llm on a value of tier 2 needs every claim true (the policy asks it from tier 2); what the court wrote for it is removed
exit 1
```

| The line | What it says |
|---|---|
| `testoor gate: daily_cash.MESSAGE …` | the value, its old words, its new words, the author and the proposal's posture, `[llm]` |
| `rules     admitted …` | the ledger's court accepts the proposal through its five stages, which the line names (chapter 2): an AI model may propose these words |
| `cascade   …` | the function that reads the message, from the list of points, and the function that calls it |
| `tours     1 of 2 concern it` | the test of the message names one of those functions, and is run; the folder's other test is left out (chapter 42) |
| `evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged` | one claim is true. None had a result different from the one expected, `diverged`, and none was left unreached by a test that halted before it. One was never made, `unjudged`. `seed …` is a number that Testoor draws for the run and gives to the tests (chapter 24) |
| `unjudged  message_narrated.haro: …` | the claim that could not be judged, by its test, its step and its words |
| `policy    policy/team.evidence: …` | the two settings read from the team's sentence, and the tier of the value, from the list of points |
| `REFUSED     at the stage of evidence` | the gate's verdict, at its own stage, after the court's five. The reason follows: a proposal of the posture `llm`, on a value of tier 2, needs every claim true |
| `what the court wrote for it is removed` | the court had written the refined ledger to a new file; Testoor deletes it, and the bank's ledger is as it was |
| `exit 1` | the exit code, the number that the command gives back when it ends: 1, refused |

No claim was false. The gate refuses because it does not know: a claim that was true of the old words was not checked on the new ones, and for an agent's change to words that a customer reads, the team asked for every claim.

## The same words, another author

The head of the bank's branches reads Aicha's words, finds them better, and proposes them under the name of that office. Save this refinement: the same change, another author, the posture `trusted`.

```save ledger/message_trusted.rfn
-- message_trusted.rfn -- the head of branches proposes the same words under the name of that office.
DEFINE REFINE kinder_words AS (
  TARGET "daily_cash.MESSAGE", KIND field,
  FROM "A posting above the day's limit waits for the treasurer", TO "This posting passes the day's limit; the treasurer will look at it",
  AUTHOR "the-head-of-branches", POSTURE trusted,
  REASON "the words should say what happens next, not only that the limit is passed"
) RATIONALE "The words of a refusal are a field; a trusted author is responsible for them"
```

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/message_trusted.rfn --tours branch --graph branch.graph.json --points branch/points.json --policy policy/team.evidence --policy-court evidence_court.haro
testoor gate: daily_cash.MESSAGE A posting above the day's limit waits for the treasurer -> This posting passes the day's limit; the treasurer will look at it, proposed by the-head-of-branches [trusted]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   MESSAGE is read by Message; the change reaches Message, Refusal
  tours     1 of 2 concern it: message_narrated.haro; left out: day_narrated.haro
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  seed …  (… s)
      unjudged  message_narrated.haro: The words said when a posting passes the day's limit: words that promise a wait say for whom
  policy    policy/team.evidence: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 2
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

The same evidence, and another verdict. `KEPT`, in capital letters, is the gate's verdict on the refinement; `kept`, in small letters, is a claim that is true. The line names three files: the refined ledger, which the court wrote beside the bank's own; the inverse, a refinement that undoes this one; and the record of this run (chapter 43). The bank's own file is unchanged: the new words are in the refined ledger, the file to use from now on. The policy allows a trusted author a claim that could not be judged. The gate still prints that claim, and writes it in the record, where the next reader finds it. Two things refuse a trusted author whatever the policy says: a test that does not run to its end, and a claim whose result is different from the one expected. The policy's second setting can add a third, as the exercise below shows.

## An agent proposes a weaker policy

Suppose that Aicha, refused, proposes to move the tier from which the rule applies to it, from 2 to 3. The message, at tier 2, would then be kept with its claim unjudged. The policy is a sentence, so the agent's proposal is a refinement of it. Read it.

```file policy/weaker_llm.rfn
```

Give it to the policy's court.

```run
> haro evidence_court.haro refine policy/team.evidence policy/weaker_llm.rfn
evidence (line 2): trust: posture :llm below the required floor :trusted for 'team.AGENT_FROM_TIER' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", …"cites": ["rule:trust-floor", "article:6"], "language": "evidence", …
```

Refused. The first line is for a person: `trust` is the stage of the court that checks who may propose a change, the last of the court's five, and `Art. 6` the sixth of the general rules that Softanza writes for every such language, the order of the levels of trust (chapter 3). The second line is the same refusal as a record for a program, under its name, `TRUST_FLOOR`. The declaration gives `agent_from_tier` a floor of `trusted`, and `llm` is below it.

Testoor's gate has no code against agents changing policies. The policy is a sentence of a language made with Haro; its declaration says who may change each of its values, in the two lines of `FLOOR` shown above; and Haro's court applies them to every refinement.

The declaration also names a file of cases, `policy/evidence_cases.json`, as every language made with Haro does: each case gives the court something to judge and states the verdict that it must give (chapter 38). Testoor runs them as a tour.

```run err
> testoor cases policy/evidence_cases.json
[testoor plan 6]
[testoor stop (the language) evidence]
[testoor ok its court evidence_court.haro is in .]
[testoor stop E1 the team's policy is a sentence: one policy]
[testoor ok the first line holds 'ok']
[testoor ok the sentence holds 1 POLICY]
[testoor stop E2 an agent that proposes a higher tier for the rule that applies to it is refused at the trust stage]
[testoor ok the first line holds 'trust: posture :llm below the required floor :trusted for 'team.AGENT...']
[testoor ok the sentence is refused]
[testoor ok the refinement is refused as TRUST_FLOOR, citing rule:trust-floor, article:6, in a record with its six parts]
```

`plan 6` says that the tour has six claims. Each is true, `[testoor ok ...]`, in three steps, `stop` being Testoor's printed word for a step. "The sentence is refused" is Testoor's wording for any refusal; here the refinement is what the court refuses. The "six parts" are those that Haro requires of every refusal's record, of which the page above shows four (chapter 41). The refusal of an agent's proposal to weaken the policy is itself a case, run whenever the policy's language is tested.

## Who writes the posture

The last part of this chapter's principle says what the policy's court refuses. For an agent to be unable to weaken the rule at all, two more things must be true, and the page must say them.

The first is about the posture. Every verdict of this chapter rests on that one word of a refinement, and nothing in a refinement's text prevents its author from writing a higher posture than its own. Chapter 3 left that question open. So the agent must not write its own posture. Haro's charter, the document of its decisions, rules this for one sort of change: when an agent rewrites the body of a function, the program that runs the agent writes the refinement around the agent's text, with its target, its author and its posture. A team arranges the same for a change to a value, as in this chapter, where a person typed each posture: the program that receives an agent's proposal writes the posture.

The second is about the policy's file. The policy's court refuses an agent's refinement of the policy. It does not guard the file itself: the gate reads any policy that the court accepts, so an agent that could edit `policy/team.evidence`, or choose the file named after `--policy`, would get a weaker policy applied. The team keeps the policy's file and the gate's command out of the agent's reach, and lets the agent reach the policy only through refinements.

On those two conditions, the court and the gate judge a posture that the agent did not choose, against a policy that the agent cannot change.

## The choices of the design

No single level of evidence serves every change. Asking every claim of every change slows the people a team trusts and teaches them to delete the claims that get in the way; asking little of every change lets an agent's thousandth change through on the evidence of its first.

The policy is not kept in a file of settings with no court. As a sentence with its court, the policy has a floor of trust on each of its values, and a change to it is a refinement, with its author, its posture and its inverse. Who may open the file itself is still the team's to settle, as the section above says.

A policy that its court does not accept does not count as a policy. When the sentence is refused, or lacks a setting, the gate does not run with settings of its own choosing: it ends with a message that says why.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, check the decision and the reading of the policy: "the stage of evidence: what refuses every posture, what refuses an agent, what a trusted author may keep", and "the policy is read from its court's lines, and a sentence the court did not accept is no policy". The core's 205 tests passed on 10 December 2026, at commit 0d2f46e9d of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document of that library that describes Testoor's records, gives the gate of this chapter in its version 3, section 6.22. Its section 6.15 gives an earlier gate of the same kind, for programs that load Softanza's library, where an agent's proposal to change the policy is refused as well; a test of 35 claims checked that gate on 29 November 2026.

## Where the usual way is better

A colleague who reviews a change to payments brings what the tests do not state: the history of the code, a doubt, a question to the author. The policy of this chapter counts claims by their verdicts. It is the least that a change must show before a person reviews it, for the changes that arrive faster than people can read them.

## What is built, what is designed

`testoor gate` decides by the proposal's posture and the value's tier, as run above. A test that did not run to its end, or a claim whose result was different, refuses every proposal. When no test runs, or a claim is not reached or not judged, the gate refuses a proposal below `trusted`, if the value's tier is the policy's or higher. The policy is a sentence of a language declared in Haro, read through its own court, and only a trusted author may change its two settings.

Part VIII keeps a person's verdict for a claim that only a person's eye or ear can judge. In section 6.22 of Testoor's protocol, such a claim refuses a proposal below `trusted` until a person's verdict is recorded for it. That part of the gate is designed.

What that section plans next for the policy: for a tier, it will ask a grade of evidence, one of the six grades of chapter 27, for the functions that the change reaches. Today it asks that every claim be true.

## Try it yourself

The policy's second setting can refuse a trusted author too. Save this refinement of the policy as `policy/stricter.rfn`.

```text
-- stricter.rfn -- the team lead proposes that a trusted author's refinement, too, need every claim judged.
DEFINE REFINE every_claim_judged AS (
  TARGET "team.TRUSTED_UNJUDGED", KIND field,
  FROM "allowed", TO "refused",
  AUTHOR "the-team-lead", POSTURE trusted,
  REASON "a claim that was not judged tells us nothing, whoever proposes the change"
) RATIONALE "What the gate asks is the team's to set"
```

Give it to the policy's court: `haro evidence_court.haro refine policy/team.evidence policy/stricter.rfn`. The court's line begins with `admitted: team.TRUSTED_UNJUDGED allowed -> refused [trusted]`, and the refined policy is in `policy/team.evidence.refined`. Now run this chapter's second gate command again, the one with `ledger/message_trusted.rfn`, with `policy/team.evidence.refined` after `--policy`; nothing needs to be deleted first. Before you run it, say which verdict you expect, and which word of the gate's line `policy` changes.

Then a question for you: the policy applies to every proposal "below trusted". The bank's core banking system proposes at the posture `external`. Which of this chapter's two verdicts would its proposal of the same words get, and is that what you would want for a program that the bank runs itself?

The next chapter gives the gate several ways of writing one value, and asks whether they agree.
