:layout: book
:type: notes
:canonical_id: §§ 12–18 (Notes)
:breadcrumb_title: Notes
:order: 5
:folios: 0029, 0030, 0031, 0032, 0033, 0034
:page: 9–14
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s12:

§§ 12–18. Sub-Triangle Circumradii & Center Chords — Scholarly & Symbolic Notes
===============================================================================

.. rubric:: 1822 Cross-Reference Slips, Implicit Algebraic Steps & Rational Verification (pp. 9–14)

1. Two Historical Cross-Reference Slips in the 1822 Edition
-----------------------------------------------------------

Inspection of the 1822 Nuremberg folios reveals two internal citation slips (neither listed in Feuerbach's p. 63 *Berichtigungen*), both preserved diplomatically on the German track and flagged inline with ``[recte ...]`` on the English track:

- **§ 12 (p. 9, folio `0029`)**: Feuerbach cites ``(§. 10.)`` for the half-angle sine product :math:`\sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma = \frac{r}{4R}`, which was actually established in **§ 11** (p. 8, folio `0028`).
- **§ 17 (p. 13, folio `0033`)**: Feuerbach opens with *"Aus §. 13. bekommt man folgende Relationen:"* (*"From § 13 one obtains the following relations:"*), whereas the product laws :math:`AS \cdot A = 4rR`, etc., actually follow by doubling **§ 14** (:math:`AS \cdot \mathfrak{A} = 2rR`, pp. 10–11) via the diameter equalities of **§ 15** (:math:`A = 2\mathfrak{A}`, p. 11).

2. Implicit Algebraic Steps in §§ 15–16
---------------------------------------

- **§ 15 (p. 11, folio `0031`)**: Forming :math:`\frac{(2)(3)(4)}{(1)}` yields :math:`\frac{(AB'C')(A'BC')(A'B'C)}{ABC} = (A'B'C')^2 = \frac{16^2 r'r''r''' R^4}{r} = \frac{16^2 \triangle^2 R^4}{r^2}`; Feuerbach takes the positive square root silently to write :math:`A'B'C' = \frac{16\triangle R^2}{r} = 8(a+b+c)R^2`.
- **§ 16 (p. 12, folio `0032`)**: Adding `(2) + (3) + (4)` and subtracting `(1)` yields :math:`2(A'^2 + B'^2 + C'^2) = 8R\bigl(4R + r' + r'' + r''' + r\bigr) = 8R(8R + 2r)` by § 5; Feuerbach divides by :math:`2` implicitly to write :math:`A'^2 + B'^2 + C'^2 = 8R(4R + r) = 8R(r' + r'' + r''')`.
- **§ 17 Duality with § 26 & § 33**: Compare :math:`\overline{SS'}^2 + \overline{S''S'''}^2 = (4R)^2 = 16R^2` with Section II's **§ 33** (:math:`a^2 + \overline{AO}^2 = (2R)^2 = 4R^2`): because :math:`\triangle ABC` is the orthic triangle of :math:`\triangle S'S''S'''` (§ 1) and the circumradius of an orthic triangle is half the parent circumradius (§ 26), the circumradius of :math:`\triangle S'S''S'''` is identically :math:`2R`, explaining the factor :math:`4` between :math:`4R^2` and :math:`16R^2`.

3. Exact Rational Verification on (15, 13, 14)
----------------------------------------------

For :math:`A = (0, 0)`, :math:`B = (14, 0)`, :math:`C = (5, 12)` (:math:`R = \frac{65}{8}`, :math:`r = 4`, :math:`a + b + c = 42`), with exact tritangent centers :math:`S = (6, 4)`, :math:`S' = (21, 14)`, :math:`S'' = (-7, \frac{21}{2})`, :math:`S''' = (8, -12)`:

- **§ 12**: :math:`\mathfrak{A}\mathfrak{B}\mathfrak{C} = 2rR^2 = \frac{4225}{8}`.
- **§ 13**: :math:`\mathfrak{A}^2 + \mathfrak{B}^2 + \mathfrak{C}^2 = 2R(2R - r) = \frac{3185}{16}`.
- **§ 14**: :math:`AS \cdot \mathfrak{A} = BS \cdot \mathfrak{B} = CS \cdot \mathfrak{C} = 2rR = 65`.
- **§ 15**: :math:`A'B'C' = 8(42)\bigl(\frac{65}{8}\bigr)^2 = \frac{88725}{4}`.
- **§ 16**: :math:`A^2 + B^2 + C^2 = \frac{3185}{4}`, :math:`A'^2 + B'^2 + C'^2 = \frac{4745}{2}`, total six-edge sum :math:`\frac{3185}{4} + \frac{9490}{4} = \frac{12675}{4} = 48R^2`.
- **§ 17**: Direct coordinate quadrances give:

  .. math::

     Q(S, S') + Q(S'', S''') = 325 + \frac{2925}{4} = \frac{4225}{4} = 16R^2, \\
     Q(S, S'') + Q(S', S''') = \frac{845}{4} + 845 = \frac{4225}{4} = 16R^2, \\
     Q(S, S''') + Q(S', S'') = 260 + \frac{3185}{4} = \frac{4225}{4} = 16R^2.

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
   * - `0029 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0029.png>`__
     - 9
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0029.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0029.notes.rst>`__)
   * - `0030 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0030.png>`__
     - 10
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0030.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0030.notes.rst>`__)
   * - `0031 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0031.png>`__
     - 11
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0031.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0031.notes.rst>`__)
   * - `0032 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0032.png>`__
     - 12
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0032.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0032.notes.rst>`__)
   * - `0033 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0033.png>`__
     - 13
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0033.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0033.notes.rst>`__)
   * - `0034 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0034.png>`__
     - 14
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0034.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0034.notes.rst>`__)
