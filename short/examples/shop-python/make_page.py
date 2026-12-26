import subprocess
import sys

changed, version = sys.argv[1:3]
python = [sys.executable, "-m", "pytest_testoor"]


def run(*command, save=None):
    done = subprocess.run(command, stdout=subprocess.PIPE if save else None)
    if save:
        open(save, "wb").write(done.stdout)


# the run of the tests, with the graph of the program
run(*python, "manifest", "tests", save="tours.json")
run(*python, "graph", "shop", "--out", "lines.txt")
run("testoor", "graph", "--lines", "lines.txt", "--out", "graph.json")
run("testoor", "run", "tours.json", "--graph", "graph.json", "--ladder", "--json", save="run.json")

# what the change reaches, then the page
run("testoor", "impact", "graph.json", "--changed", changed, "--tours", "tests", "--suffix", ".py", save="impact.json")
run("testoor", "report", "run.json", "--graph", "graph.json", "--impact", "impact.json",
    "--title", "The shop", "--stamp", version, "--out", "report.md")
