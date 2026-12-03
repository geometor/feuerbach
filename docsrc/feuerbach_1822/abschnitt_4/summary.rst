:layout: book
:type: summary
:tracks: English: index | Summary: summary
:folios: 0053, 0054, 0055, 0056, 0057, 0058, 0059, 0060, 0061

.. _fb-abschnitt-4-summary:

Fourth Section: Determination of the Mutual Position of the Principal Points — Summary
======================================================================================

.. rubric:: *Vierter Abschnitt: Bestimmung der gegenseitigen Lage der vornehmsten bisher betrachteten Punkte* — :person:`Karl Wilhelm Feuerbach <feuerbach>` (1822, §§ 49–60, pp. 33–41, *Tab. II, Fig. 7*)

Section Overview
----------------

The Fourth Section is the historical centerpiece of :person:`Karl Wilhelm Feuerbach <feuerbach>`'s 1822 Nuremberg monograph, guided throughout by *Tab. II, Fig. 7*. Explicitly extending :person:`Leonhard Euler <euler>`'s 1765 St. Petersburg memoir (:cite:`E325 <euler_1765>`) by introducing the :term:`orthic triangle <orthic-triangle>` inradius :math:`\rho = 2R\cos\alpha\cos\beta\cos\gamma`, Feuerbach systematically determines the mutual :term:`quadrances <quadrance>` among the circumcenter :math:`K = X(3)`, orthocenter :math:`O = X(4)`, :term:`nine-point center <nine-point-circle>` :math:`L = X(5)`, centroid :math:`G = X(2)`, and the four :term:`tritangent centers <tritangent-circles>` :math:`S, S', S'', S'''`:

* **§ 49 — Circumcenter to Tritangent Centers (Euler 1765 & Fuß 1797)**: Proves :math:`\overline{KS}^2 = R^2 - 2rR` and :math:`\overline{KS^{(k)}}^2 = R^2 + 2r^{(k)}R` via :ref:`Euclid I.47 <euclid:i.47>`, crediting :person:`Euler <euler>`, :person:`L'Huilier <lhuilier>` (:cite:`1810 <lhuilier_1810>`), and :person:`Fuß <fuss>` (:cite:`1797 <fuss_1797>`).
* **§ 50 — Circumcenter Quadrance Sum**: Sums the four formulas via § 5 to obtain the shape-independent invariant :math:`\overline{KS}^2 + \overline{KS'}^2 + \overline{KS''}^2 + \overline{KS'''}^2 = 12R^2`.
* **§ 51 — Orthocenter to Tritangent Centers**: Derives the compact exact incenter formula :math:`\overline{OS}^2 = 2r^2 - 2\rho R` (matching Euler § 18 II); introduces the historical sign-substitution slip (`+2\rho R` for `-2\rho R`) on the three excenters, documented in full in the **Notes** track.
* **§§ 52–53 — Orthocenter Sum & Circumcenter–Orthocenter Quadrance (`KO²`)**: Sums the orthocenter distances (§ 52, exact law :math:`16R(R - \rho)` vs. printed :math:`4R(4R - \rho)`) and derives the exact, uncontaminated Euler-line length :math:`\overline{KO}^2 = R^2 - 4\rho R` (§ 53).
* **§§ 54–57 — The Nine-Point Circle & Feuerbach's Fourfold Tangency Theorem**: Proves :math:`\overline{OL}^2 = \frac{1}{4}R^2 - \rho R \implies KO = 2\,OL` (§ 54), proves :math:`LJ = \frac{1}{2}(OP + Kc)` placing :math:`L` at the midpoint of :math:`KO` (§ 55), shows circle :math:`\left(L, \frac{1}{2}R\right)` passes through all three side midpoints as well as all three altitude feet (§ 56), and crowns the treatise in **§ 57** via Apollonius's median law (:ref:`Euclid II.12 <euclid:ii.12>`–:ref:`II.13 <euclid:ii.13>`): :math:`-2\rho R` cancels identically to yield :math:`LS = \frac{1}{2}R - r` and :math:`LS^{(k)} = \frac{1}{2}R + r^{(k)}`, establishing internal tangency to the incircle at :term:`X(11) <feuerbach-point>` (:ref:`Euclid III.11 <euclid:iii.11>`) and external tangency to all three excircles at the :term:`Feuerbach triangle <feuerbach-triangle>` (:ref:`Euclid III.12 <euclid:iii.12>`).
* **§§ 58–60 — Sums from L & Centroid G on the Euler Line**: Proves the exact linear sum :math:`\sum LS_i = 6R` (§ 58) and quadratic identity :math:`\sum \overline{LS_i}^2 = 13R^2 - 4\rho R = \overline{KO}^2 + \sum \overline{KS_i}^2` (§ 59), locates centroid :math:`G` at the first trisection point of :math:`KO` from :math:`K` (:ref:`Euclid VI.4 <euclid:vi.4>`, forming the :term:`harmonic range <harmonic-range>` :math:`(O, G; L, K) = -1`), and derives :math:`\overline{GS}^2 = \frac{2}{9}R(2R + \rho) - \frac{2}{3}r(2R - r)` via :person:`Stewart <stewart>`'s law (§ 60, with the exact excenter sum :math:`9\sum \overline{GS_i}^2 = 16R(7R - \rho)` verified in :mod:`geometor.feuerbach.euler`).

All exact polynomial identities and the rational Heronian :math:`(15, 13, 14)` benchmark (with :math:`X(11) = (6, 8)`) are symbolically proved in :mod:`geometor.feuerbach.euler` and :mod:`geometor.feuerbach.tangency`.
