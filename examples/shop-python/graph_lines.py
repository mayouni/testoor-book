# Print the functions of a Python file and the calls between them, one fact a line,
# in the form that `testoor graph --lines` reads:
#   LANG|python              the language of the program
#   LOOKED|late              this tool looked for calls whose function it cannot name
#   FILE|path                the file
#   FUNC|name|line           a function and the line where it begins
#   CALL|from|to|static      a call from one function of the file to another
#   CALL|from|*|late|n       n calls in a function whose function this tool cannot name
import ast, builtins, sys

# functions of Python that reach a function by a name made while the program runs
BY_NAME = {"getattr", "eval", "exec", "globals", "locals", "vars", "__import__"}

path = sys.argv[1]
tree = ast.parse(open(path, encoding="utf-8").read())

# this tool reads functions written at the top of a file, and refuses a file that holds anything else
for part in tree.body:
    if not isinstance(part, (ast.FunctionDef, ast.Import, ast.ImportFrom)):
        sys.exit("graph_lines.py: line %d of %s is not a function: this tool does not read it" % (part.lineno, path))

functions = [part for part in tree.body if isinstance(part, ast.FunctionDef)]
names = {f.name for f in functions}

print("LANG|python")
print("LOOKED|late")
print("FILE|" + path)
for f in functions:
    print("FUNC|%s|%d" % (f.name, f.lineno))
for f in functions:
    # the names that the function itself gives a value to: a call of one of them is a call of a value
    own = {a.arg for a in f.args.args}
    own |= {n.id for n in ast.walk(f) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    late = 0
    for call in ast.walk(f):
        if not isinstance(call, ast.Call):
            continue
        callee = call.func
        if isinstance(callee, ast.Name) and callee.id not in own:
            if callee.id in names:
                print("CALL|%s|%s|static" % (f.name, callee.id))
                continue
            if hasattr(builtins, callee.id) and callee.id not in BY_NAME:
                continue
        late += 1
    if late:
        print("CALL|%s|*|late|%d" % (f.name, late))
