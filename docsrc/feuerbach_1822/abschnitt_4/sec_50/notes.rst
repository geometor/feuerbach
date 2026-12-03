:layout: book
:type: notes
:canonical_id: § 50 (Notes)
:breadcrumb_title: Notes
:order: 2
:folios: 0054
:page: 34
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s50:

§ 50: Sum of Circumcenter–Tritangent Quadrances (12R²) — Notes
==============================================================

.. rubric:: Symbolic Verification, Orthocentric Quadrangle Context & Heronian (15, 13, 14) Benchmark

1. Textual & Structural Notes
-----------------------------

* **Folio witness**: Printed cleanly in full on folio ``0054`` (p. 34) between the historical bibliography of § 49 and the opening sentence of § 51, with zero printing or mathematical errors.
* **Geometric Significance**: The four :term:`tritangent <tritangent-circles>` centers :math:`S, S', S'', S'''` form an orthocentric system whose circumcircle is the circle of radius :math:`2R` centered at the reflection of :math:`K` through the centroid of :math:`S'S''S'''`—in fact, the circumcircle :math:`(K, R)` of :math:`\triangle ABC` is the **nine-point circle** of the excentral triangle :math:`\triangle S'S''S'''`! From this dual viewpoint, :math:`\sum \overline{KS_i}^2 = 12R^2 = 3(2R)^2` is the standard sum of squared distances from the nine-point center of an orthocentric system to its four orthocentric points (extending :ref:`Euclid I.47 <euclid:i.47>` and :ref:`Euclid IV.5 <euclid:iv.5>`).

2. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

Verified identically to symbolic ``0`` in :func:`geometor.feuerbach.euler.prove_euler_1765_identities` (residual ``feuerbach_sec50_sum_KS2_12R2``). On the canonical :math:`(15, 13, 14)` triangle with :math:`R = \frac{65}{8}`:

.. math::

   \overline{KS}^2 + \overline{KS'}^2 + \overline{KS''}^2 + \overline{KS'''}^2
   = \frac{65 + 18785 + 15145 + 16705}{64}
   = \frac{50700}{64}
   = \frac{12675}{16}
   = 12\left(\frac{65}{8}\right)^2.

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
   * - `0054 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.png>`__
     - 34
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.notes.rst>`__)
