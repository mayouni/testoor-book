---
id: stronger-evidence-for-an-agents-refinement
part: 10
number: 44
title: Stronger evidence for an agent's refinement
subject: the evidence that a gate asks, set by who proposes a refinement and by what a mistake in the value would cost
says: "A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged stops it, and an agent cannot weaken the rule that applies to it."
stage:
  built: "testoor gate decides by the proposal's posture and the value's tier: a test that did not run to its end or a claim whose result was different refuses every proposal; no test, a claim not reached or a claim not judged refuses a proposal below trusted on a value whose tier reaches the policy's; the policy is a sentence of a language declared in Haro, read through its own court, whose two settings only a trusted author may change (Testoor's protocol, version 3, section 6.22); every run of this chapter"
  designed: "a claim left to a person's sense stopping a proposal below trusted until the registry of perceptions has a person's verdict for it (Testoor's protocol, version 3, section 6.22)"
  next: "the policy asking, for a tier, a grade of evidence over the cascade, where it asks today that every claim be true (Testoor's protocol, version 3, section 6.22)"
status: draft
---

This chapter is about how much evidence a change needs, and who decides it. Some words first. Haro is Softanza's programming language, and it makes other languages, such as the one in which a bank writes its ledger. A file written in such a language is called a sentence; the bank's ledger is one. The language's court is the program that Haro makes to check what is written in it. A refinement is a change to one value of a sentence. It names its author and the author's posture, the level of trust at which the change is proposed (chapter 2). Haro knows four postures, from the lowest to the highest: `llm`, a proposal composed by an AI model; `sandboxed`; `external`; and `trusted`.

Testoor is this book's testing framework. One run of a test is a tour, and each result that a test says must come is a claim. Its command `testoor gate` asks the court about a refinement, then runs the tests that the refinement concerns, and keeps the refinement or refuses it (chapter 43). A claim can get several verdicts. Two matter here: it is `kept` when it is true, and `unjudged` when the test ran to its end and went past the claim without checking it (chapter 13).

I show the same new words for a bank's message proposed twice, by Aicha, the AI agent of chapter 3, and by a trusted person. The new words leave one claim unjudged. A team's policy decides that this stops the first proposal and not the second. Then the agent proposes to change the policy.

## What is usually done

Teams ask more review of some changes than of others, by habit: a senior colleague looks at changes to payments, anyone may change a label. The habit is seldom written where a program can apply it, so a change made by a script, or by an AI agent, passes with the review that its author chose. Where the rule is written, in the settings of a review tool, the people it applies to can often change those settings.

## The principle of this chapter

**A team sets the evidence that it requires by who proposes a refinement and by how much a mistake in that value would cost: where a mistake would cost much, an AI agent's refinement needs every claim true, a claim that could not be judged stops it, and an agent cannot weaken the rule that applies to it.**

## Before the first command

The commands start the programs `haro` and `testoor`, which chapter 9 installs, in Haro's folder `spike` with this book's examples. Type what follows each `>`, on one line, in a command window opened in `spike`.

| The file | What it is |
|---|---|
| `ledger/bank.ledger`, `ledger_court.haro` | the bank's ledger and its court, which Haro keeps in `spike` |
| `ledger/message_llm.rfn` | a refinement of the ledger: Aicha's new words for a message |
| `branch/bank.haro`, `branch/message_narrated.haro` | the program that the bank's branches run, and a test of it (chapter 42) |
| `branch/points.json` | a list, by the program's authors, of which function reads which value of the ledger, and of what a mistake in each would cost |
| `evidence_v1.haro` | the declaration of a small language for policies, a file of this book |
| `policy/team.evidence` | the team's policy, written in that language |

A run on the page is dated, and names the commit of Haro's files, their saved state, that it used. The gate needs the graph of the program, the record of its functions and of their calls (chapter 18). Make it first; Testoor's line says that the record holds twelve functions, sixteen calls, and every call of the program.

```run err
> testoor graph branch/bank.haro --out branch.graph.json
testoor graph: 12 nodes, 16 edges, complete
```

## What a mistake would cost

The program's authors wrote the list of points, a point being Haro's word for a value that a refinement may change.

```file branch/points.json
```

Each line names a value by its seat, the word that the ledger writes before it, the function that reads it, and its tier: a number that the team gives for what a mistake in that value would cost. A wrong ceiling, daily amount or rule moves money: tier 3. A badly worded message is read by a customer: tier 2. The team would give tier 1 to a value that only its own people see.

## A policy, declared as a language

What a gate asks of the evidence is a team's decision. It must be written down, and written where an agent cannot rewrite it unseen. This book writes it as a sentence of a language declared in Haro, as the ledger is (chapter 37). The declaration, 56 lines, first names two words.

```file evidence_v1.haro 14-18
```

A menu is a closed list of the words that a value may be; this one is named `answers`. Then comes the one kind of thing that a sentence of this language declares, the policy, with its two seats, the parts that a policy fills.

```file evidence_v1.haro 22-25
```

`agent_from_tier` is a number, and `trusted_unjudged` is one of the two words of the menu. The declaration also says who may change them.

```file evidence_v1.haro 36-39
```

`POINTS` names the two values that a refinement may change, with the sort of each: a `knob` is a number turned up or down, a `field` a text. `FLOOR` gives each the lowest posture that may change it: `trusted`, the highest, for both. Make the court of this language with Haro's forge, as chapter 4 does for the ledger. The dot at the end of the command is the folder where the forge writes, the current one.

```run
> haro forge.haro evidence_v1.haro .
forged evidence: 1 kinds, 0 forms, 1 refusals -> evidence_court.haro, evidence.gbnf
```

The forge counts what the declaration holds, one kind among other things, and writes two files: the court, `evidence_court.haro`, and the language's grammar. Now the team's policy, a sentence of that language.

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

## A claim that new words leave unjudged

The test of the message makes two claims.

```file branch/message_narrated.haro
```

`Refusal()` gives the words that the bank says when a payment passes the day's limit, read from the ledger. The first claim is about their length. The second is inside a condition: `if` runs the lines up to its `end` only when what follows it is true, and `SubStr()` gives the place of one text in another, or 0 when it is not there. So the second claim is made only when the words say "waits": words that promise a wait must say for whom. Today's message is "A posting above the day's limit waits for the treasurer". The test makes both claims, and both are true.

Now read Aicha's proposal, which Haro keeps beside the ledger.

```file ledger/message_llm.rfn 3-8
```

The ledger lets an AI model propose the words of this message: the floor of that value, the lowest posture that may change it, is `llm`. The new words no longer say "waits". So the test goes past its second claim without making it. Testoor read the claim in the test's file before the run, and gives it the verdict `unjudged`. Give the proposal to the gate. After the word `gate` come the ledger's court, the ledger and the refinement; then the folder of the tests, the graph and the list of points; then the policy, `--policy`, and the court that reads it, `--policy-court`.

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
| `testoor gate: daily_cash.MESSAGE …` | the value, its old words, its new words, the author and her posture, `[llm]` |
| `rules     admitted …` | the ledger's court accepts the proposal through its five stages, which the line names (chapter 2): an AI model may propose these words |
| `cascade   …` | the function that reads the message, from the list of points, and the function that calls it |
| `tours     1 of 2 concern it` | the test of the message names one of those functions, and is run; the folder's other test is left out (chapter 42) |
| `evidence  1 kept, …, 1 unjudged` | one claim is true; one was never made |
| `unjudged  message_narrated.haro: …` | the claim that could not be judged, by its test, its step and its words |
| `policy    policy/team.evidence: …` | the two settings read from the team's sentence, and the tier of the value, from the list of points |
| `REFUSED … a claim could not be judged` | the gate's verdict and its reason: a proposal of the posture `llm`, on a value of tier 2, needs every claim true |
| `what the court wrote for it is removed` | the court had written the refined ledger to a new file; Testoor deletes it, and the bank's ledger is as it was |
| `exit 1` | the exit code, the number that the command gives back when it ends: 1, refused |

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

The same evidence, and another verdict. `KEPT`, in capital letters, is the gate's verdict on the refinement; `kept`, in small letters, is a claim that is true. The line names three files: the refined ledger, which the court wrote beside the bank's own; the inverse, a refinement that undoes this one; and the record of this run (chapter 43). The policy allows a trusted author a claim that could not be judged. The gate still prints that claim, and writes it in the record, where the next reader finds it. Two things refuse a trusted author too: a test that does not run to its end, and a claim whose result is different from the one expected.

## An agent that proposes to change the policy

Suppose that Aicha, refused, proposes to move the tier from which the rule applies to her, from 2 to 3. The message, at tier 2, would then be kept with its claim unjudged. The policy is a sentence, so her proposal is a refinement of it. Read it.

```file policy/weaker_llm.rfn
```

Give it to the policy's court.

```run
> haro evidence_court.haro refine policy/team.evidence policy/weaker_llm.rfn
evidence (line 2): trust: posture :llm below the required floor :trusted for 'team.AGENT_FROM_TIER' [Art. 6 trust_hierarchy]
{"code": "TRUST_FLOOR", "severity": "error", …"cites": ["rule:trust-floor", "article:6"], "language": "evidence", …
```

Refused. The first line is for a person: `trust` is the stage of the court that checks who may propose a change, the last of its five, and `Art. 6` the sixth of the general rules that Softanza writes for every such language, the order of the levels of trust (chapter 3). The second line is the same refusal as a record for a program, under its name, `TRUST_FLOOR`. The declaration gives `agent_from_tier` a floor of `trusted`, and `llm` is below it.

Nobody wrote a special rule against agents changing policies. The policy is a sentence of a language made with Haro, each of its values says who may change it, and Haro's court applies that to every proposal.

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

Six claims, each true, `[testoor ok ...]`, in three steps, `stop` being Testoor's printed word for a step. The refusal of an agent's proposal to weaken the policy is itself a case, run whenever the policy's language is tested.

## Who writes the posture

Every verdict of this chapter rests on one word of a refinement, its posture, and nothing in a refinement's text stops its author from writing a higher posture than its own. Chapter 3 left that question open. So the last part of this chapter's principle, that an agent cannot weaken the rule, is true on one condition: the agent does not write its own posture.

Haro's charter, the document of its decisions, sets that condition for an agent. The agent proposes the new value. The program that runs the agent writes the rest of the refinement around it: its target, its author and its posture. In this chapter's files, a person typed each posture. A team that receives proposals from agents gives that task to the program that receives them, and keeps the refinement's file out of the agent's reach. The court and the gate then judge a posture that the agent did not choose.

## What I chose not to do

I refused one level of evidence for every change. Asking every claim of every change slows the people a team trusts and teaches them to delete the claims that get in the way; asking little of every change lets an agent's thousandth change through on the evidence of its first.

I refused to keep the policy in a file of settings that the gate reads directly. A file that anyone can edit applies to nobody. As a sentence with its court, the policy has a floor of trust on each of its values, and each change to it is a refinement, with its author and its inverse.

I refused to let a policy that its court does not accept count as a policy. When the sentence is refused, or lacks a setting, the gate does not run with settings of its own choosing: it ends with a message that says why.

## The tests behind this chapter

Two tests of Testoor's core, the main part of its program, check the decision and the reading of the policy: "the stage of evidence: what refuses every posture, what refuses an agent, what a trusted author may keep", and "the policy is read from its court's lines, and a sentence the court did not accept is no policy". The core's 205 tests passed on 10 December 2026, at commit a69cdfbb3 of Softanza's library, the collection of ready-made code that holds Testoor's own code. Testoor's protocol, the document of that library that describes Testoor's records, gives the gate of this chapter in its version 3, section 6.22. Its section 6.15 gives an earlier gate of the same kind, for programs that load Softanza's library, where an agent's proposal to change the policy is refused as well; a test of 35 claims checked that gate on 29 November 2026.

## Where the usual way is better

A colleague who reviews a change to payments brings what the tests do not state: the history of the code, a doubt, a question to the author. The policy of this chapter counts claims by their verdicts. It is a floor under a person's review, for the changes that arrive faster than people can read them.

## What is built, what is designed

`testoor gate` decides by the proposal's posture and the value's tier, as run above. A test that did not run to its end, or a claim whose result was different, refuses every proposal. No test, a claim not reached or a claim not judged refuses a proposal below `trusted` on a value whose tier reaches the policy's. The policy is a sentence of a language declared in Haro, read through its own court, and only a trusted author may change its two settings.

Part VIII keeps a person's verdict for a claim that only a person's eye or ear can judge. Testoor's protocol describes, in its section 6.22, such a claim stopping a proposal below `trusted` until a person's verdict is recorded for it. That is designed; the gate of this chapter does not count such a claim.

The same section names what is built next. The policy will ask, for a tier, a grade of evidence, one of the six grades of chapter 27, for the functions that the change reaches; today it asks that every claim be true.

## Try it yourself

The policy's second setting can refuse a trusted author too. Write a refinement of the policy in a new file, `policy/stricter.rfn`, on the model of `policy/weaker_llm.rfn`: its `TARGET` is `"team.TRUSTED_UNJUDGED"`, its `KIND` is `field`, its `FROM` is `"allowed"` and its `TO` is `"refused"`, with yourself as its author and the posture `trusted`. Give it to the policy's court. The court writes the refined policy to `policy/team.evidence.refined`. Give the gate that file after `--policy`, with the head of branches' refinement again. Which verdict do you expect now, and which word of the gate's line `policy` changes?

Then a question for you: the policy applies to every proposal "below trusted". The bank's core banking system proposes at the posture `external`. Which of this chapter's two verdicts would its proposal of the same words get, and is that what you would want for a program that the bank runs itself?

The next chapter gives the gate several ways of writing one value, and asks whether they agree.
