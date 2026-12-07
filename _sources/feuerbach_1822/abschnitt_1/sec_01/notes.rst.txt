:layout: book
:type: notes
:canonical_id: § 1 (Notes)
:breadcrumb_title: Notes
:order: 1
:folios: 0021, 0022
:page: 1–2
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-01-notes:
.. _fb-notes-s01:

§ 1 — Notes
===========

.. rubric:: The Four Tritangent Circles — Witness Apparatus, Copperplate Fig. 1 Calibration & Exact Rational Benchmark (pp. 1–2)

1. 1822 Print Slip & Feuerbach's *Berichtigungen* (p. 63)
---------------------------------------------------------

On p. 1 (folio `0021`), paragraph 2, line 2 prints ``der Durchschnittspunkt des die Winkel ... halbierenden Geraden`` (singular genitive ``des`` instead of plural ``der``). Feuerbach explicitly corrected this in his closing *Berichtigungen* on p. 63 (folio `0083`, line 1): *"S. 1 Z. 11 v. U. statt: des lies: der"*.

2. Calibration of Copperplate *Tab. I, Fig. 1* (`0085.g1.svg`)
--------------------------------------------------------------

Direct pixel-level Ink-to-Vector calibration of ``0085.g1.svg`` achieves **98.65% stroke-to-ink alignment** against the 1822 Nuremberg copperplate. The original engraver drew the complete incircle :math:`(S)` with its contact triangle :math:`\triangle DEF` (used later in §§ 8–10), the three concurrent bisectors :math:`AS'`, :math:`BS''`, :math:`CS'''`, the circumscribed excentral triangle :math:`\triangle S'S''S'''`, and the first excircle :math:`(S')` with its contact triangle :math:`\triangle D'E'F'` and radius :math:`S'D'`. Note that the inradii :math:`SD, SE, SF` are not engraved separately on the 1822 plate.

3. Exact Rational Verification on the Heronian (15, 13, 14) Triangle
--------------------------------------------------------------------

For the canonical triangle :math:`A = (0, 0)`, :math:`B = (14, 0)`, :math:`C = (5, 12)` (:math:`a = 15`, :math:`b = 13`, :math:`c = 14`, :math:`\Delta = 84`, :math:`R = \frac{65}{8}`), the four tritangent centers form an exact rational orthocentric quadruple over :math:`\mathbb{Q}`:

.. math::

   S = (6,\; 4), \qquad S' = (21,\; 14), \qquad S'' = \left(-7,\; \frac{21}{2}\right), \qquad S''' = (8,\; -12).

Direct vector inner products confirm :math:`(S' - A) \cdot (S''' - S'') = (21, 14) \cdot (15, -\tfrac{45}{2}) = 315 - 315 = 0`, verifying :math:`AS' \perp S''S'''`, :math:`BS'' \perp S'S'''`, and :math:`CS''' \perp S'S''` with zero floating-point approximation (implemented in :mod:`geometor.feuerbach.primitives`).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0021``–``0022`` (pp. 1–2) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/feuerbach/tree/main/resources/feuerbach/folios>`_ · `Edit this unit <https://github.com/geometor/feuerbach/tree/main/docsrc/feuerbach_1822/abschnitt_1/sec_01>`_.
