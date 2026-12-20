# Print the functions of a Python file and the calls between them, one fact a line,
# in the form that `testoor graph --lines` reads:
#   LANG|python              the language of the program
#   LOOKED|late              this tool looked for the calls that it cannot follow
#   FILE|path                the file
#   FUNC|name|line           a function and the line where it begins
#   CALL|from|to|static      `from` calls `to`, or gives `to` to another function to call
#   CALL|from|*|late|n       n calls in `from` that this tool cannot follow to a function
import ast, builtins, sys

# functions of Python that run a text as code
BY_TEXT = {"eval", "exec", "compile", "__import__"}

def refuse(node, what):
    sys.exit("graph_lines.py: line %d of %s holds %s: this tool does not read it" % (node.lineno, path, what))

path = sys.argv[1]
tree = ast.parse(open(path, encoding="utf-8").read())

# The tool reads plain functions written at the top of a file, and imports. It refuses the rest.
functions, imported = [], set()
for part in tree.body:
    if isinstance(part, ast.FunctionDef):
        if part.decorator_list:
            refuse(part, "a function with a decorator")
        functions.append(part)
    elif isinstance(part, (ast.Import, ast.ImportFrom)):
        imported |= {(a.asname or a.name).split(".")[0] for a in part.names}
    else:
        refuse(part, "something other than a function or an import")
names = [f.name for f in functions]
for f in functions:
    if names.count(f.name) > 1 or f.name in imported:
        refuse(f, "a name that the file gives twice")
    for node in ast.walk(f):
        if isinstance(node, (ast.Global, ast.Match)):
            refuse(node, "a `global` or a `match`")

def bound_in(f):
    """The names that a function gives a value to itself: a call of one of them is a call of a value."""
    own = set()
    for node in ast.walk(f):
        if isinstance(node, ast.arg):
            own.add(node.arg)
        elif isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
            own.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node is not f:
            own.add(node.name)
        elif isinstance(node, ast.alias):
            own.add((node.asname or node.name).split(".")[0])
        elif isinstance(node, ast.ExceptHandler) and node.name:
            own.add(node.name)
    return own

print("LANG|python")
print("LOOKED|late")
print("FILE|" + path)
for f in functions:
    print("FUNC|%s|%d" % (f.name, f.lineno))
for f in functions:
    own, used, late = bound_in(f), [], 0
    for node in ast.walk(f):
        # a function of the file, named in this one: called here, or given to another function to call
        if isinstance(node, ast.Name) and node.id in names and node.id not in own and node.id not in used:
            used.append(node.id)
        if not isinstance(node, ast.Call):
            continue
        callee = node.func
        if isinstance(callee, ast.Name) and callee.id not in own:
            if callee.id in names:
                continue
            # a function of Python itself, such as `sum`: the call leaves the program
            if callee.id not in imported and hasattr(builtins, callee.id) and callee.id not in BY_TEXT:
                continue
        late += 1
    for name in sorted(used, key=names.index):
        print("CALL|%s|%s|static" % (f.name, name))
    if late:
        print("CALL|%s|*|late|%d" % (f.name, late))
