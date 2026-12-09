=========
Changelog
=========


0.2.2
-----
*2026-12-08*

- **fixed**: Escaped ``title``, ``aria-label``, ``data-ref``, and ``data-aliases`` in ``render.py`` via ``html.escape``, regenerated all 4 static construction SVGs (**46/46 SVGs pass strict XML parsing**), and added XML parsing assertions in ``tests/test_feuerbach.py``.
- **fixed**: Restored ``skip_leading_headings=False`` in ``assemble.py`` so multi-section range units preserve their opening German H2 subsection headings (``§. 3.``–``§. 71.``, ``1. Satz.``, ``Tab. I``) in 1-to-1 parity with English.
- **fixed**: Scrubbed remaining reading-track folio reference leaks at resource roots (**9/9 tests pass**, clean HTML & strict-XML EPUB 3).

0.2.1
-----
*2026-12-06*

- **Publication-Grade Title & Track-Language Parity**: Verified all 7 collection containers, 3 front/back-matter units, and 25 numbered paragraph/proposition units directly against the 1822 Nuremberg BSB 300-DPI scans (``0005``–``0085``), restoring Feuerbach's exact 1822 *Erster*–*Sechster Abschnitt* headings verbatim, replacing invented/mismatched German and English subtitles on unheaded units with authentic 1822 numbering (``§. 2.`` / ``§ 2``, ``5. Satz.`` / ``Proposition 5``), establishing 1-to-1 H2 parity across all 28 units, removing ``:math:`` from H1 headings, and moving all rich topical descriptions cleanly into ``:excerpt:``, ``summary.rst`` (``.. rubric::``), and ``notes.rst``.
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/feuerbach/assemble.py`` to use shared ``render_provenance_colophon``, hoisted section-opening German headings into clean rubrics without duplicate H1s, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added ``test_title_parity_1822_primary_sources`` in ``tests/test_assemble.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (511/511 badges resolved), ``pytest`` (9 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.0
-----
*2026-12-03*

- **Archival 1822 Primary-Source Folio Edition (96 Scans, 82 Content Folios)**: Ingested all 96 scans (``0001``–``0096``) of the Nürnberg first edition from Bayerische Staatsbibliothek München (``bsb10053455``) and audited every content page via multimodal vision into full diplomatic 1822 German ``<NNNN>.rst`` + philological ``<NNNN>.notes.rst``—restoring the authentic 6-*Abschnitt* print structure (*Dritter Abschnitt* ``§§ 45–48``, *Vierter Abschnitt* ``§§ 49–60``, *Fünfter Abschnitt* through ``§ 90``, *Sechster Abschnitt / Anhang* ``1.–9. Satz``) plus all 12 printed authorial *Berichtigungen* (``0083``).
- **Calibrated Original Copperplates (`Tab. I–IV`, `Fig. 1–17`) & Inverted Plates**: Calibrated all 17 original 1822 engraved diagrams as interactive 5-layer ``.euclid-graphic`` vector SVGs (``0085.g1..g6``, ``0087.g1``, ``0089.g1..g6``, ``0091.g1..g4``) wired to 1,316 live ``:g:`` bindings and 214 validated ``euclid:`` InterSphinx links across the complete unabridged GEOMETOR semantic English translation, plus all 4 inverted full copperplate sheets (``0085/0087/0089/0091.g0.png``) in the new ``tabulae`` unit.
- **Deterministic Source-First Codex & Collection Assembly**: Added ``src/geometor/feuerbach/assemble.py``, ``resources/feuerbach/structure_map.json`` (7 declarative ``.. collection::`` containers and 28 units), GitHub folio provenance tables on every ``notes.rst``, live ``docsrc/sources/_stats.rst.inc`` metrics, and ``tests/test_assemble.py``.

0.1.5
-----
*2026-12-01*

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.1.4
-----
*2026-11-15*

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3
-----
*2026-11-14*

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2
-----
*2026-11-14*

- Standardized Book Title Page, top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author/Translator profiles in ``People``, and English structural terminology.

0.1.1 (2026-11-13)
------------------

- Curated and mapped primary-source folio links across Euler (1765/1767) and Feuerbach (1822) treatises (115/115 directives resolved).

0.1.0 (2026-11-12)
------------------

* **Euler (1765/1767, E325) 4-Track Bilingual Book Codex** (``docsrc/euler_1765/``):
  Verbatim 1767 St. Petersburg Latin, original GEOMETOR English translation, mathematical summaries, and critical apparatus across §§ 1–34, documenting authentic 1767 printing *errata* on pp. 106 and 109.
* **Feuerbach (1822) 4-Track Bilingual Book Codex** (``docsrc/feuerbach_1822/``):
  Verbatim 1822 Nuremberg German, original GEOMETOR English translation, summaries, and critical apparatus covering Buzengeiger's *Vorrede* (pp. III–XVI), the analytical-trigonometric treatise (§§ 1–87, culminating in § 57 Feuerbach's Theorem), and the pure Euclidean synthetic *Anhang* (`1.–9. Satz`, pp. 56–62), including critical proof of the corrected § 51 / § 52 / § 60 orthocenter-excenter identities.
* **Exact Symbolic ``geometor.feuerbach`` Package**:
  30 exact rational-function polynomial proofs in SymPy, Euler's inverse cubic solver on ``(5, 6, 7)`` and ``(15, 13, 14)``, ``@proposition`` compass-and-straightedge ``Model(..., auto_intersect=False)`` constructions of ``X(1)..X(5)``, ``X(11) = (6, 8)``, and ``Fea, Feb, Fec``, plus four interactive ``.euclid-graphic`` SVGs and cross-corpus JSON concordance.
