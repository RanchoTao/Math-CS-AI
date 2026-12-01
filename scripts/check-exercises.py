#!/usr/bin/env python3
"""Run every programming exercise's reference solution against its own tests.

The learner's browser runs the same harness (assets/judge_harness.py) in
Pyodide, so a reference that passes here proves the hidden tests are solvable
and agree with the published solution.

Usage: python3 scripts/check-exercises.py [slug ...]
Exit code 1 if any reference fails a test.
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "assets"))
from judge_harness import run_tests  # noqa: E402


def main(argv):
    files = sorted(glob.glob(os.path.join(ROOT, "content/pages/*.json")))
    if argv:
        files = [f for f in files if os.path.basename(f)[:-5] in argv]
    failures, checked = [], 0
    stats = {"pages": 0, "judged_pages": 0, "exercises": 0, "auto": 0, "code": 0, "rubric_only": 0}
    for f in files:
        page = json.load(open(f, encoding="utf-8"))
        ex = page.get("exercises", [])
        stats["pages"] += 1
        stats["exercises"] += len(ex)
        if ex and all("stem" in e for e in ex):
            stats["judged_pages"] += 1
        for e in ex:
            if "stem" not in e:
                continue
            if e.get("answers"):
                stats["auto"] += 1
            if e.get("code"):
                stats["code"] += 1
            if not e.get("answers") and not e.get("code"):
                stats["rubric_only"] += 1
            code = e.get("code")
            if not code:
                continue
            checked += 1
            res = run_tests(code.get("reference", ""), code.get("entry", ""), code.get("tests", []))
            bad = [i for i, r in enumerate(res) if not r.get("ok")]
            if bad:
                detail = "; ".join(f"用例{i + 1}: {res[i].get('msg') or res[i].get('got')}" for i in bad[:3])
                failures.append(f"{page['slug']} {e.get('id')}: 参考解未通过 {len(bad)}/{len(res)} 个用例 — {detail}")
            # the starter must not already pass (otherwise the exercise is empty)
            starter = run_tests(code.get("starter", ""), code.get("entry", ""), code.get("tests", []))
            if starter and all(r.get("ok") for r in starter):
                failures.append(f"{page['slug']} {e.get('id')}: 起始代码不改就能通过全部用例")
    for line in failures:
        print("FAIL:", line)
    print(f"判题格式：{stats['judged_pages']}/{stats['pages']} 页；{stats['exercises']} 题中 自动判分 {stats['auto']}、编程 {stats['code']}、只有评分要点 {stats['rubric_only']}；"
          f"已运行 {checked} 道编程题的参考解，失败 {len(failures)}。")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
