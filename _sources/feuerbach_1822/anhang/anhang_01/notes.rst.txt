:layout: book
:type: notes
:canonical_id: 1.–4. Satz (Notes)
:breadcrumb_title: Notes
:order: 1
:folios: 0078, 0079
:page: 58–59
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-anhang-01:

Propositions 1–4 — Notes
========================

.. rubric:: Synthetic Orthic & Altitude Lemmas — Euclidean Dependency Graph, Plate Calibration & Exact Symbolic Verification (pp. 58–59, Tab. IV Figs. 14–15)

1. Pure Euclidean Dependency Chain (1.–4. Satz)
-----------------------------------------------

Opening on unnumbered p. ``[58]`` (folio ``0078``) with a full-width rule and decorative drop-cap ``W``, :person:`Feuerbach <feuerbach>` demonstrates how cleanly classical synthetic geometry reproduces his analytical formulas from Sections II–III:

* **1. Satz** relies solely on :ref:`Euclid III.3 <euclid:iii.3>` (circumcenter perpendiculars bisect chords), :ref:`VI.2 <euclid:vi.2>` (midline parallelism), :ref:`I.29 <euclid:i.29>` (parallel-transversal angles), and :ref:`VI.4 <euclid:vi.4>` (equiangular triangles). Its result :math:`CO = 2KD` becomes the workhorse lemma for **2. Satz**, **3. Satz**, **6. Satz**, and **9. Satz**.
* **2. Satz** unites the 1st Proposition with Thales's theorem (:ref:`III.31 <euclid:iii.31>`) and the Pythagorean theorem (:ref:`I.47 <euclid:i.47>`) to prove :math:`AB^2 + CO^2 = 4R^2` — a pure :term:`quadrance <quadrance>` identity.
* **3. Satz** avoids trigonometry completely by decomposing :math:`\triangle ABC = \triangle ABK + \triangle ACK + \triangle BCK`, showing that each radial subtriangle satisfies :math:`2\triangle ABK = R \cdot MN` via :ref:`III.21 <euclid:iii.21>`, :ref:`III.22 <euclid:iii.22>`, :ref:`III.31 <euclid:iii.31>`, :ref:`VI.4 <euclid:vi.4>`, and :ref:`VI.16 <euclid:vi.16>`.
* **4. Satz** follows in a single line from **3. Satz** and :math:`2\triangle = r(a + b + c)`.

2. Exact Rational Verification on the Canonical (15, 13, 14) Triangle
---------------------------------------------------------------------

For :math:`(a, b, c) = (15, 13, 14)` (:math:`\triangle = 84`, :math:`R = \frac{65}{8}`, :math:`r = 4`, :math:`\cos\gamma = \frac{33}{65}`):

* **1. Satz**: :math:`KD = R\cos\gamma = \frac{33}{8}` and :math:`CO = 2R\cos\gamma = \frac{33}{4} = 2KD`.
* **2. Satz**: :math:`AB^2 + CO^2 = 14^2 + \left(\frac{33}{4}\right)^2 = 196 + \frac{1089}{16} = \frac{4225}{16} = \left(\frac{65}{4}\right)^2 = 4R^2`.
* **3.–4. Satz**: :math:`MN + MP + NP = \frac{1344}{65}`, so :math:`R(MN + MP + NP) = \frac{65}{8} \cdot \frac{1344}{65} = 168 = 2\triangle`, and :math:`\frac{MN + MP + NP}{a + b + c} = \frac{1344/65}{42} = \frac{32}{65} = \frac{4}{65/8} = \frac{r}{R}`.

3. 1822 Witness & Plate Calibration Notes
-----------------------------------------

* **Folio 0079 (p. 59)**: Mechanical turned sort ``siud`` for ``sind`` on line 1 (2. Satz) is normalized in ``0079.rst``; exact period variation in ``Rectg.`` vs. ``Rectg`` in 3. Satz is logged in ``0079.notes.rst``.
* **Plate calibration (``0091.g1.svg``, ``0091.g2.svg``)**: **Fig. 14** aligns at ``98.1%`` stroke-to-ink overlap (preserving the 1822 engraver's slight leftward shift of :math:`D` while keeping exact perpendicularity and collinearity :math:`A\text{--}O\text{--}F` and :math:`D\text{--}E\text{--}F`); **Fig. 15** aligns at ``99.9%`` as a pure 6-DOF Euclidean construction from :math:`A, B, C`.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0078``–``0079`` (pp. 58–59) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/feuerbach/tree/main/resources/feuerbach/folios>`_ · `Edit this unit <https://github.com/geometor/feuerbach/tree/main/docsrc/feuerbach_1822/anhang/anhang_01>`_.
