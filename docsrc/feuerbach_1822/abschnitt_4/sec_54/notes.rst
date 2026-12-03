:layout: book
:type: notes
:canonical_id: §§ 54–57 (Notes)
:breadcrumb_title: Notes
:order: 5
:folios: 0057, 0058
:page: 37–38
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-03-notes:
.. _fb-notes-s54:

§§ 54–57: The Nine-Point Circle & Feuerbach's Theorem — Notes
=============================================================

.. rubric:: Philological Erratum (§ 55), Why § 57 Is 100% Unscathed, Priority History & Heronian (15, 13, 14) Proof

1. Printing Slip in § 55 (Folio ``0057``, p. 37)
------------------------------------------------

In **§ 55** (p. 37, folio ``0057``), the 1822 Nuremberg first edition prints :math:`\overline{OL}^2 = \frac{1}{2} R^2 - \rho R` (a single-digit typographical slip for :math:`\frac{1}{4} R^2 - \rho R`, which Feuerbach had just written seven lines earlier in **§ 54**). His immediately following step:

.. math::

   \overline{LP}^2 - \overline{OL}^2 = \left(\frac{1}{2}R\right)^2 - \left(\frac{1}{4}R^2 - \rho R\right) = \rho R = OP \cdot Kc

uses the true coefficient :math:`\frac{1}{4}` and yields the exact midpoint altitude :math:`LJ = \frac{1}{2}(OP + Kc)`. (Note also that :math:`LJ = \frac{1}{2}(OP + Kc)` alone places :math:`L` on the midline parallel to :math:`AB` midway between :math:`O` and :math:`K`; combined with **§ 54**'s :math:`KO = 2\,OL`—or equivalently applying the same midline equation to a second side—it forces :math:`L` to be the unique midpoint of segment :math:`KO`.)

2. Why § 57 (Feuerbach's Fourfold Tangency Theorem) Is 100% Exact and Unscathed
-------------------------------------------------------------------------------

A vital mathematical point emerges when auditing **§ 57** alongside the 1822 excenter sign slip discovered in **§ 51** (p. 35): **Feuerbach's proof of his Nine-Point Circle Tangency Theorem is 100% airtight and completely untouched by the § 51 slip!**

1. **Incenter Tangency Uses Only Exact Incenter Inputs**: In :math:`\triangle KOS`, :person:`Apollonius <apollonius>`'s median law (:ref:`Euclid II.12 <euclid:ii.12>` + :ref:`Euclid II.13 <euclid:ii.13>`) states :math:`2\overline{LS}^2 + 2\overline{OL}^2 = \overline{KS}^2 + \overline{OS}^2`. Feuerbach substitutes:
   - :math:`\overline{OL}^2 = \frac{1}{4}R^2 - \rho R` (exact, § 54),
   - :math:`\overline{KS}^2 = R^2 - 2rR` (exact, § 49),
   - :math:`\overline{OS}^2 = 2r^2 - 2\rho R` (exact incenter formula, § 51).

   Summing gives:

   .. math::

      2\overline{LS}^2 + \frac{1}{2}R^2 - 2\rho R = R^2 - 2rR + 2r^2 - 2\rho R.

   The orthic product :math:`-2\rho R` **cancels identically on both sides**, leaving :math:`\overline{LS}^2 = \frac{1}{4}R^2 - rR + r^2 = \left(\frac{1}{2}R - r\right)^2`. Because Euler's inequality (:math:`\overline{KS}^2 = R(R - 2r) \ge 0`) guarantees :math:`\frac{1}{2}R \ge r`, the positive root is strictly :math:`LS = \frac{1}{2}R - r` (vanishing iff :math:`\triangle ABC` is equilateral, when the two circles coincide).
2. **Excenter Tangencies Bypass § 51 Entirely**: Because :math:`\rho` has already vanished from :math:`LS = \frac{1}{2}R - r`, Feuerbach derives the three excenter distances by applying side-negation :math:`(a, b, c) \mapsto (-a, b, c)` *directly* to :math:`\overline{LS}^2 = \left(\frac{1}{2}R - r\right)^2` (rather than invoking the erroneous excenter formulas of § 51)! Under :math:`a \mapsto -a` (with :math:`\Delta > 0`), :math:`R \mapsto -R` and :math:`r \mapsto r'`, sending :math:`\left(\frac{1}{2}R - r\right)^2 \mapsto \left(-\frac{1}{2}R - r'\right)^2 = \left(\frac{1}{2}R + r'\right)^2`, whose positive square root is :math:`LS' = \frac{1}{2}R + r'` (and cyclically for :math:`S'', S'''`).
3. **Euclidean Contact Criterion**: By :ref:`Euclid III.11 <euclid:iii.11>` (internal tangency: center distance equals difference of radii, :math:`LS = R_9 - r`) and :ref:`Euclid III.12 <euclid:iii.12>` (external tangency: center distance equals sum of radii, :math:`LS^{(k)} = R_9 + r^{(k)}`), the :term:`nine-point circle <nine-point-circle>` :math:`\left(L, \frac{1}{2}R\right)` is internally tangent to the incircle at :term:`X(11) <feuerbach-point>` and externally tangent to all three excircles at the vertices of the :term:`Feuerbach triangle <feuerbach-triangle>`.

3. Priority & Naming History
----------------------------

* **Nine-Point Circle Concyclicity (§ 56)**: Independently proved in 1820–1821 by :person:`Charles Julien Brianchon <brianchon>` and :person:`Jean-Victor Poncelet <poncelet>` (:cite:`1821 <brianchon_poncelet_1821>`) via rectangular hyperbolas; Feuerbach independently rediscovered the circle (including the three Euler midpoints in *Anhang, 9. Satz*) and was the first to discover and prove its fourfold tangency to the :term:`tritangent circles <tritangent-circles>` (§ 57). The French name *cercle des neuf points* was coined twenty years later by :person:`Olry Terquem <terquem>` (:cite:`1842 <terquem_1842>`). See also :person:`Nathan Altshiller-Court <altshiller-court>` (:cite:`1952, Ch. IV–V <altshiller_court_1952>`) and :person:`Clark Kimberling <kimberling>`'s :cite:`ETC <kimberling_etc>` entries ``X(5)`` and ``X(11)``.

4. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

In :func:`geometor.feuerbach.tangency.construct_feuerbach_tangency` and :func:`geometor.feuerbach.euler.prove_euler_1765_identities`, all four tangency residuals (``feuerbach_sec57_LS_inc_tangency`` through ``feuerbach_sec57_LS_exc_tangency``) vanish identically over :math:`\mathbb{Q}(a, b, c)`, and every single point lands on exact rational coordinates over :math:`\mathbb{Q}` on :math:`A=(0,0), B=(14,0), C=(5,12)` (:math:`R = \frac{65}{8}, R_9 = \frac{65}{16}, r = 4, r' = 14, r'' = \frac{21}{2}, r''' = 12, \rho = \frac{99}{52}`):

.. list-table:: Exact Rational Verification of §§ 54–57 on the (15, 13, 14) Triangle
   :header-rows: 1
   :widths: 30 70

   * - Geometric Object / Metric
     - Exact Rational Value
   * - Orthocenter :math:`O = X(4)` & Circumcenter :math:`K = X(3)`
     - :math:`O = \left(5, \frac{15}{4}\right)`, :math:`K = \left(7, \frac{33}{8}\right)`, :math:`\overline{KO}^2 = \frac{265}{64}`
   * - Nine-Point Center :math:`L = X(5) = \operatorname{mid}(OK)`
     - :math:`L = \left(6, \frac{63}{16}\right)`, :math:`\overline{OL}^2 = \frac{265}{256} = \frac{1}{4}\overline{KO}^2` (§ 54)
   * - Perpendiculars :math:`LJ`, :math:`LH` (§ 55)
     - :math:`J = (6, 0)`, :math:`H = \left(5, \frac{63}{16}\right)`, :math:`LJ = PH = \frac{63}{16} = \frac{1}{2}\left(\frac{15}{4} + \frac{33}{8}\right)`
   * - Nine-Point Radius (§ 56)
     - :math:`LP = Lc = \frac{65}{16} = \frac{1}{2}R` (with :math:`P = (5, 0)`, :math:`c = (7, 0)`, midpoint :math:`J = (6, 0)`)
   * - Incenter :math:`S = X(1)` & Internal Tangency :math:`X(11)`
     - :math:`S = (6, 4)`, :math:`LS = \frac{65}{16} - 4 = \frac{1}{16}`, :math:`\overline{LS}^2 = \frac{1}{256}`, **Feuerbach Point** :math:`X(11) = (6, 8)` (notice :math:`J, L, S, X(11)` all share :math:`x = 6`!)
   * - Excircle Tangency :math:`Fe_a` (:math:`S' = (21, 14)`)
     - :math:`LS' = \frac{65}{16} + 14 = \frac{289}{16}`, :math:`Fe_a = \left(\frac{2709}{289}, \frac{1792}{289}\right)`
   * - Excircle Tangency :math:`Fe_b` (:math:`S'' = (-7, \frac{21}{2})`)
     - :math:`LS'' = \frac{65}{16} + \frac{21}{2} = \frac{233}{16}`, :math:`Fe_b = \left(\frac{553}{233}, \frac{1344}{233}\right)`
   * - Excircle Tangency :math:`Fe_c` (:math:`S''' = (8, -12)`)
     - :math:`LS''' = \frac{65}{16} + 12 = \frac{257}{16}`, :math:`Fe_c = \left(\frac{1672}{257}, \frac{-24}{257}\right)`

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
   * - `0057 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.png>`__
     - 37
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.notes.rst>`__)
   * - `0058 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0058.png>`__
     - 38
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0058.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0058.notes.rst>`__)
