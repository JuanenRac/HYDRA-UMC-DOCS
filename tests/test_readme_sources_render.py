# =============================================================================
# HYDRA-UMC-DOCS - tests/test_readme_sources_render.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Every README source builds its sections in the eight languages: nothing empty, no placeholder left, the numbers of the context are the ones written."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from hydra_umc_docs import readme_kit as K
from hydra_umc_docs import readme_universal as U

SRC = Path(__file__).resolve().parents[1] / "src" / "hydra_umc_docs" / "readme_src"
SOURCES = sorted(path.stem.replace("_", "-") for path in (SRC / "repos").glob("HYDRA_UMC*.py"))
PLACEHOLDER = re.compile(r"\{(?:n|req|cmd|note|tests|version|test_modules)\}")
TESTS = 4711
VERSION = "9.8.7"


class FixedContext(U.Context):
    """The context of a repository that has no tests folder, no structure file and no tools folder: only the numbers are given."""

    def tree(self, lg: str) -> str:
        return "tree"


def context(name: str, tmp_path: Path) -> FixedContext:
    repo = tmp_path / name
    repo.mkdir(exist_ok=True)
    (repo / "SHA256SUMS.txt").write_text("0" * 64 + "  models.tar" + chr(10), encoding="utf-8")  # the one source that quotes a file of its repository
    return FixedContext(repo, {"tests": {"count": TESTS}}, {"version": VERSION, "maturity": "functional"})


def test_there_is_a_source_for_the_family() -> None:
    assert len(SOURCES) >= 40
    assert "HYDRA-UMC-DOCS" in SOURCES and "HYDRA-UMC-VOICE-UI" in SOURCES


@pytest.mark.parametrize("name", SOURCES)
def test_a_source_builds_all_its_sections_in_every_language(name: str, tmp_path: Path) -> None:
    source = U.load_source(name)
    assert source.ICON and source.COMMENT
    assert all(len(badge) == 3 for badge in source.BADGES)
    ctx = context(name, tmp_path)
    previous: dict[str, str] = {}
    for lg in K.LGS:
        body = source.BODY(lg, ctx)
        assert body, (name, lg)
        assert body.get("role", "").strip(), (name, lg)
        for section, text in body.items():
            assert isinstance(text, str), (name, lg, section)
            assert not PLACEHOLDER.search(text), (name, lg, section)
        if "testing" in body:
            assert str(TESTS) in body["testing"], (name, lg)
        if hasattr(source, "DOCS"):
            assert all(isinstance(item, str) and item for item in source.DOCS(lg, ctx)), (name, lg)
        if hasattr(source, "TAGLINE"):
            assert source.TAGLINE(lg, ctx).strip()
        if hasattr(source, "HONESTY"):
            assert source.HONESTY(lg, ctx).strip()
        previous[lg] = body["role"]
    # the role is written once for each language, not copied from English
    assert len({previous[lg] for lg in ("en", "es", "de", "ja", "zh")}) == 5, name
    assert name.split("HYDRA-UMC-")[-1].split("-")[0].lower() in previous["en"].lower() or name in previous["en"], name


def test_a_context_counts_the_test_modules_from_the_files(tmp_path: Path) -> None:
    repo = tmp_path / "HYDRA-UMC-X"
    (repo / "tests" / "sub").mkdir(parents=True)
    for path in ("test_a.py", "test_b.py", "sub/test_c.py", "helper.py", "sub/notes.txt"):
        (repo / "tests" / path).write_text("", encoding="utf-8")
    ctx = U.Context(repo, {"tests": {"count": 3}}, {"version": "1.0.0", "maturity": "alpha"})
    assert (ctx.tests, ctx.version, ctx.maturity, ctx.test_modules) == (3, "1.0.0", "alpha", 3)
    assert U.Context(tmp_path / "HYDRA-UMC-NONE", {"tests": {"count": 0}}, {"version": "1", "maturity": "a"}).test_modules == 0
