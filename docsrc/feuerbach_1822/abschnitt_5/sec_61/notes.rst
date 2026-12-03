:layout: book
:type: notes
:canonical_id: §§ 61–62 (Notes)
:breadcrumb_title: Notes
:order: 1
:folios: 0061, 0062
:page: 41–42
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-04-notes:
.. _fb-notes-s61:

Critical & Symbolic Notes — §§ 61–62: Mean Geometric Proportionality
====================================================================

.. rubric:: Philological Apparatus, Homothetic Geometry & Exact Symbolic Verification (Folios 0061–0062, Tab. III Fig. 8)

1. Homothetic Parallelism in § 61 (Acute & Obtuse Cases)
--------------------------------------------------------

In **§ 61** (p. 42, folio ``0062``), :person:`Feuerbach <feuerbach>` notes two complementary pairwise-parallel correspondences:

* **Acute case (:math:`\triangle def \sim \triangle ABC`)**: Because :math:`O = X(4)` is the incenter of :math:`\triangle MNP`, the internal angle bisector :math:`ON` of :math:`\angle MNP` is perpendicular to the chord of contact :math:`df` joining the points where the orthic incircle touches :math:`MN` and :math:`NP`. Simultaneously :math:`ON` lies on altitude :math:`BN \perp AC`, forcing :math:`df \parallel AC` (and cyclically :math:`de \parallel AB`, :math:`ef \parallel BC`). The linear similarity ratio is :math:`\frac{de}{AB} = \frac{2\rho\sin\gamma}{2R\sin\gamma} = \frac{\rho}{R}`, immediately explaining why :math:`\triangle def / \triangle ABC = (\rho / R)^2`.
* **Obtuse-at-:math:`A` / Excircle correspondence (:math:`\triangle d'e'f' \sim \triangle BCO`)**: In **Tab. III, Fig. 8** (``0089.g1.svg``), Feuerbach draws the excircle of :math:`\triangle MNP` situated in the sector of :math:`\angle PMN`, centered at vertex :math:`A` with radius :math:`Ad'`. Because :math:`AB` (containing segment :math:`AP`) is the external angle bisector of :math:`\angle MPN` passing through excenter :math:`A`, line :math:`AP` is perpendicular to the contact chord :math:`d'e'`; and because :math:`CP` is an altitude onto :math:`AB`, :math:`AP` is also perpendicular to :math:`CP` (line :math:`CO`). Hence :math:`d'e' \parallel CO` (and likewise :math:`d'f' \parallel BO`, :math:`e'f' \parallel BC`), confirming Feuerbach's remark *"indem die Gerade AP sowohl senkrecht auf CP, als d'e'"* verbatim.

2. Exact Rational Verification on the Canonical (15, 13, 14) Triangle
---------------------------------------------------------------------

For the canonical Heronian benchmark :math:`(a, b, c) = (15, 13, 14)` (:math:`\triangle = 84`, :math:`R = \frac{65}{8}`, :math:`r = 4`, :math:`\rho = \frac{99}{52}`, :math:`\frac{\rho}{R} = \frac{198}{845}`):

.. math::

   \triangle MNP = \frac{\rho}{R}\triangle = \frac{16632}{845}, \qquad
   \triangle def = \left(\frac{\rho}{R}\right)^2 \triangle = \frac{3293136}{714025},

satisfying :math:`\triangle def \cdot \triangle = \frac{276623424}{714025} = \left(\frac{16632}{845}\right)^2 = (\triangle MNP)^2` identically over :math:`\mathbb{Q}`. For **§ 62**, the perimeters are:

.. math::

   MN + MP + NP = \frac{2\triangle}{R} = \frac{1344}{65}, \qquad
   de + df + ef = \frac{2\rho\triangle}{rR} = \frac{16632}{1690} = \frac{8316}{845},

whose ratio reduces identically to :math:`\frac{8316/845}{1344/65} = \frac{99}{208} = \frac{99/52}{4} = \frac{\rho}{r}`.

3. 1822 Typographical & Witness Notes
-------------------------------------

* **Folio 0061 (p. 41, quire signature ``6``)**: A turned letter ``n`` in ``gefällteu`` (*§ 61*, line 2) is normalized in the diplomatic text; authentic 1822 spellings (*seyen*, *ausserhalb*, unhyphenated *Proportional Dreieck* on p. 41 vs. hyphenated *Proportional-Dreieck* on p. 42) are documented in ``0061.notes.rst`` and ``0062.notes.rst``.
* **Plate calibration (``0089.g1.svg``)**: Calibrated directly against **Tab. III, Fig. 8** at ``99.0%`` stroke-to-ink overlap, preserving the full excircle contact triangle :math:`\triangle d'e'f'` centered at :math:`A` and radius :math:`Ad'`.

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
   * - `0061 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.png>`__
     - 41
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.notes.rst>`__)
   * - `0062 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0062.png>`__
     - 42
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0062.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0062.notes.rst>`__)
