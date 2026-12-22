import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

VALIDATE = Path(__file__).parents[3] / "shared" / "grill" / "validate.py"


def node(id, phase="behaviour", status="settled", answer="Yes", depends_on=()):
    return {
        "id": id,
        "phase": phase,
        "question": f"Question {id}?",
        "status": status,
        "answer": answer,
        "why": None,
        "depends_on": list(depends_on),
    }


VALID_TREE = {
    "feature": "Cancel orders",
    "phases": ["behaviour", "design"],
    "summary": {"behaviour": "Customers cancel before dispatch."},
    "nodes": [
        node("q1"),
        node("q2", status="assumed", answer="Keep the number", depends_on=["q1"]),
        node("q3", phase="design", status="open", answer=None, depends_on=["q1"]),
    ],
}


def run(tmp_path, tree):
    path = tmp_path / "tree.json"
    path.write_text(tree if isinstance(tree, str) else json.dumps(tree))
    return subprocess.run(
        [sys.executable, str(VALIDATE), str(path)], capture_output=True, text=True
    )


def tree_with(**changes):
    tree = copy.deepcopy(VALID_TREE)
    tree.update(changes)
    return tree


def test_valid_tree_passes(tmp_path):
    result = run(tmp_path, VALID_TREE)
    assert result.returncode == 0
    assert result.stdout.strip() == "ok"


@pytest.mark.parametrize(
    ("tree", "expected"),
    [
        (tree_with(extra=1), "root has unknown keys: ['extra']"),
        (tree_with(feature=""), "feature must be a non-empty string"),
        (tree_with(phases=[]), "phases must be a non-empty list"),
        (tree_with(phases=["a", "a"]), "phases must be unique"),
        (tree_with(summary={"nope": "x"}), "summary has unknown phase 'nope'"),
        (tree_with(nodes=[node("q1", answer=None)]), "node 'q1' is settled but has no answer"),
        (tree_with(nodes=[node("q1", status="assumed", answer=" ")]), "node 'q1' is assumed but has no answer"),
        (tree_with(nodes=[node("q1", status="open")]), "node 'q1' is open but has an answer"),
        (tree_with(nodes=[node("q1", status="maybe")]), "node 'q1'.status must be one of"),
        (tree_with(nodes=[node("q1", phase="later")]), "node 'q1' has unknown phase 'later'"),
        (tree_with(nodes=[node("q1"), node("q1")]), "node 'q1' is a duplicate id"),
        (tree_with(nodes=[{**node("q1"), "note": "x"}]), "nodes[0] has unknown keys: ['note']"),
        (tree_with(nodes=[{**node("q1"), "why": ""}]), "node 'q1'.why must be a non-empty string or null"),
        (tree_with(nodes=[node("q1", depends_on=["q9"])]), "node 'q1' depends on unknown node 'q9'"),
        (tree_with(nodes=[node("q1", depends_on=["q1"])]), "node 'q1' depends on itself"),
        (
            tree_with(nodes=[node("q1", depends_on=["q2"]), node("q2", phase="design")]),
            "node 'q1' (behaviour) depends on later-phase node 'q2' (design)",
        ),
        (
            tree_with(nodes=[node("q1", depends_on=["q2"]), node("q2", depends_on=["q1"])]),
            "dependency cycle: q1 -> q2 -> q1",
        ),
    ],
)
def test_invalid_tree_reports_error(tmp_path, tree, expected):
    result = run(tmp_path, tree)
    assert result.returncode == 1
    assert expected in result.stdout


def test_malformed_json_fails(tmp_path):
    result = run(tmp_path, "{not json")
    assert result.returncode == 1
    assert "error:" in result.stderr


def test_missing_argument_prints_usage():
    result = subprocess.run(
        [sys.executable, str(VALIDATE)], capture_output=True, text=True
    )
    assert result.returncode == 2
    assert "Usage" in result.stderr
