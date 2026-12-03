:layout: book
:type: summary
:canonical_id: § 51 (Summary)
:breadcrumb_title: Summary
:order: 3
:folios: 0054, 0055, 0056
:page: 34–36
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-summary-s51:

§ 51: Orthocenter–Tritangent Quadrances (OS² = 2r² − 2ρR) — Summary
===================================================================

.. rubric:: Analytical Overview — *§. 51. Abstände des Höhenschnittpunkts O von S, S', S'', S'''* (pp. 34–36)

Section Overview
----------------

In **§ 51**, :person:`Feuerbach <feuerbach>` demonstrates the decisive power of introducing the :term:`orthic triangle <orthic-triangle>` inradius :math:`\rho = 2R\cos\alpha\cos\beta\cos\gamma`:

* **Exact Orthocenter–Incenter Formula**: Applying :ref:`Euclid I.47 <euclid:i.47>` to the coordinate projections :math:`AF - AP` and :math:`OP - SF` along and perpendicular to side :math:`AB`, Feuerbach simplifies :person:`Euler <euler>`'s four-term symmetric polynomial expression (:cite:`E325, § 18 II <euler_1765>`) into the remarkably compact :term:`quadrance <quadrance>` identity:

  .. math::

     \overline{OS}^2 = 2r^2 - 2\rho R = 2r^2 - 4R^2\cos\alpha\cos\beta\cos\gamma.

  This exact formula is one of the three pillars substituted into Apollonius's median theorem in **§ 57** to prove Feuerbach's Theorem (where :math:`-2\rho R` cancels identically!).
* **The Historical Excenter Sign-Substitution Slip**: When extending :math:`\overline{OS}^2 = 2r^2 - 2\rho R` to the three excenters by replacing :math:`a, b, c` with :math:`-a, -b, -c`, Feuerbach flips the sign of :math:`-2\rho R` to :math:`+2\rho R` (forgetting that :math:`\rho` negates alongside :math:`R`, leaving :math:`\rho R` strictly even!). The true exact identities over :math:`\mathbb{Q}(a, b, c)` are:

  .. math::

     \overline{OS'}^2 = 2r'^2 - 2\rho R, \qquad
     \overline{OS''}^2 = 2r''^2 - 2\rho R, \qquad
     \overline{OS'''}^2 = 2r'''^2 - 2\rho R.

* **Obtuse-Triangle Continuity**: In an obtuse triangle (e.g., at :math:`A`), :math:`\rho = -\overset{(1)}{\rho} < 0` automatically turns :math:`-2\rho R` into :math:`+2\overset{(1)}{\rho}R`, so the single formula :math:`\overline{OS}^2 = 2r^2 - 2\rho R` remains universally valid across acute, right (:math:`\rho = 0`), and obtuse triangles!
