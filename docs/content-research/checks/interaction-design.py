"""Check the navigation, prototype states, semantics, and arithmetic fixtures."""

from collections import deque
from dataclasses import dataclass, replace
from fractions import Fraction as F
from html.parser import HTMLParser
import json
from pathlib import Path


@dataclass(frozen=True)
class Prototype:
    stage: str = "list"
    slot: str = ""
    name: str = ""
    requests: int = 0
    active: int | None = None
    focus: str = "title"


def begin(model):
    request = model.requests + 1
    return replace(model, stage="pending", requests=request, active=request)


def dispatch(model, event, value=None):
    stage = model.stage
    if stage == "list" and event == "choose":
        return replace(model, stage="edit", slot=value, focus="contact")
    if stage in ("edit", "invalid", "failed") and event == "edit":
        name = model.name if value is None else value
        return replace(model, stage="edit", name=name, focus="contact")
    if stage == "edit" and event == "submit":
        if model.name.strip():
            return begin(model)
        return replace(model, stage="invalid", focus="contact")
    if stage == "failed" and event == "retry":
        return begin(model)
    if stage == "pending" and event in ("failed", "accepted") and value == model.active:
        if event == "failed":
            return replace(model, stage="failed", active=None, focus="retry")
        return replace(model, stage="done", active=None, focus="title")
    if stage in ("edit", "invalid", "failed") and event == "cancel":
        return Prototype(requests=model.requests)
    if stage == "done" and event == "leave":
        return Prototype(requests=model.requests)
    return model


def run_trace(events):
    states = [Prototype()]
    for event, value in events:
        states.append(dispatch(states[-1], event, value))
    return states


def navigation_paths(tree, root, goal):
    stack = [(root,)]
    result = []
    while stack:
        path = stack.pop()
        if path[-1] == goal:
            result.append(path)
        for child in tree.get(path[-1], ()):
            if child not in path:
                stack.append(path + (child,))
    return result


def next_focus(controls, current, step):
    index = controls.index(current) + step
    if 0 <= index < len(controls):
        return controls[index]
    return None


class Elements(HTMLParser):
    def __init__(self, fragment):
        super().__init__()
        self.nodes = []
        self.feed(fragment)

    def handle_starttag(self, tag, attrs):
        self.nodes.append((tag, dict(attrs)))


def contrast(light, dark):
    offset = F(1, 20)
    return (light + offset) / (dark + offset)


def shortest_paths(graph, start):
    queue = deque([start])
    distance = {start: 0}
    while queue:
        current = queue.popleft()
        for next_stage in graph[current]:
            if next_stage not in distance:
                distance[next_stage] = distance[current] + 1
                queue.append(next_stage)
    return distance


def controls(stage):
    return {
        "list": ("选择时段",),
        "edit": ("提交", "取消"),
        "invalid": ("修改资料", "取消"),
        "pending": (),
        "failed": ("重试", "修改资料", "取消"),
        "done": ("返回目录",),
    }[stage]


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/interaction-design.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"IX-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()
    example_events = [
        ("choose", "14:30"), ("submit", None), ("edit", "小林"), ("submit", None),
        ("submit", None), ("failed", 1), ("retry", None), ("accepted", 2),
    ]
    states = run_trace(example_events)
    assert [s.stage for s in states] == [
        "list", "edit", "invalid", "edit", "pending", "pending", "failed", "pending", "done"
    ]
    assert states[2].focus == "contact" and states[2].requests == 0
    assert states[5] == states[4] and states[6].slot == "14:30" and states[6].name == "小林"
    assert states[-1].requests == 2 and states[-1].slot == "14:30"
    print("lesson: list/edit/invalid/edit/pending/pending/failed/pending/done; two requests")

    old = {"首页": ["服务中心", "账户"], "服务中心": ["设施服务"],
           "设施服务": ["预约维修", "查看维修进度"], "账户": ["联系方式"]}
    new = {"首页": ["维修", "账户"], "维修": ["预约维修", "查看维修进度"],
           "账户": ["联系方式"]}
    targets = ("预约维修", "查看维修进度", "联系方式")
    assert [len(navigation_paths(old, "首页", goal)[0]) - 1 for goal in targets] == [3, 3, 2]
    assert [len(navigation_paths(new, "首页", goal)[0]) - 1 for goal in targets] == [2, 2, 2]
    assert all(len(navigation_paths(new, "首页", goal)) == 1 for goal in targets)
    print("IX-E01: depths 3,3,2 become 2,2,2; all three destinations remain reachable")

    paths = [
        ("首页", "维修", "预约维修"), ("首页", "帮助", "首页", "维修", "预约维修"),
        ("首页", "维修", "查看维修进度"), ("首页", "维修", "预约维修"), ("首页", "帮助"),
    ]
    success = [p for p in paths if p[-1] == "预约维修"]
    direct = [p for p in success if len(set(p)) == len(p)]
    assert F(len(success), len(paths)) == F(3, 5)
    assert F(len(direct), len(paths)) == F(2, 5)
    assert [len(p) - 1 for p in success] == [2, 4, 2]
    print("IX-E02: successful 3/5; direct 2/5; successful path lengths 2,4,2")

    covered = {"entry", "normal", "cancel"}
    all_scenarios = covered | {"validation", "pending", "retry"}
    assert len(covered) == 3 and len(all_scenarios) == 6
    assert all_scenarios - covered == {"validation", "pending", "retry"}
    print("IX-E03: static prototype covers 3/6 declared scenarios")

    trace = run_trace([
        ("choose", "09:00"), ("edit", "   "), ("submit", None), ("edit", "小周"),
        ("submit", None), ("failed", 1), ("edit", None), ("submit", None), ("accepted", 2),
    ])
    assert [s.stage for s in trace] == [
        "list", "edit", "edit", "invalid", "edit", "pending", "failed", "edit", "pending", "done"
    ]
    assert trace[3].requests == 0 and trace[3].slot == "09:00"
    assert (trace[7].slot, trace[7].name) == ("09:00", "小周")
    assert (trace[-1].requests, trace[-1].slot, trace[-1].name) == (2, "09:00", "小周")
    assert dispatch(trace[6], "cancel") == Prototype(requests=1)
    print("IX-E04: spaces rejected without a request; service-error edit preserves draft; cancel clears")

    trace = run_trace([
        ("choose", "10:00"), ("edit", "王"), ("submit", None), ("submit", None),
        ("failed", 1), ("retry", None), ("accepted", 1), ("accepted", 2),
    ])
    assert trace[3] == trace[4] and trace[3].active == 1
    assert trace[6] == trace[7] and trace[6].active == 2
    assert trace[-1].stage == "done" and trace[-1].requests == 2
    assert (trace[-1].slot, trace[-1].name) == ("10:00", "王")
    print("IX-E05: duplicate submit and stale reply ignored; active request 2 completes")

    order = ("back", "slot", "contact", "submit")
    assert next_focus(order, "contact", +1) == "submit"
    assert next_focus(order, "submit", -1) == "contact"
    assert next_focus(order, "back", -1) is None and next_focus(order, "submit", +1) is None
    assert states[2].focus == "contact"
    print("IX-E06: contact -> submit -> contact; focus leaves either list end")

    fragment = ('<label for="contact">联系人姓名</label>'
                '<input id="contact" aria-invalid="true" aria-describedby="contact-error">'
                '<p id="contact-error">请输入联系人姓名。</p>')
    nodes = Elements(fragment).nodes
    label, field, error = (attrs for _, attrs in nodes)
    assert label["for"] == field["id"] == "contact"
    assert field["aria-describedby"] == error["id"] == "contact-error"
    assert field["aria-invalid"] == "true"
    assert len({node["id"] for _, node in nodes if "id" in node}) == 2
    print("IX-E07: label and textual error have two distinct linked IDs")

    first = contrast(F(1), F(1, 4))
    second = contrast(F(1), F(18, 100))
    assert first == F(7, 2) and second == F(105, 23)
    assert first < F(9, 2) <= second
    print("IX-E08: contrast ratios 3.5 and 105/23; only the second meets 4.5")

    status_text = {"pending": "正在提交", "failed": "提交失败，请重试", "done": "已预约 14:30"}
    for stage, announcement in status_text.items():
        fragment = f'<p id="state" role="status">{announcement}</p>'
        assert Elements(fragment).nodes == [("p", {"id": "state", "role": "status"})]
        assert announcement in fragment and stage != "edit"
    assert len(set(status_text.values())) == 3
    print("IX-E09: three distinct text statuses share one status region")

    graph = {
        "list": ("edit",), "edit": ("edit", "invalid", "pending", "list"),
        "invalid": ("edit", "list"), "pending": ("failed", "done"),
        "failed": ("pending", "edit", "list"), "done": ("list",),
    }
    assert set(shortest_paths(graph, "list")) == set(graph)
    assert shortest_paths(graph, "list")["done"] == 3
    assert shortest_paths(graph, "invalid")["done"] == 3
    assert shortest_paths(graph, "failed")["done"] == 2
    assert all("done" not in allowed for stage, allowed in graph.items() if stage != "pending")
    print("IX-E10: six states reachable; distances to done 3,3,2")

    tests = ("keyboard", "cancel", "retry", "lookup")
    before, after = (True, True, False, False), (True, True, True, False)
    assert (sum(before), sum(after), len(tests)) == (2, 3, 4)
    assert [name for name, ok in zip(tests, after) if not ok] == ["lookup"]
    print("IX-E11: prototype checks improve from 2/4 to 3/4; lookup remains blocked")

    assert controls("edit") == ("提交", "取消") and controls("pending") == ()
    assert controls("failed") == ("重试", "修改资料", "取消")
    assert controls("done") == ("返回目录",) and "重试" not in controls("edit")
    print("IX-E12: pending has no enabled submission; failed has retry/edit/cancel")

    assert states[-1].stage == "done" and states[-1].name == "小林"
    assert dispatch(states[-1], "leave") == Prototype(requests=2)
    for stage in ("edit", "invalid", "failed"):
        draft = Prototype(stage=stage, slot="14:30", name="小林", requests=1)
        assert dispatch(draft, "cancel") == Prototype(requests=1)
    print("project: successful retry and three permitted explicit cancellations verified")


if __name__ == "__main__":
    main()
