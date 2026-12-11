"""Tests for deterministic Book Codex assembly of Feuerbach's *Eigenschaften* (Nürnberg, 1822)."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.feuerbach.assemble import BOOK_DOCSRC, EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / BOOK_DOCSRC

_UNHEADED_EN_RE = re.compile(r"^(?:§§?\s+\d+(?:–\d+)?|Propositions?\s+\d+(?:–\d+)?)$")
_UNHEADED_DE_RE = re.compile(r"^(?:§§?\.\s+\d+(?:–\d+)?\.|\d+\.(?:–\d+\.)?\s+Satz\.)$")
_HEADED_UNITS_PARITY: dict[str, tuple[str, str]] = {
    "vorrede": ("Preface", "Vorrede"),
    "berichtigungen": ("Corrections", "Berichtigungen"),
    "tabulae": ("Plates I–IV", "Tab. I–IV"),
}
_EXPECTED_CONTAINERS: dict[str, str] = {
    "": "Properties of Remarkable Points of the Rectilinear Triangle",
    "abschnitt_1": "First Section: On the Centers of the Circles Touching the Three Sides of a Triangle",
    "abschnitt_2": (
        "Second Section: On the Intersection Point of the Perpendiculars Dropped "
        "from the Vertices of a Triangle onto the Opposite Sides"
    ),
    "abschnitt_3": "Third Section: On the Center of the Circle Circumscribed about a Triangle",
    "abschnitt_4": "Fourth Section: Determination of the Mutual Position of the Principal Points Considered Hitherto",
    "abschnitt_5": (
        "Fifth Section: Propositions Arising from Comparative Consideration and "
        "Mutual Combination of Those Hitherto Presented"
    ),
    "anhang": "Sixth Section: Appendix of Geometric Proofs of Some Propositions Hitherto Found",
}


def _parse_meta_and_headings(rst_path: Path) -> tuple[dict[str, str], list[tuple[str, str]]]:
    lines = rst_path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    for ln in lines:
        s = ln.strip()
        if not s:
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
        else:
            break

    headings: list[tuple[str, str]] = []
    for idx in range(len(lines) - 1):
        title = lines[idx].rstrip()
        ul = lines[idx + 1].strip()
        if title and not title.startswith((":", "..", " ")) and re.fullmatch(r"[=\-~^]{3,}", ul):
            assert len(ul) >= len(title), f"Short underline in {rst_path}:{idx + 1}: {title!r}"
            headings.append((ul[0], title))
    return meta, headings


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


def test_title_parity_1822_primary_sources() -> None:
    """Enforce 100% 1822 primary-source title, breadcrumb, H2, and colophon parity across tracks."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))

    # 1. All 7 collection containers carry authentic 1822 translated titles
    for rel, expected_title in _EXPECTED_CONTAINERS.items():
        idx_path = (DOC_BOOK / rel / "index.rst") if rel else (DOC_BOOK / "index.rst")
        _, headings = _parse_meta_and_headings(idx_path)
        assert headings and headings[0] == ("=", expected_title), f"Container H1 drift in {idx_path}"
        assert ":math:" not in headings[0][1]

    # Authentic German title page
    title_de_meta, title_de_heads = _parse_meta_and_headings(DOC_BOOK / "title-de.rst")
    expected_de_root = "Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks"
    assert title_de_meta.get("title") == expected_de_root
    assert title_de_heads and title_de_heads[0] == ("=", expected_de_root)

    # 2. All 28 units across EN, DE, Summary, and Notes
    for umeta in smap["units"]:
        ukey = str(umeta["unit"])
        unit_dir = DOC_BOOK / ukey
        en_meta, en_heads = _parse_meta_and_headings(unit_dir / "index.rst")
        de_meta, de_heads = _parse_meta_and_headings(unit_dir / "de.rst")
        _, sum_heads = _parse_meta_and_headings(unit_dir / "summary.rst")
        _, not_heads = _parse_meta_and_headings(unit_dir / "notes.rst")

        en_h1 = en_heads[0][1]
        de_h1 = de_heads[0][1]
        sum_h1 = sum_heads[0][1]
        not_h1 = not_heads[0][1]

        assert ":math:" not in en_h1
        assert ":math:" not in de_h1
        assert ":math:" not in sum_h1
        assert ":math:" not in not_h1

        if ukey in _HEADED_UNITS_PARITY:
            exp_en, exp_de = _HEADED_UNITS_PARITY[ukey]
            assert en_h1 == exp_en, f"{ukey} EN H1 mismatch: {en_h1!r}"
            assert de_h1 == exp_de, f"{ukey} DE H1 mismatch: {de_h1!r}"
        else:
            assert _UNHEADED_EN_RE.fullmatch(en_h1), f"{ukey} invented EN H1: {en_h1!r}"
            assert _UNHEADED_DE_RE.fullmatch(de_h1), f"{ukey} invented DE H1: {de_h1!r}"

        # Track-language breadcrumb & subtitle parity
        assert en_meta.get("breadcrumb_title") == en_h1
        assert de_meta.get("breadcrumb_title") == de_h1
        assert en_meta.get("subtitle"), f"{ukey} missing :subtitle: in EN"
        assert de_meta.get("subtitle"), f"{ukey} missing :subtitle: in DE"
        assert en_meta.get("excerpt"), f"{ukey} missing :excerpt: for collection card"

        # 1-to-1 H2 paragraph / proposition / plate parity between EN and DE
        en_h2 = [t for ch, t in en_heads if ch == "-"]
        de_h2 = [t for ch, t in de_heads if ch == "-"]
        assert len(en_h2) == len(de_h2), f"{ukey} H2 mismatch: EN={en_h2} vs DE={de_h2}"
        if ukey not in _HEADED_UNITS_PARITY:
            for h in en_h2:
                assert _UNHEADED_EN_RE.fullmatch(h), f"{ukey} invented EN H2: {h!r}"
            for h in de_h2:
                assert _UNHEADED_DE_RE.fullmatch(h), f"{ukey} invented DE H2: {h!r}"

        # Clean summary & notes H1 naming
        assert sum_h1 == f"{en_h1} — Summary", f"{ukey} Summary H1 drift: {sum_h1!r}"
        assert not_h1 == f"{en_h1} — Notes", f"{ukey} Notes H1 drift: {not_h1!r}"

        # Provenance colophon (zero legacy provenance tables)
        notes_text = (unit_dir / "notes.rst").read_text(encoding="utf-8")
        assert ".. container:: provenance-colophon" in notes_text
        assert "Folio Audit Trail & Scholarly Provenance" not in notes_text

    # 3. Every RST file under docsrc/feuerbach_1822/ has valid underlines and zero :math: in H1
    for rst_path in sorted(DOC_BOOK.rglob("*.rst")):
        _, heads = _parse_meta_and_headings(rst_path)
        for ch, title in heads:
            if ch == "=":
                assert ":math:" not in title, f":math: in H1 of {rst_path}: {title!r}"
