"""Tests for deterministic Book Codex assembly of Feuerbach's *Eigenschaften* (Nürnberg, 1822)."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.feuerbach.assemble import BOOK_DOCSRC, EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / BOOK_DOCSRC


def test_structure_map_complete_96_folios() -> None:
    """All 96 archival 1822 scans are mapped (82 content + 14 non-content)."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios = smap["folios"]
    assert len(folios) == 96
    assert len(smap["units"]) == 28
    assert len(smap["collections"]) == 7
    folios_dir = ED_DIR / "folios"
    for fid, entry in folios.items():
        assert (folios_dir / f"{fid}.png").is_file(), f"Missing scan {fid}.png"
        if entry["kind"] not in ("blank", "archive_boilerplate"):
            assert (folios_dir / f"{fid}.rst").is_file(), f"Missing transcription {fid}.rst"
            assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing notes {fid}.notes.rst"


def test_calibrated_17_copperplate_svgs_contract() -> None:
    """All 17 Tab. I-IV figures are valid 5-layer .euclid-graphic SVGs with zero <script> tags."""
    folios_dir = ED_DIR / "folios"
    expected_layers = ["graphics", "highlights", "elements", "points", "labels"]
    svgs = sorted(folios_dir.glob("00??.g*.svg"))
    assert len(svgs) == 17
    for svg_path in svgs:
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        assert "euclid-graphic" in (root.attrib.get("class") or "")
        assert root.attrib.get("viewBox")
        assert not [el for el in root.iter() if el.tag.endswith("script")]
        layer_ids = [
            el.attrib.get("data-layer")
            for el in root
            if el.tag.endswith("g") and el.attrib.get("data-layer") in expected_layers
        ]
        assert layer_ids == expected_layers, f"{svg_path.name} layers mismatch: {layer_ids}"


def test_assemble_edition_idempotent_zero_diffs() -> None:
    """Dry-run assembly passes strict structure audit (0 stubs) and reports zero docsrc drift."""
    res = assemble_edition(REPO_ROOT, write=False)
    assert res["edition"] == EDITION_SLUG
    assert res["audit"]["ok"] is True
    assert res["audit"]["stub_rst"] == []
    assert res["audit"]["missing_graphic_json"] == []
    assert res["collections_count"] == 7
    assert len(res["units"]) == 28
    assert res["diffs"] == [], f"Out-of-sync assembled files: {res['diffs']}"
    for u in res["units"]:
        assert u["changed_files"] == [], f"Unit {u['unit']} drifted: {u['changed_files']}"
    # All 4 inverted archival copperplate sheets present
    for plate in ("0085.g0.png", "0087.g0.png", "0089.g0.png", "0091.g0.png"):
        assert (DOC_BOOK / "tabulae" / plate).is_file()
    # Zero routine diagram PNGs in docsrc/
    for k in range(1, 7):
        assert not list(DOC_BOOK.rglob(f"*.g{k}.png"))
