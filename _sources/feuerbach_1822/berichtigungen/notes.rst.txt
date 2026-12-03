:layout: book
:type: notes
:canonical_id: Berichtigungen (Notes)
:breadcrumb_title: Notes
:order: 8
:folios: 0083
:page: [63]
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-berichtigungen:

Critical & Philological Notes — 1822 Corrections (*Berichtigungen*)
===================================================================

.. rubric:: Complete Scholarly Cross-Index of All 12 Printed Errata & Unrecorded Slips (Folio 0083)

1. Complete Cross-Index of the Twelve 1822 *Berichtigungen*
-----------------------------------------------------------

Every entry on unnumbered p. ``[63]`` (folio ``0083``) uses standard 19th-century German errata abbreviations: ``S.`` (*Seite*, page), ``Z.`` (*Zeile*, line), ``v. O.`` (*von Oben*, from top), ``v. U.`` (*von Unten*, from bottom), ``st.`` (*statt*, instead of), and ``l.`` (*lies*, read). All twelve entries have been verified directly against the corresponding 300-DPI Bayerische Staatsbibliothek page scans:

.. list-table::
   :header-rows: 1
   :widths: 6 12 10 10 22 40

   * - No.
     - 1822 Locus
     - Folio
     - Section
     - Category
     - Witness Reading → Authorial Correction
   * - 1
     - ``S. 1 Z. 11 v. U.``
     - ``0021``
     - § 1
     - Grammar
     - *Durchschnittspunkt des ... Geraden* → *der ... Geraden* ("intersection of the straight lines")
   * - 2
     - ``S. 5 Z. 11 v. O.``
     - ``0025``
     - § 8
     - Punctuation
     - *nach einer bekannten Eigenschaft, des Kreises* → *nach einer bekannten Eigenschaft des Kreises,* (comma shifted from before *des* to after *Kreises*)
   * - 3
     - ``S. 8 Z. 9 v. U.``
     - ``0028``
     - § 11
     - Orthography
     - *Sezt man hierinn* → *hierin*
   * - 4
     - ``S. 16 Z. 4 v. O.``
     - ``0036``
     - § 19
     - Dittography
     - *doppelten Inhalt Inhalt des letzten Dreiecks* → omit duplicate *Inhalt*
   * - 5
     - ``S. 16 Z. 11 v. O:``
     - ``0036``
     - § 20
     - Fraktur sort
     - *aus* (long-s *auſ*) → *auf* (*auf die beiden andern Seiten*; note errata sheet itself prints a colon ``O:``)
   * - 6
     - ``S. 40 Z. 7 v. O.``
     - ``0060``
     - § 60
     - Math notation
     - :math:`\cos .\, SKO` → :math:`\cos SKO` (removes stray period)
   * - 7
     - ``S. 40 Z. 7 v. U.``
     - ``0060``
     - § 60
     - Turned sort
     - *Qnadrate* (inverted ``u``) → *Quadrate* (note errata sheet prints comma ``l,``)
   * - 8
     - ``S. 43 Z. 9 v. O.``
     - ``0063``
     - § 63
     - Math symbol
     - :math:`DEF` → :math:`\triangle DEF` (restores triangle symbol)
   * - 9
     - ``S. 43 Z. 5 v. U.``
     - ``0063``
     - § 63
     - Omitted article
     - *so ist Winkel AE'F'* → *so ist der Winkel AE'F'* (also inserted in ink on BSB copy)
   * - 10
     - ``S. 45 Z. 6 v. O.``
     - ``0065``
     - § 66
     - Punctuation
     - Inserts separating commas after each of the first three Fraktur radii :math:`\mathfrak{r}, \mathfrak{r}', \mathfrak{r}''` (printed Roman :math:`r, r', r''` in the errata sheet)
   * - 11
     - ``S. 51 Z. 5 v. U.``
     - ``0071``
     - § 80
     - Algebraic error
     - :math:`bp'' + (b + c)\rho'' = 2\triangle` → :math:`bp'' + (a + c)\rho'' = 2\triangle` (also corrected in ink on BSB copy)
   * - 12
     - ``S. 52 Z. 5 v. U.``
     - ``0072``
     - § 82
     - Omitted word
     - *der Ordnung durch* → *der Ordnung nach durch* ("in order by"; also inserted in ink on BSB copy; errata sheet prints semicolon ``lies;``)

2. Unrecorded 1822 Mathematical & Mechanical Slips Outside the Errata List
--------------------------------------------------------------------------

Inspection of the complete 1822 witness alongside exact SymPy verification reveals several slips that escaped the Nuremberg proofreader (especially after p. 52, where the *Berichtigungen* end):

* **§§ 51, 52, 60 (pp. 35–40)**: The famous historical sign-substitution slip writing :math:`+2\rho R` where :math:`-2\rho R` is algebraically exact in the intermediate :math:`OS^2` expansion—remarkably leaving the central theorems in **§ 57** (Feuerbach's tangency theorem) and **§ 59** 100% exact.
* **§ 65 (p. 44, folio ``0064``)**: Misprints :math:`\sin\alpha + \sin\beta + \sin\gamma = \frac{r\triangle}{R}` instead of :math:`\frac{\triangle}{rR}` (corrected in ink by a 19th-century reader on the BSB scan).
* **§ 69 (p. 47, folio ``0067``)**: Prints :math:`f''^2` instead of :math:`f'''^2` in the third squared-side equation.
* **§ 84–86 (pp. 53–54, folios ``0073``–``0074``)**: Cites ``§. 32.`` for ``§. 82.`` (§ 84), drops the exponent ``2`` on :math:`\overline{O'O''}^2` (§ 85), prints heading ``§. 36.`` for ``§. 86.``, and prints :math:`Ae = \frac{1}{4}(-a + b + c)\cos\alpha` instead of :math:`\frac{1}{2}(-a + b + c)\cos\alpha` (corrected in ink on the BSB scan).
* **8. & 9. Satz (pp. 59, 62, folios ``0079``, ``0082``)**: Stray digit in ``PJ2 = 2 PG`` (struck out in ink on p. 62) and mechanical turned sorts ``siud`` (p. 59) and ``nnd`` (p. 62).

3. Editorial Policy Across Reading Tracks
-----------------------------------------

In accordance with GEOMETOR's Track Purity discipline, the diplomatic German track (``de.rst``) preserves the 1822 Nuremberg print verbatim (with mechanical turned sorts logged in per-folio ``.notes.rst`` files), while the primary English translation (``index.rst``) incorporates Feuerbach's twelve authorial *Berichtigungen* and verified algebraic emendations so the mathematical argument reads cleanly without hidden error.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: Karl Wilhelm Feuerbach, *Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks, und mehrerer durch sie bestimmten Linien und Figuren* (Nürnberg: Bei Riegel und Wießner, 1822; Bayerische Staatsbibliothek München ``bsb10053455``).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - 1822 p.
     - Calibrated Assets
     - Witness Notes & Archival Links
   * - `0083 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0083.png>`__
     - 63
     - —
     - 1. ``S. 1 Z. 11 v. U.`` (folio ``0021``, ``§. 1.``): ``statt: des lies: der`` (corrects *Durchschnittspunkt des ... Geraden*). (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0083.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0083.notes.rst>`__)
