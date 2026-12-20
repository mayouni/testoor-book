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
        if str(test) in self.said:        # str(test) names the test and its class
            return
        self.said.add(str(test))
        name = getattr(test, "_testMethodName", None)
        if name is None:                  # an error before the tests of a class begin
            self.group = None
            testoor_lines.stop(str(test))
            name = "the tests of the class can begin"
        testoor_lines.check(name, true)
        if not true:                      # under a false claim: what was expected, and what unittest found
            found = "the test passed"
            if err:
                found = (err[0].__name__ + ": " + (str(err[1]).splitlines() or [""])[0]).rstrip(": ")
            print("    expected: %s" % expected)
            print("    got: %s" % found)

    def addSuccess(self, test):           # unittest found the test right: a claim that is true
        self.claim(test, True)

    def addFailure(self, test, err):      # a comparison failed: a claim that is false
        self.claim(test, False, "the comparison to be true", err)

    def addError(self, test, err):        # the test halted with an error: a claim that is false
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
