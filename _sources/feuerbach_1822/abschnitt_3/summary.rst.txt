:layout: book
:type: summary
:tracks: English: index | Summary: summary
:folios: 0050, 0051, 0052

.. _fb-abschnitt-3-summary:

Third Section: On the Center of the Circle Circumscribed about a Triangle — Summary
===================================================================================

.. rubric:: *Dritter Abschnitt: Vom Mittelpunkte des Kreises, welcher um ein Dreieck beschrieben ist* — :person:`Karl Wilhelm Feuerbach <feuerbach>` (1822, §§ 45–48, pp. 30–32, *Tab. I, Fig. 6*)

Section Overview
----------------

The Third Section is the structural bridge connecting the :term:`orthic triangle <orthic-triangle>` and orthocenter theory of Section II (`§§ 19–44`) to the grand mutual-distance calculus and Nine-Point Circle theorem of Section IV (`§§ 49–60`). Across four tightly linked paragraphs—all illustrated by *Tab. I, Fig. 6*—:person:`Feuerbach <feuerbach>` establishes the complete metric dictionary of the circumcenter :math:`K = X(3)`:

* **§ 45 — Circumcenter Apothems & Orthocenter Halving**: From :ref:`Euclid III.3 <euclid:iii.3>` and :ref:`Euclid III.20 <euclid:iii.20>`, the perpendiculars :math:`Ka, Kb, Kc` dropped from :math:`K` to the three sides equal :math:`R\cos\alpha, R\cos\beta, R\cos\gamma`—exactly half the orthocenter-to-vertex segments :math:`AO, BO, CO` (§ 32).
* **§ 46 — Five Apothem Laws**: Substituting :math:`AO = 2Ka` (and cyclic analogs) into Section II produces five classical laws in a single stroke: *Carnot*'s sum :math:`Ka + Kb + Kc = r + R`, the Pythagorean chord law :math:`a^2 + 4\overline{Ka}^2 = 4R^2` (:ref:`Euclid I.47 <euclid:i.47>`), the :term:`quadrance <quadrance>` sum :math:`\overline{Ka}^2 + \overline{Kb}^2 + \overline{Kc}^2 = R^2 - \rho R`, the constant orthic–apothem product :math:`OM \cdot Ka = ON \cdot Kb = OP \cdot Kc = \rho R`, and the product :math:`Ka \cdot Kb \cdot Kc = \frac{1}{2}\rho R^2`.
* **§ 47 — Circumradii of the Central Triangles**: The circumradii :math:`R', R'', R'''` of :math:`\triangle BCK, \triangle ACK, \triangle ABK` satisfy the circumcircle-inversion laws :math:`2R' \cdot Ka = R' \cdot AO = R^2` (and cyclically).
* **§ 48 — Ratio to Orthocenter Side-Distances**: In every acute triangle, :math:`(R' + R'' + R''') : (OM + ON + OP) = R : 2\rho` (with a subtle sign reversal in the printed obtuse case documented in the section's **Notes** track).

In :mod:`geometor.feuerbach`, all identities of Section III are verified symbolically over :math:`\mathbb{Q}(a, b, c)` and evaluated in exact rational arithmetic on the canonical Heronian :math:`(15, 13, 14)` triangle.
