# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
"""The reader of the test counts: it makes a report from glance.json and refuses a README that states another number."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("test_count_reader", ROOT / "tools" / "test_count_reader.py")
reader = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(reader)


def write_repo(workspace: Path, name: str, number: int) -> None:
    repo = workspace / name
    repo.mkdir()
    for readme in reader.README_NAMES:
        (repo / readme).write_text(f"![Tests](https://img.shields.io/badge/Tests-{number}%20passing-2ea44f.svg)\n\n| Tests | {number} |\n", encoding="utf-8")


def test_report_from_glance_and_check(tmp_path):
    glance = tmp_path / "glance.json"
    glance.write_text(json.dumps({"repos": {"A": {"tests": {"count": 5, "method": "exact"}}, "B": {"tests": {"count": 7}}}}), encoding="utf-8")
    report = tmp_path / "test-counts.json"
    assert reader.main(["from-glance", str(glance), "--out", str(report)]) == 0
    data = json.loads(report.read_text(encoding="utf-8"))
    assert data["repos"]["A"]["method"] == "exact" and data["repos"]["B"]["method"] == "approx"
    workspace = tmp_path / "ws"
    workspace.mkdir()
    write_repo(workspace, "A", 5)
    write_repo(workspace, "B", 9)
    assert reader.main(["check", str(report), "--workspace", str(workspace)]) == 0   # B is not exact: only a warning
    write_repo(workspace, "C", 1)
    data["repos"]["C"] = {"count": 2, "method": "exact", "kinds": {}}
    report.write_text(json.dumps(data), encoding="utf-8")
    assert reader.main(["check", str(report), "--workspace", str(workspace)]) == 1


def test_the_count_workflow_keeps_and_checks_the_report():
    workflow = (ROOT / ".github" / "workflows" / "count-tests.yml").read_text(encoding="utf-8")
    assert "name: test-counts" in workflow and "test_count_reader.py check" in workflow
