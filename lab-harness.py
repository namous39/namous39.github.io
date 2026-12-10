import builtins, sys, traceback, ast, json, io, code as _code
_lab_queue = []
def _lab_input(prompt=""):
    sys.stdout.write(str(prompt))
    if _lab_queue:
        v = _lab_queue.pop(0)
        sys.stdout.write(v + "\n")
        return v
    raise EOFError("input() needs a value. Type it in the Program input box, one line for each input() call.")
builtins.input = _lab_input
_lab_ns = {"__name__": "__main__"}
_lab_console = _code.InteractiveConsole(_lab_ns)
_SHOW = ("<editor>", "<console>", "<input>")
def _lab_print_exc():
    et, ev, tb = sys.exc_info()
    frames = [f for f in traceback.extract_tb(tb) if f.filename in _SHOW]
    out = []
    if frames:
        out.append("Traceback (most recent call last):\n")
        out += traceback.format_list(frames)
    out += traceback.format_exception_only(et, ev)
    sys.stderr.write("".join(out))
def _lab_set_input(text):
    _lab_queue[:] = text.splitlines() if text else []
def _lab_run(src):
    global _lab_ns, _lab_console
    _lab_ns = {"__name__": "__main__"}
    _lab_console = _code.InteractiveConsole(_lab_ns)
    try:
        c = compile(src, "<editor>", "exec")
        exec(c, _lab_ns)
    except SystemExit:
        pass
    except BaseException:
        _lab_print_exc()
def _lab_push(line):
    return bool(_lab_console.push(line))
def _lab_reset_console():
    global _lab_console
    _lab_console.resetbuffer()
def _lab_check(src, tests_json, forbid_json):
    tests = json.loads(tests_json); forbid = json.loads(forbid_json)
    res = {"ok": False, "error": None, "results": []}
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        res["error"] = f"SyntaxError on line {e.lineno}: {e.msg}"
        return json.dumps(res)
    used = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name): used.add(n.func.id)
            elif isinstance(n.func, ast.Attribute): used.add(n.func.attr)
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names: used.add(a.name.split(".")[-1])
    bad = [f for f in forbid if f in used]
    if bad:
        res["error"] = "This exercise asks you to write it yourself without " + ", ".join(f + "()" for f in bad) + "."
        return json.dumps(res)
    ns = {"__name__": "__lab_check__"}
    old = sys.stdout; sys.stdout = io.StringIO(); _lab_queue.clear()
    try:
        try:
            exec(compile(tree, "<editor>", "exec"), ns)
        except BaseException as e:
            res["error"] = f"Your code stopped with {type(e).__name__}: {e}"
            return json.dumps(res)
        allok = True
        for call, exp in tests:
            try:
                got = eval(call, ns)
                expected = eval(exp, {})
                if isinstance(expected, float) and isinstance(got, (int, float)) and not isinstance(got, bool):
                    ok = abs(got - expected) < 1e-9
                else:
                    ok = type(got) is type(expected) and got == expected
                res["results"].append({"call": call, "expect": exp, "got": repr(got), "ok": ok})
            except BaseException as e:
                ok = False
                res["results"].append({"call": call, "expect": exp, "got": f"{type(e).__name__}: {e}", "ok": False})
            allok = allok and ok
        res["ok"] = allok
    finally:
        sys.stdout = old
    return json.dumps(res)

# ---------- Interactive play mode: input() waits for the student to type ----------
import inspect as _inspect
class _LabAsyncify(ast.NodeTransformer):
    def __init__(self, names):
        self.names = names
    def visit_Call(self, node):
        self.generic_visit(node)
        if _lab_is_sleep(node):
            new = ast.Call(func=ast.Name(id="_lab_sleep", ctx=ast.Load()), args=node.args, keywords=node.keywords)
            return ast.copy_location(ast.Await(value=new), node)
        if isinstance(node.func, ast.Name) and node.func.id in self.names:
            return ast.copy_location(ast.Await(value=node), node)
        return node
    def visit_FunctionDef(self, node):
        self.generic_visit(node)
        if node.name in self.names:
            new = ast.AsyncFunctionDef(name=node.name, args=node.args, body=node.body,
                                       decorator_list=node.decorator_list, returns=node.returns,
                                       type_comment=node.type_comment, **({"type_params": node.type_params} if hasattr(node, "type_params") else {}))
            return ast.copy_location(new, node)
        return node
def _lab_is_sleep(n):
    # time.sleep(...) or sleep(...) after "from time import sleep"
    f = n.func
    return (isinstance(f, ast.Attribute) and f.attr == "sleep" and isinstance(f.value, ast.Name) and f.value.id == "time") or \
           (isinstance(f, ast.Name) and f.id == "sleep")
def _lab_asyncify(src):
    tree = ast.parse(src, "<editor>")
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    names = {"input"}
    changed = True
    while changed:
        changed = False
        for f in funcs:
            if f.name in names:
                continue
            for n in ast.walk(f):
                if isinstance(n, ast.Call) and (_lab_is_sleep(n) or (isinstance(n.func, ast.Name) and n.func.id in names)):
                    names.add(f.name); changed = True; break
    tree = ast.fix_missing_locations(_LabAsyncify(names).visit(tree))
    return compile(tree, "<editor>", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
async def _lab_sleep(secs=0):
    import asyncio
    sys.stdout.flush()
    await asyncio.sleep(min(float(secs), 5))
async def _lab_ainput(prompt=""):
    import js
    sys.stdout.write(str(prompt)); sys.stdout.flush()
    v = await js.labRequestInput(str(prompt))
    v = "" if v is None else str(v)
    sys.stdout.write(v + "\n"); sys.stdout.flush()
    return v
async def _lab_play(src):
    global _lab_ns, _lab_console
    _lab_ns = {"__name__": "__main__", "input": _lab_ainput, "_lab_sleep": _lab_sleep}
    _lab_console = _code.InteractiveConsole(_lab_ns)
    try:
        c = _lab_asyncify(src)
        r = eval(c, _lab_ns)
        if _inspect.iscoroutine(r):
            await r
    except SystemExit:
        pass
    except BaseException:
        _lab_print_exc()
    sys.stdout.flush(); sys.stderr.flush()
