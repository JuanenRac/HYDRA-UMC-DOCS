# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
"""The safety note and the hardware statements say what has been tried on the bench, and no more."""
import json
from pathlib import Path

import pytest

from hydra_umc_docs.readme_claims_text import NOTE

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("code", sorted(NOTE))
def test_the_note_names_the_machines_that_have_been_moved(code):
    assert "Parol6" in NOTE[code] and "CNC" in NOTE[code] and "CAN" in NOTE[code]


@pytest.mark.parametrize("name", ["ANDROID-CONTROL", "DSI", "WATCH", "SUITE", "BRIDGE-CNC", "BRIDGE-OPENPNP", "BRIDGE-PRINTER3D"])
def test_what_was_tried_on_the_bench_is_stated_as_bench(name):
    repos = json.loads((ROOT / "data" / "glance.json").read_text(encoding="utf-8"))["repos"]
    assert repos["HYDRA-UMC-" + name]["hardware"] == "bench"
