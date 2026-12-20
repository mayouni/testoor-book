# What a test written in Python needs to be read by Testoor: three functions that print
# Testoor's lines, and a watcher that prints the name of each function of the program
# the first time the test runs it.
import sys

PROGRAM = "shop.py"                       # the file of the program that the tests test

def plan(n):
    print("[testoor plan %d]" % n)

def stop(title):
    print("[testoor stop %s]" % title)

def check(text, cond):
    print("[testoor %s %s]" % ("ok" if cond else "fail", text))

_seen = set()

def _watch(frame, event, arg):
    if event == "call" and frame.f_code.co_filename.endswith(PROGRAM):
        name = frame.f_code.co_name
        if name != "<module>" and name not in _seen:
            _seen.add(name)
            print("[testoor node %s]" % name)

sys.setprofile(_watch)
