---
id: stronger-evidence-for-an-agents-refinement
part: 10
number: 44
title: Stronger evidence for an agent's refinement
subject: the evidence that a gate asks, set by who proposes a refinement and by what a mistake in the value would cost
says: "A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged stops it, and an agent cannot weaken the rule that applies to it."
stage:
  built: "testoor gate decides by the proposal's posture and the value's tier: a tour that did not run to its end or a claim whose result was different refuses every proposal; no tour, a claim not reached or a claim not judged refuses a proposal below trusted on a value whose tier reaches the policy's; the policy is a sentence of a language declared in Haro, read through its own court, whose two settings only a trusted author may change (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "a claim left to a person's sense holding a proposal below trusted until the registry of perceptions holds a person's verdict for it (Testoor's protocol, version 3, section 6.22)"
  next: "the policy asking, for a tier, a grade of evidence over the cascade, where it asks today that every claim be true (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about how much evidence a change needs, and who decides it. A refinement is a change to one value of a sentence, a file in a language made with Haro, Softanza's programming language; it names its author and the author's posture, the level of trust at which it is proposed, and the language's court, the program that Haro makes for the language, checks it against the language's rules (chapter 2). The gate of this part, the command `testoor gate` of Testoor, this book's testing framework, then runs the tests that the refinement concerns, each run a tour and each expected result a claim (chapter 43). Here I show the same new words for a bank's message proposed twice, by Aicha, the AI agent of chapter 3, and by a trusted person; a claim that the new words leave unjudged; a team's policy, which decides that this stops the first proposal and not the second; and what happens when the agent proposes to change the policy.

## What is usually done

Teams ask more review of some changes than of others, by habit: a senior colleague looks at changes to payments, anyone may change a label. The habit is seldom written where a program can apply it, so a change made by a script, or by an AI agent, passes with the review that its author chose. Where the rule is written, in the settings of a review tool, the people it binds can often change those settings.

## The principle of this chapter

**A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged stops it, and an agent cannot weaken the rule that applies to it.**

## Before the first command

This chapter runs in the folder of chapter 9, Haro's folder `spike` with this book's examples. The bank's program and its tests are in `gate` (chapter 42), with the team's policy; the ledger, its court `ledger_court.haro` and its refinements are Haro's; and `evidence_v1.haro`, a file of this book, declares a small language for policies. Type what follows each `>`, without it, in a command window opened in `spike`. A run on the page is dated, and names the commit of Haro's files, their saved state, that it used. First the graph of the program, which the gate reads (chapter 42).

```run err
> testoor graph gate/bank.haro --out gate.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## A policy, declared as a language

What a gate asks of the evidence is a team's decision, so it must be written down, and written where an agent cannot quietly rewrite it. This book writes it as a sentence of a language declared in Haro, as the ledger is (chapter 37). The declaration, 56 lines, has one kind, the policy, with two seats, the parts that a policy fills.

```file evidence_v1.haro 22-25
```

`agent_from_tier` is a number, and `trusted_unjudged` one of two words, `allowed` or `refused`. The declaration also says who may change them.

```file evidence_v1.haro 36-39
```

`POINTS` names the two values that a refinement may change, and `FLOOR` the lowest posture that may change each: `trusted`, the highest of Haro's four levels, for both. Make the court of this language with Haro's forge, as chapter 4 does for the ledger; the point at the end is the folder where the forge writes.

```run
> haro forge.haro evidence_v1.haro .
forged evidence: 1 kinds, 0 forms, 1 refusals -> evidence_court.haro, evidence.gbnf
```

The team's policy is a sentence of that language.

```file gate/team.evidence
```

```run
> haro evidence_court.haro check gate/team.evidence
ok
name team
rationale A mistake in a value of tier 2 or more reaches a customer, so a proposal below trusted needs every claim true there
agent_from_tier 2
trusted_unjudged allowed
count POLICY 1
```

The court accepts it, `ok`, and reads back its two settings. The first is about tiers: in the file of points of chapter 42, the program's authors gave each value a tier, a number for what a mistake in it would cost. The ceiling, the daily limit and the rule have tier 3; the message, the words that a customer is told, has tier 2. `agent_from_tier 2` says that from tier 2 upwards, a proposal below `trusted` needs every claim true. The second setting says that a trusted author's refinement may be kept with a claim that could not be judged.

## A claim that new words leave unjudged

The test of the message makes two claims.

```file gate/message_narrated.haro
```

The first claim is about length. The second is made only when the words promise a wait, `if` running its lines only when what follows it is true: words that say "waits" must say for whom. Today's message, "A posting above the day's limit waits for the treasurer", makes both claims, and both hold. Now read Aicha's proposal, which Haro keeps beside the ledger.

```file ledger/message_llm.rfn 3-8
```

The ledger lets an AI model propose the words of this message: its floor is `llm`, the lowest posture. The new words no longer say "waits". So the test goes past its second claim without making it, and Testoor, which read the claim in the test's file before the run, gives it the verdict `unjudged`: the claim could not be judged (chapter 13). Give the proposal to the gate, with the policy and the court that reads it.

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/message_llm.rfn --tours gate --graph gate.graph.json --points gate/points.json --policy gate/team.evidence --policy-court evidence_court.haro
testoor gate: daily_cash.MESSAGE A posting above the day's limit waits for the treasurer -> This posting passes the day's limit; the treasurer will look at it, proposed by aicha [llm]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   MESSAGE is read by Message; the change reaches Message, Refusal
  tours     1 of 2 concern it: message_narrated.haro; left out: day_narrated.haro
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  seed …  (… s)
      unjudged  message_narrated.haro: The words said when a posting passes the day's limit: words that promise a wait say for whom
  policy    gate/team.evidence: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 2
REFUSED     at the stage of evidence: a claim could not be judged: a proposal of posture llm on a value of tier 2 needs every claim true (the policy holds it from tier 2); what the court wrote for it is removed
exit 1
```

| The line | What it says |
|---|---|
| `rules     admitted …` | the ledger's court accepts the proposal: an AI model may propose these words |
| `evidence  1 kept, …, 1 unjudged` | one claim held; one was never made |
| `unjudged  message_narrated.haro: …` | the claim that could not be judged, by its test, its step and its words |
| `policy    gate/team.evidence: …` | the policy read from the team's sentence, and the tier of the value |
| `REFUSED … a claim could not be judged` | the gate's verdict and its reason: a proposal of the posture `llm`, on a value of tier 2, needs every claim true |

No claim was false. The gate refuses because it does not know: a claim that was true of the old words was not checked on the new ones, and for an agent's change to words that a customer reads, the team asked for every claim.

## The same words, from a trusted author

The head of the bank's branches reads Aicha's words, finds them better, and proposes them in her own name. Save her refinement: the same change, another author, the posture `trusted`.

```save ledger/message_trusted.rfn
-- message_trusted.rfn -- the head of branches proposes the same words in her own name.
DEFINE REFINE kinder_words AS (
  TARGET "daily_cash.MESSAGE", KIND field,
  FROM "A posting above the day's limit waits for the treasurer", TO "This posting passes the day's limit; the treasurer will look at it",
  AUTHOR "the-head-of-branches", POSTURE trusted,
  REASON "the words should say what happens next, not only that the limit is passed"
) RATIONALE "The words of a refusal are a field; a trusted author answers for them"
```

```run
> testoor gate ledger_court.haro ledger/bank.ledger ledger/message_trusted.rfn --tours gate --graph gate.graph.json --points gate/points.json --policy gate/team.evidence --policy-court evidence_court.haro
testoor gate: daily_cash.MESSAGE A posting above the day's limit waits for the treasurer -> This posting passes the day's limit; the treasurer will look at it, proposed by the-head-of-branches [trusted]
  rules     admitted by ledger_court.haro: structural + constraint + derivation + governance + trust
  cascade   MESSAGE is read by Message; the change reaches Message, Refusal
  tours     1 of 2 concern it: message_narrated.haro; left out: day_narrated.haro
  evidence  1 kept, 0 diverged, 0 unreached, 1 unjudged  seed …  (… s)
      unjudged  message_narrated.haro: The words said when a posting passes the day's limit: words that promise a wait say for whom
  policy    gate/team.evidence: every claim true is asked of a proposal below trusted from tier 2, a trusted author's claim not judged is allowed; this value's tier is 2
KEPT        ledger/bank.ledger.refined; its inverse in ledger/bank.ledger.revert.rfn; its evidence in ledger/bank.ledger.evidence.json
exit 0
```

The same evidence, and another verdict: `KEPT`. The policy allows a trusted author a claim that could not be judged, and the gate still prints that claim, and writes it in the record of the refinement, where the next reader finds it. Two things refuse a trusted author too: a test that does not run to its end, and a claim whose result is different.

## An agent that proposes to change the policy

Suppose that Aicha, refused, proposes to move the tier from which the rule applies to her, from 2 to 3. The message, at tier 2, would then pass with its claim unjudged. The policy is a sentence, so her proposal is a refinement of it. Read it.

```file gate/weaker_llm.rfn
```

Give it to the policy's court.

```run
> haro evidence_court.haro refine gate/team.evidence gate/weaker_llm.rfn
evidence (line 2): trust: posture :llm below the required floor :trusted for 'team.AGENT_FROM_TIER' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", …"cites": ["rule:trust-floor", "article:6"], "language": "evidence", …
```

Refused, at the stage `trust`, under the name `TRUST_FLOOR`: the declaration gives `agent_from_tier` a floor of `trusted`, and `llm` is below it. Nobody wrote a special rule against agents changing policies. The policy is a sentence of a language made with Haro, each of its values says who may change it, and Haro's court applies that to every proposal. The declaration names its own cases, as every language made with Haro does, and Testoor runs them as a tour (chapter 38).

```run err
> testoor cases gate/evidence_cases.json
[testoor plan 6]
[testoor stop (the language) evidence]
[testoor ok its court evidence_court.haro is in .]
[testoor stop E1 the team's policy is a sentence: one policy]
[testoor ok the first line holds 'ok']
[testoor ok the sentence holds 1 POLICY]
[testoor stop E2 an agent that proposes to be held from a higher tier is refused at the trust stage]
[testoor ok the first line holds 'trust: posture :llm below the required floor :trusted for 'team.AGENT...']
[testoor ok the sentence is refused]
[testoor ok the refinement is refused as TRUST_FLOOR, citing rule:trust-floor, article:6, in a record with its six parts]
```

Six claims, each held, `[testoor ok ...]`, in two steps after the first, `stop` being Testoor's printed word for a step: the refusal of an agent's proposal to weaken the policy is itself a case, run whenever the policy's language is tested.

## Who writes the posture

Chapter 3 left a question open: nothing in a refinement's text stops its author from writing a higher posture than its own. Every verdict of this chapter rests on that one word. Haro's charter, the document of its decisions, answers for an agent: the program that runs the agent writes the refinement around what the agent proposes, its target, its author and its posture, so that an agent cannot write a stronger posture than it holds. In this chapter's files, a person typed each posture. A team that receives proposals from agents gives that task to the program that receives them, and keeps the refinement's file out of the agent's reach; the court and the gate then judge a posture that the agent did not choose.

## What I chose not to do

I refused one level of evidence for every change. Asking every claim of every change slows the people a team trusts and teaches them to delete the claims that get in the way; asking little of every change lets an agent's thousandth change through on the evidence of its first.

I refused to keep the policy in a file of settings that the gate reads directly. A file that anyone can edit binds nobody. As a sentence with its court, the policy has a floor of trust on each of its values, a record of each change, and an inverse for each change.

I refused to let a policy that the court does not accept count as a policy. When the sentence is refused, or lacks a setting, the gate does not run with settings of its own choosing: it stops, and says why.

## The tests behind this chapter

Tests of Testoor's core, the main part of its program, hold the decision, "the stage of evidence: what refuses every posture, what refuses an agent, what a trusted author may keep", and the reading of the policy, "the policy is read from its court's lines, and a sentence the court did not accept is no policy". The core's 204 tests passed on 10 December 2026, at commit 62c03fa08 of Softanza's library, the collection of ready-made code that holds Testoor's own code. The same decision exists in that library for programs that load it, where an agent's proposal to change the policy is refused as well; a test of 35 claims measured it on 29 November 2026 (Testoor's protocol, the document that describes its records, version 3, section 6.15, and section 6.22 for the gate of this chapter).

## Where the usual way is better

A colleague who reviews a change to payments brings what the tests do not hold: the history of the code, a doubt, a question to the author. The policy of this chapter counts claims by their verdicts. It is a floor under a person's review, for the changes that arrive faster than people can read them.

## What is built, what is designed

`testoor gate` decides by the proposal's posture and the value's tier, as run above: a test that did not run to its end or a claim whose result was different refuses every proposal; no tour, a claim not reached or a claim not judged refuses a proposal below `trusted` on a value whose tier reaches the policy's. The policy is a sentence of a language declared in Haro, read through its own court, and only a trusted author may change its two settings.

Part VIII keeps a person's verdict for a claim that reaches a sense. Testoor's protocol describes, in its section 6.22, such a claim holding a proposal below `trusted` until a person's verdict is recorded for it; that is designed, and the gate of this chapter lets such a claim pass.

The next step, from the same section: the policy asking, for a tier, a grade of evidence over the cascade, the six grades of chapter 27, where it asks today that every claim be true.

## Try it yourself

The policy's second setting can refuse a trusted author too. Write a refinement of `gate/team.evidence` that changes `TRUSTED_UNJUDGED` from `allowed` to `refused`, with yourself as its author and the posture `trusted`; its `KIND` is `field`. Give it to the policy's court, then give the gate the refined policy, `gate/team.evidence.refined`, and the head of branches' words again. Which verdict do you expect, and which line of the gate changes?

Then a question for you: the policy holds every proposal "below trusted". The bank's core banking system proposes at the posture `external`. Which of this chapter's two verdicts would its proposal of the same words get, and is that what you would want for a program that the bank runs itself?

The next chapter gives the gate several ways of writing one value, and asks whether they agree.
