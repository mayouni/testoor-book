"""The short book's diagrams, drawn by the reference's tools/figures.py."""
from figures import A, B, fig

fig("s00-claims", 4, [
    B("a", 0, 0, 1, "True", ["their total is 20"], "g"),
    B("b", 1, 0, 1, "True", ["their largest is 10"], "g"),
    B("c", 2, 0, 1, "True", ["its total is 0"], "g"),
    B("d", 3, 0, 1, "Never reached", ["its largest is 0"], "b"),
], [A("a", "b"), A("b", "c"), A("c", "d")],
    alt="The four claims of the test, in order: three are true, and the program stopped before the fourth was checked.")

fig("s01-three-changes", 3, [
    B("h1", 0, 0, 1, "The agent changes", (), "head"), B("h2", 1, 0, 1, "The test says", (), "head"), B("h3", 2, 0, 1, "In truth", (), "head"),
    B("a", 0, 1, 1, "Largest", ["a shop with no sale"]), B("a2", 1, 1, 1, "4 claims true", (), "g"), B("a3", 2, 1, 1, "Right", (), "g"),
    B("b", 0, 2, 1, "Total", ["items counted one by one"]), B("b2", 1, 2, 1, "16, not 20", (), "b"), B("b3", 2, 2, 1, "Wrong", ["the first price is lost"], "b"),
    B("c", 0, 3, 1, "Receipt", ["clearer words"]), B("c2", 1, 3, 1, "4 claims true", ["none about the receipt"], "p"), B("c3", 2, 3, 1, "Wrong", ["the two numbers are exchanged"], "b"),
], [A("a", "a2"), A("b", "b2"), A("c", "c2")],
    alt="Three changes: the first is right and the test says so; the second is wrong and the test finds it; the third is wrong and the test, which makes no claim about the receipt, is silent.")

fig("s02-steps", 4, [
    B("a", 0, 0, 1, "Download", ["Haro, Testoor, and the examples"]),
    B("b", 1, 0, 1, "Write", ["a situation, and what must be true in it"], "p"),
    B("c", 2, 0, 1, "Run", ["testoor walk my-test"], "t"),
    B("d", 3, 0, 1, "Decide", ["if two results differ: is it the program, or the test?"], "p"),
], [A("a", "b"), A("b", "c"), A("c", "d")],
    alt="Four steps: download the programs and the examples, write a claim, run it with Testoor, and decide what a difference means.")

fig("s03-three-ways", 3, [
    B("a", 0, 0, 1, "A story", ["Scenario and Then"]), B("b", 1, 0, 1, "A list of checks", ["[OK] or [FAIL] on each line"]), B("c", 2, 0, 1, "Notes in the code", ["the result after #-->"]),
    B("t", 0, 1, 3, "Testoor reads each one as it is", ["and gives one answer: which claims are true, and which are not"], "t"),
], [A("a", "t"), A("b", "t"), A("c", "t")],
    alt="A story, a list of checks and notes in the code are three ways of writing a test; Testoor reads all three and gives one answer.")

fig("s00-parts", 2, [
    B("a", 0, 0, 1, "I. A first test", ["How do I write one, and run it?"], "t"), B("b", 1, 0, 1, "II. What happened, and where", ["What did the run show me?"]),
    B("c", 0, 1, 1, "III. How far to trust a test", ["Would it notice a mistake?"]), B("d", 1, 1, 1, "IV. In your own project", ["How do I use it on my program?"]),
    B("e", 0, 2, 2, "V. No change without its tests", ["How do I let agents change my program, and stay sure of it?"], "h"),
], [A("a", "b"), A("c", "d")],
    alt="The five parts: a first test; what happened, and where; how far to trust a test; in your own project; no change without its tests.")

# ---- Part II
fig("s04-five", 2, [
    B("a", 0, 0, 1, "kept", ["it is true: nothing to do"], "g"), B("b", 1, 0, 1, "diverged", ["the result is different: find who is wrong"], "b"),
    B("c", 0, 1, 1, "unreached", ["the program stopped before it: repair, run again"], "b"), B("d", 1, 1, 1, "unjudged", ["its line did not run: make it run"], "t"),
    B("e", 0, 2, 2, "unperceived", ["only a person can say: look, or listen"], "p"),
], alt="The five verdicts: kept, diverged, unreached, unjudged, unperceived, each with what to do.")

fig("s05-who", 3, [
    B("a", 0, 0, 3, "Two results differ. You work out the right one, by yourself.", [], "p"),
    B("b", 0, 1, 1, "The program's", ["correct the test"], "t"), B("c", 1, 1, 1, "The test's", ["correct the program"], "h"),
    B("d", 2, 1, 1, "The wish changed", ["change the test, and say why"], ""),
], [A("a", "b"), A("a", "c"), A("a", "d")],
    alt="Two results differ; you work out the right one. If it is the program's, correct the test; if it is the test's, correct the program; if the wish changed, change the test and say why.")

fig("s06-graph", 3, [
    B("r", 0, 0, 1, "Receipt", ["writes one line"]), B("t", 1, 0, 1, "Total", ["the sum of the prices"]), B("v", 2, 0, 1, "Average", ["total by count"]),
    B("l", 0, 1, 1, "Largest", ["the largest price"]),
], [A("r", "l"), A("r", "t"), A("v", "t")],
    alt="Four functions: Receipt calls Largest and Total, and Average calls Total.")

fig("s07-tours", 4, [
    B("ta", 0, 0, 1, "test of Average", (), "t"), B("tt", 1, 0, 1, "test of Total", (), "t"), B("tl", 2, 0, 1, "test of Largest", (), "t"),
    B("v", 0, 1, 1, "Average", ["visited"], "g"), B("t", 1, 1, 1, "Total", ["visited twice"], "g"), B("l", 2, 1, 1, "Largest", ["visited"], "g"), B("r", 3, 1, 1, "Receipt", ["no visitor"], "b"),
], [A("ta", "v"), A("v", "t"), A("tt", "t"), A("tl", "l")],
    alt="The test of Average runs Average and Total, the test of Total runs Total, the test of Largest runs Largest; no test runs Receipt.")

fig("s08-impact", 4, [
    B("t", 1, 0, 1, "Total", ["changed"], "b"),
    B("v", 0, 1, 1, "Average", ["calls Total"]), B("r", 2, 1, 1, "Receipt", ["calls Total"]),
    B("tv", 0, 2, 1, "its test", ["run"], "t"), B("tt", 1, 2, 1, "test of Total", ["run"], "t"), B("tr", 2, 2, 1, "its test", ["run"], "t"), B("tl", 3, 2, 1, "test of Largest", ["can wait"], "g"),
], [A("t", "v"), A("t", "r"), A("t", "tt"), A("v", "tv"), A("r", "tr")],
    alt="Total changed: Average and Receipt depend on it, so the tests of Average, Total and Receipt run, and the test of Largest can wait.")

# ---- Part III
fig("s09-twice", 2, [
    B("h1", 0, 0, 1, "The test sets nothing", (), "head"), B("h2", 1, 0, 1, "The test sets the seed and the clock", (), "head"),
    B("a", 0, 1, 1, "Chance and time", ["free at each run"], "b"), B("b", 1, 1, 1, "Chance and time", ["Seed(7), clock at 1500 ms"], "g"),
    B("a1", 0, 2, 1, "kept, or diverged", ["which one, nobody knows"], "p"), B("b1", 1, 2, 1, "kept, each time", ["today and tomorrow"], "g"),
], [A("a", "a1"), A("b", "b1")],
    alt="When the test sets nothing, chance and time are free and the answer changes; when it sets the seed and the clock, the answer is the same at each run.")

fig("s10-ladder", 3, [
    B("a0", 0, 0, 1, "proved", (), "h"), B("b0", 1, 0, 2, "A checker read the code: true for every input", (), "p"),
    B("a1", 0, 1, 1, "exhausted", (), "g"), B("b1", 1, 1, 2, "Testoor tried every input inside a limit", (), "p"),
    B("a2", 0, 2, 1, "generalised", (), "g"), B("b2", 1, 2, 2, "Testoor tried many inputs", (), "p"),
    B("a3", 0, 3, 1, "exemplified", (), "t"), B("b3", 1, 3, 2, "A test ran it, and was kept", (), "p"),
    B("a4", 0, 4, 1, "observed", (), "b"), B("b4", 1, 4, 2, "It ran only in a test that was not kept", (), "p"),
    B("a5", 0, 5, 1, "named", (), "b"), B("b5", 1, 5, 2, "It exists, and no test ran it", (), "p"),
], alt="Six grades from top to bottom: proved, exhausted, generalised, exemplified, observed, named, each with how a function gets it.")

fig("s11-many", 3, [
    B("r", 0, 0, 1, "You", ["a rule, and the inputs that are possible"], "p"), B("t", 1, 0, 1, "Testoor", ["tries list after list"], "t"), B("o", 2, 0, 1, "The rule holds", ["for all the lists tried"], "g"),
    B("x", 1, 1, 1, "13, 48, 84", ["the rule breaks"], "b"), B("s", 2, 1, 1, "1, 1, 2", ["the smallest list that breaks it"], "b"),
], [A("r", "t"), A("t", "o"), A("t", "x"), A("x", "s")],
    alt="You write a rule and the possible inputs; Testoor tries lists. Either the rule holds for all, or one breaks it, 13, 48, 84, and Testoor makes it smaller: 1, 1, 2.")

fig("s12-mutants", 3, [
    B("p", 0, 0, 3, "A copy of the program, with one mistake put on purpose", ["and your tests run on it"], "t"),
    B("a", 0, 1, 1, "killed", ["a test noticed: good"], "g"), B("b", 1, 1, 1, "survived", ["the line ran, the claim asks too little"], "b"), B("c", 2, 1, 1, "unreached", ["a situation is missing"], "b"),
], [A("p", "a"), A("p", "b"), A("p", "c")],
    alt="One mistake is put into a copy of the program and the tests run on it. Killed: a test noticed. Survived: the line ran but the claim asks too little. Unreached: a situation is missing.")

# ---- Part IV
fig("s13-lines", 3, [
    B("a", 0, 0, 1, "A test in Haro", ["Then prints the lines"]), B("b", 1, 0, 1, "A test in Rust or Python", ["a small tool prints them for you"]), B("c", 2, 0, 1, "Any other test", ["you print them yourself"], "p"),
    B("t", 0, 1, 3, "Testoor reads the lines", ["how many claims were promised, and what became of each one"], "t"),
    B("r", 0, 2, 3, "The same verdicts, and the same record", (), "g"),
], [A("a", "t"), A("b", "t"), A("c", "t"), A("t", "r")],
    alt="Tests in Haro, in Rust or Python, and in any other language print the same short lines; Testoor reads them and gives the same verdicts.")

fig("s14-ran", 3, [
    B("l", 0, 0, 3, "largest has changed", ["which files of tests ran it, the last time?"], "b"),
    B("a", 0, 1, 1, "test_average", ["ran average and total: it can wait"], "g"), B("d", 1, 1, 1, "test_desk", ["ran ask and total: it can wait"], "g"), B("t", 2, 1, 1, "test_largest", ["ran largest: run it again"], "t"),
], [A("l", "t")],
    alt="The function largest changed. test_average and test_desk did not run it in the last run, so they can wait; test_largest ran it, so it runs again.")

fig("s15-check", 3, [
    B("p", 0, 0, 1, "Somebody proposes a change", ["a person, or an agent"], "p"), B("c", 1, 0, 1, "One command", ["what does it reach? what do the tests show?"], "t"), B("y", 2, 0, 1, "exit 0", ["the change may join the program"], "g"),
    B("n", 1, 1, 1, "exit 1", ["it waits, and the reason is printed"], "b"),
], [A("p", "c"), A("c", "y"), A("c", "n")],
    alt="A change is proposed; one command looks at what it reaches and what the tests show. Exit 0: the change may join. Exit 1: it waits, with the reason.")

fig("s16-questions", 2, [
    B("h1", 0, 0, 1, "Your question", (), "head"), B("h2", 1, 0, 1, "Where the page answers", (), "head"),
    B("a", 0, 1, 1, "How much did the tests run?"), B("a2", 1, 1, 1, "Section 1", (), "t"),
    B("b", 0, 2, 1, "What did no test run?"), B("b2", 1, 2, 1, "Section 2", (), "t"),
    B("c", 0, 3, 1, "Is anything wrong?"), B("c2", 1, 3, 1, "Section 4", (), "t"),
    B("d", 0, 4, 1, "What does the change touch?"), B("d2", 1, 4, 1, "Section 5", (), "t"),
], [A("a", "a2"), A("b", "b2"), A("c", "c2"), A("d", "d2")],
    alt="Four questions and the section of the report that answers each: how much ran, section 1; what did not, section 2; is anything wrong, section 4; what the change touches, section 5.")

# ---- Part V
fig("s17-gate", 3, [
    B("p", 0, 0, 1, "A refinement", ["which value, from what to what, who, and why"], "p"), B("c", 1, 0, 1, "The gate", ["may this author change this value?"], "t"), B("y", 2, 0, 1, "admitted", ["the new rules, and the way back"], "g"),
    B("n", 1, 1, 1, "refused", ["the reason, and what to do next"], "b"),
], [A("p", "c"), A("c", "y"), A("c", "n")],
    alt="A refinement names a value, its old and new amounts, its author and a reason. The gate asks whether this author may change this value. Admitted: the new rules and the way back are written. Refused: the reason, and what to do next.")

fig("s18-stages", 3, [
    B("r", 0, 0, 1, "The rules", ["may this author do it?"], "t"), B("t", 1, 0, 1, "The tests", ["what would the change do?"], "t"), B("y", 2, 0, 1, "KEPT", ["15 per cent: the shop gains 2"], "g"),
    B("a", 0, 1, 1, "refused", ["the agent, on the discount"], "b"), B("b", 1, 1, 1, "refused", ["30 per cent: the shop loses 1"], "b"),
], [A("r", "t"), A("t", "y"), A("r", "a"), A("t", "b")],
    alt="The gate asks the rules whether this author may do it; an agent on the discount is refused there. Then it asks the tests what the change would do: 30 per cent is refused, since the shop loses 1, and 15 per cent is kept, since the shop gains 2.")

fig("s19-same-words", 2, [
    B("w", 0, 0, 2, "Your order is on its way to you", ["1 claim kept, 1 claim unjudged"], "t"),
    B("a", 0, 1, 1, "Proposed by an agent", ["who will answer for it?"], "p"), B("o", 1, 1, 1, "Proposed by the owner", ["who has read it, and signs"], "p"),
    B("n", 0, 2, 1, "REFUSED", ["every claim must be true"], "b"), B("y", 1, 2, 1, "KEPT", ["the open claim stays written"], "g"),
], [A("w", "a"), A("w", "o"), A("a", "n"), A("o", "y")],
    alt="The same new words, with one claim kept and one unjudged. Proposed by an agent, the change is refused, since every claim must be true. Proposed by the owner, it is kept, and the open claim stays written.")

fig("s20-share", 2, [
    B("h1", 0, 0, 1, "Testoor prepares", (), "head"), B("h2", 1, 0, 1, "A person decides", (), "head"),
    B("a", 0, 1, 1, "The functions to read first", ["after a claim that is false"], "t"), B("a2", 1, 1, 1, "What to correct", ["the change, the program, or the claim"], "p"),
    B("b", 0, 2, 1, "A draft of the missing test", ["for a function that no test ran"], "t"), B("b2", 1, 2, 1, "What the result must be", ["from the promise"], "p"),
], [A("a", "a2"), A("b", "b2")],
    alt="After a false claim, Testoor prepares the list of functions to read first, and a person decides what to correct: the change, the program or the claim. For a function that no test ran, Testoor prepares a draft, and a person decides what the result must be.")

# ---- The last chapter and the conclusion
fig("s21-visits", 3, [
    B("h1", 0, 0, 1, "The visit", (), "head"), B("h2", 1, 0, 1, "The claim", (), "head"), B("h3", 2, 0, 1, "Who judges it", (), "head"),
    B("a", 0, 1, 1, "A sound"), B("a2", 1, 1, 1, "The bell is calm"), B("a3", 2, 1, 1, "An ear", (), "p"),
    B("b", 0, 2, 1, "A small language"), B("b2", 1, 2, 1, "This rule is refused"), B("b3", 2, 2, 1, "Examples that must be refused", (), "t"),
    B("c", 0, 3, 1, "Three versions"), B("c2", 1, 3, 1, "The new one is right"), B("c3", 2, 3, 1, "The old function", (), "t"),
    B("d", 0, 4, 1, "A guide"), B("d2", 1, 4, 1, "Type this, and see that"), B("d3", 2, 4, 1, "The program itself", (), "t"),
], [A("a", "a2"), A("a2", "a3"), A("b", "b2"), A("b2", "b3"), A("c", "c2"), A("c2", "c3"), A("d", "d2"), A("d2", "d3")],
    alt="Four visits. A sound: the bell is calm, judged by an ear. A small language: this rule is refused, judged by examples. Three versions of a function: the new one is right, judged by the old one. A guide: type this and see that, judged by running the program.")

fig("s22-principles", 3, [
    B("a", 0, 0, 1, "1. Read the tests", ["do not rewrite them"], "t"), B("b", 1, 0, 1, "2. Say exactly what happened", ["five verdicts"], "t"), B("c", 2, 0, 1, "3. See the graph", ["what a change reaches"], "t"),
    B("d", 0, 1, 1, "4. Write down what changes", ["the clock, and chance"], "t"), B("e", 1, 1, 1, "5. Grade the evidence", ["six grades"], "t"), B("f", 2, 1, 1, "6. Test the tests", ["do they notice?"], "t"),
    B("g", 0, 2, 3, "7. Keep a person's verdict", ["the agent proposes, the tests answer, and a person decides"], "p"),
], [A("d", "g"), A("e", "g"), A("f", "g")],
    alt="Seven principles: read the tests, say exactly what happened, see the graph, write down what changes, grade the evidence, test the tests, and keep a person's verdict: the agent proposes, the tests answer, and a person decides.")
