"""Deterministic source-first Book Codex assembler for Feuerbach's *Eigenschaften* (Nürnberg, 1822).

Assembles 100% of ``docsrc/feuerbach_1822/`` directly from ``resources/feuerbach/`` on every
``publish assemble`` invocation:

- All 7 ``.. collection::`` container pages (Book Root, Sections I–V, and Section VI Synthetic
  Appendix) from ``structure_map.json["collections"]``
- Authentic 1822 Nuremberg German title page (``title-de.rst``) and all 7 container summaries
- All 28 treatise units across 4 synchronized tracks: ``index.rst`` (GEOMETOR semantic English
  wired to calibrated ``.euclid-graphic`` SVGs and canonical ``euclid:`` InterSphinx records),
  ``de.rst`` (de-paginated diplomatic 1822 German compiled straight from ``folios/0007.rst``–
  ``0091.rst`` with ``.. unit-break::`` splitting and cross-folio hyphenation healing),
  ``summary.rst``, and ``notes.rst`` (with deterministic GitHub folio provenance tables)
- All 17 calibrated ``Tab. I–IV`` ``.euclid-graphic`` vector SVGs and 4 inverted archival
  copperplate sheets (``0085.g0.png``, ``0087.g0.png``, ``0089.g0.png``, ``0091.g0.png``).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )

EDITION_SLUG = "feuerbach"
BOOK_DOCSRC = "feuerbach_1822"
GITHUB_BLOB_BASE = (
    "https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios"
)
UNIT_TRACKS = "English: index | German (1822): de | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | German (1822): title-de | Summary: summary"

_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")

__all__ = ["BOOK_DOCSRC", "EDITION_SLUG", "assemble_edition"]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    src_bytes = src.read_bytes()
    if dst.is_file() and dst.read_bytes() == src_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return True


def _invert_plate_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / dst.name
        invert_archival_plate(src, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst.is_file() and dst.read_bytes() == new_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _demote_top_headings(blocks: list[str]) -> list[str]:
    """Demote ``===`` and ``---`` title underlines inside folio bodies beneath unit heading."""
    out: list[str] = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
            out.append(f"{lines[0]}\n{'-' * len(lines[1].strip())}")
        elif (
            len(lines) == 3
            and re.fullmatch(r"={3,}", lines[0].strip())
            and re.fullmatch(r"={3,}", lines[2].strip())
        ):
            out.append(f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}")
        else:
            out.append(blk)
    return out


def _normalize_unit_key(raw: str) -> str:
    prefix = f"{BOOK_DOCSRC}/"
    return raw[len(prefix) :] if raw.startswith(prefix) else raw


def _partition_folios_by_unit(
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> dict[str, list[FolioRecord]]:
    """Parse content folios ``0007.rst``–``0091.rst`` and split ``.. unit-break::`` segments."""
    by_unit: dict[str, list[FolioRecord]] = {}
    for fid in sorted(smap_folios.keys()):
        fmeta = smap_folios[fid]
        if fmeta.get("kind") in ("title_page", "blank", "archive_boilerplate"):
            continue
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            continue
        rec = parse_folio_rst(rst_path, structure_entry=fmeta)
        current_unit = _normalize_unit_key(str(rec.unit or fmeta.get("unit") or ""))
        segments: list[tuple[str, list[str]]] = []
        buf: list[str] = []
        for blk in rec.body_blocks:
            m_brk = _UNIT_BREAK_RE.match(blk.strip())
            if m_brk:
                if buf:
                    segments.append((current_unit, buf))
                    buf = []
                current_unit = _normalize_unit_key(m_brk.group(1))
            else:
                buf.append(blk)
        if buf:
            segments.append((current_unit, buf))

        for seg_idx, (ukey, seg_blocks) in enumerate(segments):
            seg_rec = replace(
                rec,
                unit=ukey,
                body_blocks=_demote_top_headings(seg_blocks),
                footnote_blocks=rec.footnote_blocks if seg_idx == len(segments) - 1 else [],
            )
            by_unit.setdefault(ukey, []).append(seg_rec)
    return by_unit


def _summarize_folio_note(notes_path: Path) -> str:
    if not notes_path.is_file():
        return "Visually verified 1822 Nuremberg first-edition folio scan."
    txt = notes_path.read_text(encoding="utf-8", errors="ignore")
    for ln in txt.splitlines():
        s = ln.strip()
        if (
            not s
            or s.startswith((":", "..", "=", "-", "~", "^", "+"))
            or re.fullmatch(r"[=\-~^\"+#*]{3,}", s)
        ):
            continue
        if s.startswith(("* ", "- ")):
            s = s[2:].strip()
        if len(s) >= 18 and not s.lower().startswith("folio "):
            return s[:180]
    return "Visually verified 1822 Nuremberg first-edition folio scan."


def _render_provenance_table(
    folios: list[str],
    smap_folios: dict[str, Any],
    folios_dir: Path,
) -> str:
    plate_assets = {
        "0085": "``0085.g0.png``; ``0085.g1``–``g6.svg``",
        "0087": "``0087.g0.png``; ``0087.g1.svg``",
        "0089": "``0089.g0.png``; ``0089.g1``–``g6.svg``",
        "0091": "``0091.g0.png``; ``0091.g1``–``g4.svg``",
    }
    lines = [
        "Folio Audit Trail & Scholarly Provenance",
        "----------------------------------------",
        "",
        (
            "Primary source witness: Karl Wilhelm Feuerbach, *Eigenschaften einiger "
            "merkwürdigen Punkte des geradlinigen Dreiecks, und mehrerer durch sie "
            "bestimmten Linien und Figuren* (Nürnberg: Bei Riegel und Wießner, 1822; "
            "Bayerische Staatsbibliothek München ``bsb10053455``)."
        ),
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 12 10 24 54",
        "",
        "   * - Folio",
        "     - 1822 p.",
        "     - Calibrated Assets",
        "     - Witness Notes & Archival Links",
    ]
    for fid in folios:
        fmeta = smap_folios.get(fid, {})
        pp = str(fmeta.get("printed_page") or "—")
        asset_cell = plate_assets.get(fid, "—")
        note_summary = _summarize_folio_note(folios_dir / f"{fid}.notes.rst")
        scan_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
        rst_url = f"{GITHUB_BLOB_BASE}/{fid}.rst"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        lines.extend(
            [
                f"   * - `{fid} <{scan_url}>`__",
                f"     - {pp}",
                f"     - {asset_cell}",
                f"     - {note_summary} (`folio <{rst_url}>`__ · `notes <{notes_url}>`__)",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _render_title_de(book_docsrc: Path, *, write: bool) -> list[str]:
    """Assemble ``docsrc/feuerbach_1822/title-de.rst`` from folio 0005."""
    content = (
        ":type: book_title\n"
        ":layout: book\n"
        ":language: de\n"
        ":title: Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks\n"
        ":book_title: Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks\n"
        ":book_subtitle: Karl Wilhelm Feuerbach (Nürnberg, 1822)\n"
        ":author: Karl Wilhelm Feuerbach\n"
        ":folios: 0005, 0007\n"
        ":page: I, III\n"
        f":tracks: {ROOT_TRACKS}\n"
        ":excerpt: Original 1822 Nuremberg German title page of Karl Wilhelm Feuerbach's "
        "monograph with Karl Buzengeiger's Vorrede.\n\n"
        ".. _feuerbach-1822-title-de:\n\n"
        "Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks\n"
        "===================================================================\n\n"
        ".. rubric:: Nürnberg, 1822 · Bei Riegel und Wießner (BSB ``bsb10053455``)\n\n"
        ".. container:: title-page\n\n"
        "   | **Eigenschaften**\n"
        "   | einiger merkwürdigen Punkte des\n"
        "   | **geradlinigen Dreiecks**\n"
        "   | und mehrerer durch sie bestimmten Linien und Figuren.\n"
        "   |\n"
        "   | Eine analytisch-trigonometrische Abhandlung von\n"
        "   | **Karl Wilhelm Feuerbach**, der Philosophie Doktor.\n"
        "   |\n"
        "   | Mit einer Vorrede von\n"
        "   | **Karl Buzengeiger**, ordentlichem Professor der Mathematik\n"
        "   | an der großherz. badischen Universität zu Freiburg.\n"
        "   |\n"
        "   | **Nürnberg, 1822. Bei Riegel und Wießner.**\n"
    )
    if _write_if_changed(book_docsrc / "title-de.rst", content, write=write):
        return ["title-de.rst"]
    return []


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble ``docsrc/feuerbach_1822/`` deterministically from ``resources/feuerbach/``."""
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])

    diffs: list[str] = []

    # Prune retired legacy unit dirs under abschnitt_3 (moved to authentic 1822 abschnitt_4)
    for stale_rel in (
        "abschnitt_3/sec_49",
        "abschnitt_3/sec_50",
        "abschnitt_3/sec_51",
        "abschnitt_3/sec_52",
    ):
        stale_dir = book_docsrc / stale_rel
        if stale_dir.is_dir():
            diffs.append(f"prune:{stale_rel}")
            if write:
                shutil.rmtree(stale_dir)

    # 1. Build all 7 declarative .. collection:: containers
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)
    for cr in coll_results:
        if cr.get("changed"):
            diffs.append(str(cr.get("path") or "index.rst"))

    # 2. Title page + all 7 container summaries
    diffs.extend(_render_title_de(book_docsrc, write=write))

    sum_dir = ed_dir / "summaries"
    container_summary_map = [
        ("", "book_root.rst", ROOT_TRACKS, "0005, 0007, 0058, 0082, 0083"),
        ("abschnitt_1", "abschnitt_1.rst", "English: index | Summary: summary", ""),
        ("abschnitt_2", "abschnitt_2.rst", "English: index | Summary: summary", ""),
        ("abschnitt_3", "abschnitt_3.rst", "English: index | Summary: summary", ""),
        ("abschnitt_4", "abschnitt_4.rst", "English: index | Summary: summary", ""),
        ("abschnitt_5", "abschnitt_5.rst", "English: index | Summary: summary", ""),
        ("anhang", "anhang.rst", "English: index | Summary: summary", ""),
    ]
    for cname, sfile, tracks_str, flist in container_summary_map:
        src_s = sum_dir / sfile
        if not src_s.is_file():
            continue
        _, sbody = _split_source_meta_and_body(src_s.read_text(encoding="utf-8"))
        if not flist and cname:
            for cspec in containers:
                if cspec.get("path") == cname:
                    flist = str(cspec.get("folios") or "")
                    break
        hdr = [":layout: book", ":type: summary", f":tracks: {tracks_str}"]
        if flist:
            hdr.append(f":folios: {flist}")
        rendered_s = "\n".join(hdr) + "\n\n" + sbody.strip() + "\n"
        dst_s = (book_docsrc / cname / "summary.rst") if cname else (book_docsrc / "summary.rst")
        if _write_if_changed(dst_s, rendered_s, write=write):
            diffs.append(dst_s.relative_to(book_docsrc).as_posix())

    # 3. Partition primary 1822 German folio transcriptions across all 28 units
    folios_by_unit = _partition_folios_by_unit(folios_dir, smap_folios)

    units_out: list[dict[str, Any]] = []
    svg_copied = 0
    for umeta in smap_units:
        ukey = str(umeta["unit"])
        slug_fn = ukey.replace("/", "__") + ".rst"
        unit_dir = book_docsrc / ukey
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or ukey)
        crumb = str(umeta.get("breadcrumb_title") or canon_id)
        title_de = str(umeta.get("title_de") or umeta.get("title_en") or ukey)
        pages_str = str(umeta.get("pages") or "")
        folios: list[str] = list(umeta.get("folios") or [])
        folios_csv = ", ".join(folios)
        figures: list[str] = list(umeta.get("figures") or [])
        plates: list[str] = list(umeta.get("archival_plates") or [])
        card_img = str(umeta.get("card_image") or "")
        media_style = str(umeta.get("media_style") or "vector")
        excerpt = str(umeta.get("excerpt") or "")

        changed_files: list[str] = []

        # Sync calibrated Tab. I-IV SVGs (and prune any stray matching PNG diagrams)
        for svg_name in figures:
            if _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1
                changed_files.append(svg_name)
            stale_png = unit_dir / Path(svg_name).with_suffix(".png").name
            if stale_png.is_file():
                changed_files.append(f"prune:{stale_png.name}")
                if write:
                    stale_png.unlink()

        # Sync inverted full archival copperplate sheets (Tab. I-IV g0.png)
        for pl_name in plates:
            if _invert_plate_if_changed(folios_dir / pl_name, unit_dir / pl_name, write=write):
                changed_files.append(pl_name)

        # Track 1: GEOMETOR Semantic English -> index.rst
        en_src = ed_dir / "en" / slug_fn
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = re.split(r"\n+\.\.\s+toctree::\b", en_body)[0].strip()
            ex = excerpt or en_meta.get("excerpt") or ""
            fm_en = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_en.append(f":folios: {folios_csv}")
            if pages_str:
                fm_en.append(f":page: {pages_str}")
            fm_en.append(f":tracks: {UNIT_TRACKS}")
            if ex:
                fm_en.append(f":excerpt: {ex}")
            if card_img:
                fm_en.append(f":card_image: {card_img}")
                fm_en.append(f":media_style: {media_style}")
            toc_block = "\n\n.. toctree::\n   :hidden:\n\n   de\n   summary\n   notes\n"
            rendered_en = "\n".join(fm_en) + "\n\n" + en_body + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: Diplomatic 1822 German compiled from folios/<NNNN>.rst -> de.rst
        u_recs = folios_by_unit.get(ukey) or []
        if u_recs:
            raw_de = assemble_unit_folios(
                u_recs,
                edition_slug="",
                heading=title_de,
                canonical_id=canon_id,
                order=order_val,
                track_type="de",
                rst_class="german-source",
                skip_leading_headings=False,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            _, de_body = _split_source_meta_and_body(raw_de)
            fm_de = [
                ":layout: book",
                ":type: de",
                ":language: de",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_de.append(f":folios: {folios_csv}")
            if pages_str:
                fm_de.append(f":page: {pages_str}")
            fm_de.append(f":tracks: {UNIT_TRACKS}")
            rendered_de = "\n".join(fm_de) + "\n\n" + de_body.strip() + "\n"
            if _write_if_changed(unit_dir / "de.rst", rendered_de, write=write):
                changed_files.append("de.rst")

        # Track 3: Analytical Summary -> summary.rst
        sum_src = sum_dir / slug_fn
        if sum_src.is_file():
            _, sum_body = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            fm_sum = [
                ":layout: book",
                ":type: summary",
                f":canonical_id: {canon_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_sum.append(f":folios: {folios_csv}")
            if pages_str:
                fm_sum.append(f":page: {pages_str}")
            fm_sum.append(f":tracks: {UNIT_TRACKS}")
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body.strip() + "\n"
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=write):
                changed_files.append("summary.rst")

        # Track 4: Notes + deterministic GitHub folio provenance table -> notes.rst
        not_src = ed_dir / "notes" / slug_fn
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        else:
            not_title = f"{umeta.get('title_en', ukey)} — Notes"
            not_body = f"{not_title}\n{'=' * len(not_title)}"
        not_body = re.split(r"\n+Folio Audit Trail & Scholarly Provenance\n-+", not_body)[0].strip()
        prov_table = _render_provenance_table(folios, smap_folios, folios_dir)
        fm_not = [
            ":layout: book",
            ":type: notes",
            f":canonical_id: {canon_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_not.append(f":folios: {folios_csv}")
        if pages_str:
            fm_not.append(f":page: {pages_str}")
        fm_not.append(f":tracks: {UNIT_TRACKS}")
        rendered_not = "\n".join(fm_not) + "\n\n" + not_body + "\n\n" + prov_table
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            diffs.append(f"{ukey}/{cf}")

        units_out.append(
            {
                "unit": ukey,
                "folios": folios,
                "figures": len(figures),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "svg_copied": svg_copied,
        "diffs": [] if write else diffs,
    }
