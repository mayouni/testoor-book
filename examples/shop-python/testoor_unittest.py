# Run a file of unittest tests, and print each test's result as one of Testoor's lines.
# Typed as: python testoor_unittest.py NAME, where NAME is the test file's name without ".py".
import sys, unittest
import testoor_lines                      # the watcher: the name of each function that a test runs

class Lines(unittest.TestResult):
    said = set()                          # the tests whose claim is printed: one line for each test

    def startTest(self, test):
        super().startTest(test)
        group = type(test).__name__       # a class of tests is a step
        if group != getattr(self, "group", None):
            self.group = group
            testoor_lines.stop(group)

    def claim(self, test, true, expected="", err=None):
        name = getattr(test, "_testMethodName", str(test))
        if name in self.said:
            return
        self.said.add(name)
        testoor_lines.check(name, true)
        if not true:                      # under a false claim: what was expected, and what unittest found
            print("    expected: %s" % expected)
            print("    got: %s" % ("%s: %s" % (err[0].__name__, str(err[1]).splitlines()[0]) if err else "the test passed"))

    def addSuccess(self, test):           # unittest found the test right: a claim that is true
        self.claim(test, True)

    def addFailure(self, test, err):      # a comparison failed: a claim that is false
        self.claim(test, False, "the comparison to be true", err)

    def addError(self, test, err):        # the test stopped with an error: a claim that is false
        self.claim(test, False, "no error", err)

    def addSubTest(self, test, subtest, err):   # a part of a test failed: the test's claim is false
        if err is not None:
            self.claim(test, False, "every part of the test to pass", err)

    def addExpectedFailure(self, test, err):    # the test failed, as its author said that it would
        self.claim(test, True)

    def addUnexpectedSuccess(self, test):       # the test passed, and its author said that it would fail
        self.claim(test, False, "the test to fail, as its author marked it")

    # a test that unittest skips prints no line: Testoor counts it as a claim that it could not judge

suite = unittest.defaultTestLoader.loadTestsFromName(sys.argv[1])
testoor_lines.plan(suite.countTestCases())
suite.run(Lines())
