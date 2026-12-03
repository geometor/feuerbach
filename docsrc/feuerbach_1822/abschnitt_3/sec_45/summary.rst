:layout: book
:type: summary
:canonical_id: §§ 45–48 (Summary)
:breadcrumb_title: Summary
:order: 1
:folios: 0050, 0051, 0052
:page: 30–32
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-summary-s45:

Third Section (§§ 45–48): On the Circumcenter K — Summary
=========================================================

.. rubric:: Analytical Overview — *Dritter Abschnitt: Vom Mittelpunkte des Kreises, welcher um ein Dreieck beschrieben ist* (pp. 30–32)

Key Results of §§ 45–48
-----------------------

In the four concise paragraphs of the Third Section, :person:`Karl Wilhelm Feuerbach <feuerbach>` transfers the entire orthocenter metric calculus of Section II (`§§ 32–38`) onto the circumcenter :math:`K = X(3)` and its perpendicular apothems :math:`Ka, Kb, Kc` (*Tab. I, Fig. 6*):

* **§ 45 — Half-Distance Bridge (`AO = 2Ka`)**: By :ref:`Euclid III.3 <euclid:iii.3>` and :ref:`Euclid III.20 <euclid:iii.20>`, the perpendiculars from :math:`K` to sides :math:`BC, AC, AB` meet those sides at their midpoints :math:`a, b, c` with :math:`\angle AKc = \gamma`, giving:

  .. math::

     Ka = R\cos\alpha = \frac{1}{2}AO, \qquad
     Kb = R\cos\beta = \frac{1}{2}BO, \qquad
     Kc = R\cos\gamma = \frac{1}{2}CO.

  This factor-of-two identity is the exact geometric engine behind Section IV's proof that the :term:`nine-point center <nine-point-circle>` :math:`L` bisects :math:`KO` (§§ 54–55) and that the centroid :math:`G` trisects :math:`KO` (§ 60).
* **§ 46 — Five Fundamental Apothem Laws**: Substituting :math:`AO = 2Ka`, :math:`BO = 2Kb`, :math:`CO = 2Kc` into §§ 32–36 (2) immediately yields five metric laws:

  1. *Carnot's Theorem*: :math:`Ka + Kb + Kc = r + R` (for an acute triangle; signed apothems in general).
  2. *Pythagorean Chord Law* (:ref:`Euclid I.47 <euclid:i.47>`): :math:`a^2 + 4\overline{Ka}^2 = b^2 + 4\overline{Kb}^2 = c^2 + 4\overline{Kc}^2 = 4R^2`.
  3. *Sum of Apothem Quadrances*: :math:`\overline{Ka}^2 + \overline{Kb}^2 + \overline{Kc}^2 = R^2 - \rho R`.
  4. *Orthic–Circumcenter Product Invariant*: :math:`OM \cdot Ka = ON \cdot Kb = OP \cdot Kc = \rho R` (used directly in § 55 to establish the collinearity of :math:`O, L, K`!).
  5. *Apothem Volume Law*: :math:`Ka \cdot Kb \cdot Kc = \frac{1}{2}\rho R^2`.

* **§ 47 — Circumradii of the Three Central Subtriangles (`BCK`, `ACK`, `ABK`)**: Denoting their circumradii by :math:`R', R'', R'''`, Feuerbach obtains :math:`R' = \frac{R}{2\cos\alpha}`, :math:`R'' = \frac{R}{2\cos\beta}`, :math:`R''' = \frac{R}{2\cos\gamma}`, yielding the exact inversions:

  .. math::

     2R' \cdot Ka = 2R'' \cdot Kb = 2R''' \cdot Kc = R^2, \qquad
     R' \cdot AO = R'' \cdot BO = R''' \cdot CO = R^2.

* **§ 48 — Proportionality with Orthocenter Side-Distances**: Summing :math:`R' + R'' + R'''` via § 38 gives :math:`2\rho(R' + R'' + R''') = r^2 + R(\rho + 2r) = R(OM + ON + OP)`, whence in every acute triangle:

  .. math::

     (R' + R'' + R''') : (OM + ON + OP) = R : 2\rho.

Role in the Treatise
--------------------

Section III completes the preparatory symmetry between the orthocenter :math:`O` (Section II) and circumcenter :math:`K` (Section III). Every formula needed for Section IV's distance derivations—specifically :math:`Kc = \frac{c(a^2+b^2-c^2)}{8\Delta}` (§ 49, § 53), :math:`OP \cdot Kc = \rho R` (§ 55), and :math:`CO = 2Kc` (§ 60)—originates here.
