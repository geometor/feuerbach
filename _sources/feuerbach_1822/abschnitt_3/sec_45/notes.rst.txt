:layout: book
:type: notes
:canonical_id: §§ 45–48 (Notes)
:breadcrumb_title: Notes
:order: 1
:folios: 0050, 0051, 0052
:page: 30–32
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s45:

Third Section (§§ 45–48): On the Circumcenter K — Notes
=======================================================

.. rubric:: Philological Errata, Euclidean Foundations & Exact Heronian (15, 13, 14) Grounding

1. 1822 Printing Slips & Sign Analysis in §§ 46 and 48
------------------------------------------------------

Careful folio-by-folio inspection of the 1822 Nuremberg first edition (:cite:`Feuerbach 1822 <feuerbach_1822>`, pp. 30–32) reveals three textual and mathematical details preserved verbatim on the German witness track:

* **§ 46, line 1 (p. 30, folio ``0050``) — Section Cross-Reference Misprint**: The 1822 print reads ``§. 32. 33. 34. 45. 36. (2)``, where ``45.`` is a typographical misprint for ``35.`` (matching relation (4), :math:`OM \cdot Ka = ON \cdot Kb = OP \cdot Kc = \rho R`, which substitutes :math:`AO = 2Ka` into § 35's :math:`AO \cdot OM = 2\rho R`). In the digitized Bayerische Staatsbibliothek witness, a contemporary 19th-century reader crossed out the digit ``4`` with a vertical ink stroke and wrote ``3`` directly above it.
* **§ 46, item 1.) (p. 31, folio ``0051``) — Inflectional Misprint**: Prints ``vom ein- und umbeschrieben Kreise.`` omitting the adjectival inflection ``-en`` on ``umbeschriebenen``.
* **§ 48, obtuse-triangle proportion (p. 32, folio ``0052``) — Unreversed Sign on One Side**: For a triangle obtuse at :math:`A` (:math:`\alpha > 90^\circ`), Feuerbach writes :math:`R'' + R''' - R' : OM - ON - OP = R : 2\overset{(1)}{\rho}` where :math:`\overset{(1)}{\rho} = -\rho = -2R\cos\alpha\cos\beta\cos\gamma > 0` and all lengths :math:`R', R'', R''', OM, ON, OP` are taken as positive unsigned magnitudes. Because :math:`\cos\alpha < 0`, the positive unsigned circumradius is :math:`R' = -\frac{R}{2\cos\alpha} > 0` while :math:`R'' = \frac{R}{2\cos\beta} > 0`, :math:`R''' = \frac{R}{2\cos\gamma} > 0`, and the unsigned orthocenter distances satisfy :math:`OM = 2R\cos\beta\cos\gamma > 0`, :math:`ON = -2R\cos\alpha\cos\gamma > 0`, :math:`OP = -2R\cos\alpha\cos\beta > 0`. Substituting into the exact algebraic identity:

  .. math::

     \frac{R'' + R''' - R'}{R}
     &= \frac{1}{2\cos\beta} + \frac{1}{2\cos\gamma} + \frac{1}{2\cos\alpha}
     = \frac{\cos\alpha\cos\beta + \cos\alpha\cos\gamma + \cos\beta\cos\gamma}{2\cos\alpha\cos\beta\cos\gamma} \\
     &= \frac{2R\cos\beta\cos\gamma + 2R\cos\alpha\cos\gamma + 2R\cos\alpha\cos\beta}{4R\cos\alpha\cos\beta\cos\gamma}
     = \frac{OM - ON - OP}{-2\overset{(1)}{\rho}}
     = \frac{ON + OP - OM}{2\overset{(1)}{\rho}}.

  Thus the exact positive-magnitude proportion is:

  .. math::

     R'' + R''' - R' : ON + OP - OM = R : 2\overset{(1)}{\rho}
     \qquad \text{(equivalently } R' - R'' - R''' : OM - ON - OP = R : 2\overset{(1)}{\rho}\text{)}.

  *Concrete check*: For the obtuse isosceles triangle :math:`\alpha = 120^\circ, \beta = \gamma = 30^\circ, R = 1`, we have :math:`\cos\alpha = -\frac{1}{2}`, :math:`\cos\beta = \cos\gamma = \frac{\sqrt{3}}{2}`, :math:`\overset{(1)}{\rho} = \frac{3}{4}`, :math:`R' = 1`, :math:`R'' = R''' = \frac{1}{\sqrt{3}}`, :math:`OM = \frac{3}{2}`, :math:`ON = OP = \frac{\sqrt{3}}{2}`. Here :math:`R'' + R''' - R' = \frac{2 - \sqrt{3}}{\sqrt{3}} > 0`, whereas :math:`OM - ON - OP = \frac{3}{2} - \sqrt{3} < 0`; reversing the sign yields :math:`ON + OP - OM = \sqrt{3} - \frac{3}{2} = \frac{\sqrt{3}}{2}(2 - \sqrt{3}) > 0`, giving the exact ratio :math:`\frac{R'' + R''' - R'}{ON + OP - OM} = \frac{2}{3} = \frac{R}{2\overset{(1)}{\rho}}`.

2. Historical & Euclidean Context
---------------------------------

* **Euclidean Propositions**: The midpoint property of :math:`a, b, c` is :ref:`Euclid III.3 <euclid:iii.3>`, the central-angle relation :math:`\angle AKc = \frac{1}{2}\angle AKB = \angle ACB` is :ref:`Euclid III.20 <euclid:iii.20>`, circumcircle construction is :ref:`Euclid IV.5 <euclid:iv.5>`, and relation (2) of § 46 (:math:`a^2 + 4\overline{Ka}^2 = 4R^2`) is :ref:`Euclid I.47 <euclid:i.47>` applied to right triangle :math:`KBa`.
* **Lazare Carnot (1803)**: Feuerbach's citation of *Carnot's Geometrie der Stellung* refers to Lazare Carnot's *Géométrie de position* (Paris, 1803; German translation by H. C. Schumacher, Altona, 1808–1810), where both :math:`AO = 2Ka` and Carnot's signed-apothem theorem :math:`Ka + Kb + Kc = R + r` appeared two decades earlier.
* **Geometric Meaning of § 47**: The circle circumscribed about :math:`\triangle BCK` is the image of side :math:`BC` under inversion in the circumcircle :math:`(K, R)` (which maps line :math:`BC` at distance :math:`Ka` from :math:`K` to a circle through :math:`K` of diameter :math:`2R' = R^2 / Ka`). Feuerbach's equation :math:`2R' \cdot Ka = R^2` is thus an early metric formulation of circle inversion!

3. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

On the canonical acute scalene Heronian triangle :math:`A=(0,0), B=(14,0), C=(5,12)` with sides :math:`(a, b, c) = (15, 13, 14)`, area :math:`\Delta = 84`, :math:`R = \frac{65}{8}`, :math:`r = 4`, and :math:`\rho = \frac{99}{52}` (so :math:`\rho R = \frac{495}{32}`), every identity of §§ 45–48 evaluates in exact rational arithmetic over :math:`\mathbb{Q}`:

.. list-table:: Exact Rational Evaluation of §§ 45–48 on the (15, 13, 14) Triangle
   :header-rows: 1
   :widths: 32 68

   * - Quantity / Identity
     - Exact Rational Value
   * - Angle cosines
     - :math:`\cos\alpha = \frac{5}{13}`, :math:`\cos\beta = \frac{3}{5}`, :math:`\cos\gamma = \frac{33}{65}`
   * - Circumcenter apothems (§ 45)
     - :math:`Ka = \frac{25}{8}`, :math:`Kb = \frac{39}{8}`, :math:`Kc = \frac{33}{8}`
   * - Orthocenter–vertex distances (§ 45)
     - :math:`AO = \frac{25}{4} = 2Ka`, :math:`BO = \frac{39}{4} = 2Kb`, :math:`CO = \frac{33}{4} = 2Kc`
   * - Carnot sum (§ 46 (1))
     - :math:`Ka + Kb + Kc = \frac{25 + 39 + 33}{8} = \frac{97}{8} = 4 + \frac{65}{8} = r + R`
   * - Apothem quadrance sum (§ 46 (3))
     - :math:`\overline{Ka}^2 + \overline{Kb}^2 + \overline{Kc}^2 = \frac{625 + 1521 + 1089}{64} = \frac{3235}{64} = \frac{4225}{64} - \frac{495}{32} = R^2 - \rho R`
   * - Orthic–apothem products (§ 46 (4))
     - :math:`OM = \frac{99}{20}`, :math:`ON = \frac{165}{52}`, :math:`OP = \frac{15}{4}`; :math:`OM \cdot Ka = ON \cdot Kb = OP \cdot Kc = \frac{495}{32} = \rho R`
   * - Apothem product (§ 46 (5))
     - :math:`Ka \cdot Kb \cdot Kc = \frac{32175}{512} = \frac{1}{2}\left(\frac{99}{52}\right)\left(\frac{65}{8}\right)^2 = \frac{1}{2}\rho R^2`
   * - Central circumradii (§ 47)
     - :math:`R' = \frac{169}{16}`, :math:`R'' = \frac{325}{48}`, :math:`R''' = \frac{4225}{528}`; :math:`2R' \cdot Ka = R' \cdot AO = \frac{4225}{64} = R^2`
   * - § 48 proportion
     - :math:`R' + R'' + R''' = \frac{4459}{176}`, :math:`OM + ON + OP = \frac{3087}{260}`, ratio :math:`\frac{4459/176}{3087/260} = \frac{845}{396} = \frac{R}{2\rho}`

See :mod:`geometor.feuerbach.primitives` and :mod:`geometor.feuerbach.euler` for the exact symbolic constructions of :math:`K = X(3) = \left(7, \frac{33}{8}\right)` and :math:`O = X(4) = \left(5, \frac{15}{4}\right)`.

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
   * - `0050 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0050.png>`__
     - 30
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0050.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0050.notes.rst>`__)
   * - `0051 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0051.png>`__
     - 31
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0051.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0051.notes.rst>`__)
   * - `0052 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0052.png>`__
     - 32
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0052.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0052.notes.rst>`__)
