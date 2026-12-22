#!/usr/bin/env python3
"""Validate a grill design-tree JSON file. Usage: python3 validate.py <tree.json>"""

import json
import sys

ROOT_KEYS = {"feature", "phases", "summary", "nodes"}
NODE_KEYS = {"id", "phase", "question", "status", "answer", "why", "depends_on"}
STATUSES = {"open", "settled", "assumed"}


def is_text(value):
    return isinstance(value, str) and value.strip() != ""


def validate(tree):
    errors = []
    if not isinstance(tree, dict):
        return ["root must be an object"]

    missing, extra = ROOT_KEYS - tree.keys(), tree.keys() - ROOT_KEYS
    if missing:
        errors.append(f"root missing keys: {sorted(missing)}")
    if extra:
        errors.append(f"root has unknown keys: {sorted(extra)}")

    if not is_text(tree.get("feature")):
        errors.append("feature must be a non-empty string")

    phases = tree.get("phases")
    if not (isinstance(phases, list) and phases and all(is_text(p) for p in phases)):
        errors.append("phases must be a non-empty list of non-empty strings")
        phases = []
    elif len(set(phases)) != len(phases):
        errors.append("phases must be unique")
    order = {p: i for i, p in enumerate(phases)}

    summary = tree.get("summary")
    if not isinstance(summary, dict):
        errors.append("summary must be an object keyed by phase")
    else:
        for phase, text in summary.items():
            if phase not in order:
                errors.append(f"summary has unknown phase {phase!r}")
            if not is_text(text):
                errors.append(f"summary[{phase!r}] must be a non-empty string")

    nodes = tree.get("nodes")
    if not isinstance(nodes, list):
        errors.append("nodes must be a list")
        return errors

    by_id = {}
    for i, node in enumerate(nodes):
        where = f"nodes[{i}]"
        if not isinstance(node, dict):
            errors.append(f"{where} must be an object")
            continue
        missing, extra = NODE_KEYS - node.keys(), node.keys() - NODE_KEYS
        if missing:
            errors.append(f"{where} missing keys: {sorted(missing)}")
        if extra:
            errors.append(f"{where} has unknown keys: {sorted(extra)}")

        node_id = node.get("id")
        if not is_text(node_id):
            errors.append(f"{where}.id must be a non-empty string")
            continue
        where = f"node {node_id!r}"
        if node_id in by_id:
            errors.append(f"{where} is a duplicate id")
            continue
        by_id[node_id] = node

        if node.get("phase") not in order:
            errors.append(f"{where} has unknown phase {node.get('phase')!r}")
        if not is_text(node.get("question")):
            errors.append(f"{where}.question must be a non-empty string")
        status = node.get("status")
        if status not in STATUSES:
            errors.append(f"{where}.status must be one of {sorted(STATUSES)}")
        answer = node.get("answer")
        if status in ("settled", "assumed") and not is_text(answer):
            errors.append(f"{where} is {status} but has no answer")
        if status == "open" and answer is not None:
            errors.append(f"{where} is open but has an answer")
        if node.get("why") is not None and not is_text(node.get("why")):
            errors.append(f"{where}.why must be a non-empty string or null")
        deps = node.get("depends_on")
        if not (isinstance(deps, list) and all(isinstance(d, str) for d in deps)):
            errors.append(f"{where}.depends_on must be a list of ids")
            node["depends_on"] = []

    for node_id, node in by_id.items():
        for dep in node["depends_on"]:
            if dep == node_id:
                errors.append(f"node {node_id!r} depends on itself")
            elif dep not in by_id:
                errors.append(f"node {node_id!r} depends on unknown node {dep!r}")
            elif order.get(by_id[dep].get("phase"), -1) > order.get(node.get("phase"), -1):
                errors.append(
                    f"node {node_id!r} ({node.get('phase')}) depends on later-phase "
                    f"node {dep!r} ({by_id[dep].get('phase')})"
                )

    errors.extend(find_cycles(by_id))
    return errors


def find_cycles(by_id):
    state, errors = {}, []

    def visit(node_id, path):
        state[node_id] = "visiting"
        for dep in by_id[node_id]["depends_on"]:
            if dep not in by_id or dep == node_id:
                continue
            if state.get(dep) == "visiting":
                cycle = path[path.index(dep):] + [dep]
                errors.append(f"dependency cycle: {' -> '.join(cycle)}")
            elif dep not in state:
                visit(dep, path + [dep])
        state[node_id] = "done"

    for node_id in by_id:
        if node_id not in state:
            visit(node_id, [node_id])
    return errors


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1]) as f:
            tree = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    errors = validate(tree)
    if errors:
        for error in errors:
            print(f"error: {error}")
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
