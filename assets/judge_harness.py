# Test harness for programming exercises.
# Runs inside Pyodide in the learner's browser, and in CPython in CI, where
# scripts/check-exercises.py uses it to prove each reference solution passes.
import copy
import json
import math


def _norm(x):
    try:
        import numpy as np
        if isinstance(x, np.ndarray):
            return x.tolist()
        if isinstance(x, np.generic):
            return x.item()
    except ImportError:
        pass
    if isinstance(x, (list, tuple)):
        return [_norm(v) for v in x]
    if isinstance(x, dict):
        return {k: _norm(v) for k, v in x.items()}
    if isinstance(x, complex):
        return [x.real, x.imag]
    return x


def _close(a, b, tol):
    a, b = _norm(a), _norm(b)
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if math.isnan(b):
            return isinstance(a, float) and math.isnan(a)
        return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(_close(a[k], b[k], tol) for k in b)
    return a == b


def run_tests(code, entry, tests):
    ns = {"__name__": "__exercise__"}
    try:
        exec(compile(code, "<你的代码>", "exec"), ns)
    except Exception as e:  # syntax errors and import failures
        return [{"ok": False, "msg": f"{type(e).__name__}: {e}"[:400]}] * max(1, len(tests))
    fn = ns.get(entry)
    if not callable(fn):
        return [{"ok": False, "msg": f"没有找到函数 {entry}"}] * max(1, len(tests))
    out = []
    for t in tests:
        args = t.get("args", [])
        try:
            res = fn(*copy.deepcopy(args))
            if "assert" in t:
                env = {"result": res, "args": args, "math": math, "close": _close}
                try:
                    import numpy as np
                    env["np"] = np
                except ImportError:
                    pass
                ok = bool(eval(t["assert"], env))
            else:
                ok = _close(res, t["expect"], t.get("tol", 1e-9))
            out.append({"ok": ok, "got": repr(_norm(res))[:300]})
        except Exception as e:
            out.append({"ok": False, "msg": f"{type(e).__name__}: {e}"[:400]})
    return out


def run_payload(payload):
    p = json.loads(payload)
    return json.dumps(run_tests(p["code"], p["entry"], p["tests"]), ensure_ascii=False)
