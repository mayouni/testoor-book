# Run a file of unittest tests, and print each test's result as one of Testoor's lines.
# Typed as: python testoor_unittest.py NAME, where NAME is the test file's name without ".py".
import sys, unittest
import testoor_lines                      # the watcher: the name of each function that a test runs

class Lines(unittest.TestResult):
    def startTest(self, test):
        super().startTest(test)
        group = type(test).__name__       # a class of tests is a step
        if group != getattr(self, "group", None):
            self.group = group
            testoor_lines.stop(group)

    def addSuccess(self, test):           # unittest found the test right: a claim that is true
        testoor_lines.check(test._testMethodName, True)

    def addFailure(self, test, err):      # a comparison failed: a claim that is false
        testoor_lines.check(test._testMethodName, False)

    def addError(self, test, err):        # the test stopped with an error: a claim that is false
        testoor_lines.check(test._testMethodName, False)

suite = unittest.defaultTestLoader.loadTestsFromName(sys.argv[1])
testoor_lines.plan(suite.countTestCases())
suite.run(Lines())
