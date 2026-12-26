import json
import subprocess
import sys

python = [sys.executable, "-m", "pytest_testoor"]


def run(*command, save=None):
    done = subprocess.run(command, stdout=subprocess.PIPE if save else None)
    if save:
        open(save, "wb").write(done.stdout)
    return done.returncode


# what changed since the branch main, new files included
run("git", "add", "--intent-to-add", "shop", "tests")
run("git", "diff", "main", save="change.diff")

# the graph of the program, and what the change reaches in it
run(*python, "graph", "shop", "--out", "lines.txt")
run("testoor", "graph", "--lines", "lines.txt", "--out", "graph.json")
run("testoor", "impact", "graph.json", "--diff", "change.diff", save="impact.json")

# the tests, and what the team demands
run(*python, "manifest", "tests", save="tours.json")
tours = json.load(open("tours.json"))
tours["run"]["evidence"] = {"floor": {"min_grade": "exemplified", "over": "impact"}}
json.dump(tours, open("tours.json", "w"))

sys.exit(run("testoor", "run", "tours.json", "--graph", "graph.json",
             "--impact", "impact.json", "--values", "--prose"))
