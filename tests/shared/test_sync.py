import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[2] / "scripts" / "sync_shared.py"
spec = importlib.util.spec_from_file_location("sync_shared", SCRIPT)
sync_shared = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync_shared)

COPIES = list(sync_shared.copies())


@pytest.mark.parametrize(
    ("src", "dst"), COPIES, ids=[str(dst.relative_to(sync_shared.ROOT)) for _, dst in COPIES]
)
def test_skill_copy_matches_shared_source(src, dst):
    assert dst.exists() and not dst.is_symlink(), f"{dst} missing: run scripts/sync_shared.py"
    assert dst.read_bytes() == src.read_bytes(), f"{dst} is stale: run scripts/sync_shared.py"
