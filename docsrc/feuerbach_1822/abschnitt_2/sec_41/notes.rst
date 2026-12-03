:layout: book
:type: notes
:canonical_id: §§ 41–44 (Notes)
:breadcrumb_title: Notes
:order: 4
:folios: 0048, 0049
:page: 28–29
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s41:

§§ 41–44. Corner-Triangle Orthocenters — Scholarly & Symbolic Notes
===================================================================

.. rubric:: Copperplate Fig. 5 Parallelogram Discovery, § 44 Sign Slip & Rational Verification (pp. 28–29)

1. Geometric Equivalence of Corner Orthocenters and Copperplate Parallelogram Reflections (*Fig. 5*)
----------------------------------------------------------------------------------------------------

Direct Ink-to-Vector pixel calibration of ``0085.g5.svg`` (**98.82% stroke-to-ink alignment**) revealed a striking geometric fact about *Tab. I, Fig. 5*: the points :math:`M', N', P'` engraved on the 1822 copperplate are **not** the Euler midpoints of :math:`OA, OB, OC`, but rather the fourth vertices of the three parallelograms :math:`ONM'P`, :math:`OMN'P`, and :math:`OMP'N`:

.. math::

   M' = N + P - O, \qquad N' = M + P - O, \qquad P' = M + N - O.

Crucially, these parallelogram reflections are **identically** Feuerbach's corner-triangle orthocenters defined in **§ 41**:

- Because :math:`BN \perp AC` and :math:`CP \perp AB`, the line through :math:`P` parallel to :math:`ON` is perpendicular to :math:`AN`, and the line through :math:`N` parallel to :math:`OP` is perpendicular to :math:`AP` (:ref:`Euclid I.29 <euclid:i.29>`).
- Their intersection :math:`M' = N + P - O` is therefore simultaneously the orthocenter of :math:`\triangle ANP` and the vertex completing parallelogram :math:`ONM'P` (:ref:`Euclid I.34 <euclid:i.34>`).
- Moreover, :math:`M' + M = N' + N = P' + P = M + N + P - O`, so :math:`\triangle M'N'P'` is the exact point-reflection of :math:`\triangle MNP` across :math:`\frac{1}{2}(M + N + P - O)`, generating the centrally symmetric hexagon :math:`NP'MN'PM'` engraved cleanly on *Tab. I, Fig. 5*.

2. Critical Erratum: The 1822 Sign Slip in § 44 (p. 29, Folio `0049`)
---------------------------------------------------------------------

In **§ 44** (the closing paragraph of *Zweiter Abschnitt*, omitted from Feuerbach's p. 63 *Berichtigungen*), substituting :math:`AM' + BN' + CP' = 2(R - \rho)` (§ 41) and :math:`AM'\cdot BN' + AM'\cdot CP' + BN'\cdot CP' = Q^2 - \rho(4R - \rho)` (§§ 39, 42) into Newton's sum-of-squares identity yields:

.. math::

   \overline{AM'}^2 + \overline{BN'}^2 + \overline{CP'}^2
   &= 4(R - \rho)^2 - 2\bigl[Q^2 - \rho(4R - \rho)\bigr] \\
   &= (4R^2 - 8\rho R + 4\rho^2) - 2Q^2 + 8\rho R - 2\rho^2 \\
   &= 4R^2 + 2(\rho^2 - Q^2).

The 1822 Nuremberg print drops the minus sign on :math:`-2Q^2`, printing :math:`4R^2 + 2(\rho^2 + Q^2)` and repeating the positive sign in the verbal statement (*"sammt dem halben Quadrat vom Umfange dieses Dreiecks"* instead of *"weniger ..."*). Notice how immediately the equilateral test (:math:`R = 1`, :math:`\alpha = \beta = \gamma = 60^\circ`) confirms the corrected sign:

.. math::

   AM' = BN' = CP' = 2(1)\left(\frac{1}{2}\right)^2 = \frac{1}{2}, \qquad
   \rho = \frac{1}{4}, \qquad
   Q^2 = \frac{27}{16},

giving :math:`\overline{AM'}^2 + \overline{BN'}^2 + \overline{CP'}^2 = \frac{3}{4} = 4 + 2\bigl(\frac{1}{16} - \frac{27}{16}\bigr)`, whereas the printed ``+ Q^2`` would give :math:`\frac{15}{2}`.

3. Exact Rational Verification on (15, 13, 14)
----------------------------------------------

For :math:`A = (0, 0)`, :math:`B = (14, 0)`, :math:`C = (5, 12)` (:math:`R = \frac{65}{8}`, :math:`\rho = \frac{99}{52}`, :math:`Q = \frac{672}{65}`), with altitude feet :math:`M = \bigl(\frac{224}{25}, \frac{168}{25}\bigr)`, :math:`N = \bigl(\frac{350}{169}, \frac{840}{169}\bigr)`, :math:`P = (5, 0)` and orthocenter :math:`O = \bigl(5, \frac{15}{4}\bigr)`:

- **Exact Parallelogram / Orthocenter Coordinates**:

  .. math::

     M' = \left(\frac{350}{169},\; \frac{825}{676}\right), \qquad
     N' = \left(\frac{224}{25},\; \frac{297}{100}\right), \qquad
     P' = \left(\frac{25481}{4225},\; \frac{134193}{16900}\right),

  each satisfying all three exact orthogonality inner products (:math:`(M' - A)\cdot(N - P) = (M' - N)\cdot(A - P) = (M' - P)\cdot(A - N) = 0`).
- **§ 41**: :math:`AM' = \frac{125}{52}`, :math:`BN' = \frac{117}{20}`, :math:`CP' = \frac{1089}{260}`, summing to :math:`\frac{647}{52} = 2(R - \rho)`.
- **§ 42**: :math:`AM' \cdot BN' = \frac{225}{16} = \overline{OP}^2`, :math:`AM' \cdot CP' = \frac{27225}{2704} = \overline{ON}^2`, :math:`BN' \cdot CP' = \frac{9801}{400} = \overline{OM}^2`, and :math:`AM' \cdot BN' \cdot CP' = \frac{49005}{832} = OM \cdot ON \cdot OP`.
- **§ 43**: :math:`\overline{AO}^2 + \overline{BO}^2 + \overline{CO}^2 = \frac{3235}{16} = 2\bigl(\frac{65}{8}\bigr)\bigl(\frac{647}{52}\bigr) = 2R(AM' + BN' + CP')`.
- **§ 44 (Corrected)**: :math:`\overline{AM'}^2 + \overline{BN'}^2 + \overline{CP'}^2 = \frac{3889987}{67600} = 4R^2 + 2(\rho^2 - Q^2)` (whereas the 1822 printed ``+ Q^2`` evaluates to :math:`\frac{32791363}{67600}`, exceeding the true value by :math:`4Q^2 = \frac{1806336}{4225}`).

4. Section Boundary Note
------------------------

Folio `0049` (p. 29) closes *Zweiter Abschnitt* with a centered ornamental rule immediately beneath **§ 44**; *Dritter Abschnitt* (*On the Center of the Circle Circumscribed About a Triangle*, §§ 45–48) opens at the top of p. 30 (folio `0050`).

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
   * - `0048 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0048.png>`__
     - 28
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0048.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0048.notes.rst>`__)
   * - `0049 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0049.png>`__
     - 29
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0049.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0049.notes.rst>`__)
