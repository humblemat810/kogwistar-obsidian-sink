from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_release_metadata_matches_current_sink_version() -> None:
    metadata = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    lock = tomllib.loads((ROOT / "poetry.lock").read_text(encoding="utf-8"))
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    release_notes = (ROOT / "docs" / "release_0.2.10.md").read_text(encoding="utf-8")

    assert metadata["project"]["version"] == "0.2.10"
    assert (
        "kogwistar==0.8.15 ; python_version >= '3.12'"
        in metadata["project"]["dependencies"]
    )
    locked_core = next(
        package for package in lock["package"] if package["name"] == "kogwistar"
    )
    assert locked_core["version"] == "0.8.15"
    assert "ref: v0.8.15" in workflow
    assert "ref: v0.8.12" not in workflow
    assert "# Kogwistar Obsidian Sink 0.2.10" in release_notes
    assert "Release tag: `v0.2.10`" in release_notes
