:layout: book
:type: notes
:canonical_id: §§ 58–60 (Notes)
:breadcrumb_title: Notes
:order: 6
:folios: 0059, 0060, 0061
:page: 39–41
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s58:

§§ 58–60: Distance Sums from L and the Centroid G on KO — Notes
===============================================================

.. rubric:: Why §§ 58–59 Are Exact, Harmonic Range, Stewart's Relation, § 60 Sign Analysis & Heronian (15, 13, 14) Benchmark

1. Exactness of §§ 58–59 vs. 1822 Sign & Printing Slips in § 60
---------------------------------------------------------------

* **§§ 58–59 Are 100% Exact**: Both theorems build solely on the four exact tangency lengths of **§ 57** (:math:`LS = \frac{1}{2}R - r`, :math:`LS^{(k)} = \frac{1}{2}R + r^{(k)}`), together with the exact identities of **§ 5**, **§ 28**, **§ 50**, and **§ 53**. Notice the geometric reason **§ 59** holds: the centroid of the four tritangent centers :math:`S, S', S'', S'''` satisfies the exact identity :math:`\sum \overline{LS_i}^2 - \sum \overline{KS_i}^2 = 4\overline{KL}^2 = \overline{KO}^2`!
* **§ 60, p. 40 (Folio ``0060``) — Typographical Turned Letter**: The 1822 first edition prints ``Qnadrate`` (turned ``u`` sort appearing as ``n``) in the verbal theorem; a contemporary reader hand-corrected it by writing ``u`` above the ``n`` in the scanned BSB copy.
* **§ 60, pp. 40–41 (Folios ``0060``–``0061``) — Repeated Excenter Sign Slip**:
  1. The incenter formula derived directly from :math:`9\overline{GS}^2 = 6\overline{KS}^2 + 3\overline{OS}^2 - 2\overline{KO}^2` is 100% exact:

     .. math::

        \overline{GS}^2 = \frac{2}{9}R(2R + \rho) - \frac{2}{3}r(2R - r).

  2. When Feuerbach negates :math:`a, b, c` successively to obtain :math:`\overline{GS^{(k)}}^2`, he again negates :math:`R` without negating :math:`\rho`, mistakenly changing :math:`+\frac{2}{9}\rho R` into :math:`-\frac{2}{9}\rho R`! Because :math:`\rho R` is strictly invariant under :math:`a \mapsto -a`, the exact excenter identities are:

     .. math::

        \overline{GS'}^2 &= \frac{2}{9}R(2R + \rho) + \frac{2}{3}r'(2R + r'), \\
        \overline{GS''}^2 &= \frac{2}{9}R(2R + \rho) + \frac{2}{3}r''(2R + r''), \\
        \overline{GS'''}^2 &= \frac{2}{9}R(2R + \rho) + \frac{2}{3}r'''(2R + r''').

  3. Summing all four exact quadrances via § 5 (:math:`r' + r'' + r''' - r = 4R`) and § 28 (:math:`\sum r_i^2 = 4R(2R - \rho)`) gives:

     .. math::

        \sum_{i=0}^{3} \overline{GS_i}^2
        = \frac{8}{9}R(2R + \rho) + \frac{4}{3}R(4R) + \frac{2}{3}\cdot 4R(2R - \rho)
        = \frac{16 + 48 + 48}{9}R^2 + \frac{8 - 24}{9}\rho R
        = \frac{16}{9}R(7R - \rho).

     By contrast, Feuerbach's printed excenter sign produced :math:`\frac{2}{9}R(2R + \rho) + 3\cdot\frac{2}{9}R(2R - \rho) = \frac{4}{9}R(4R - \rho)`, giving :math:`\frac{28}{9}R(4R - \rho)`.
  4. **Why the Printed ``7 : 9`` Ratio Appeared**: Because BOTH Feuerbach's flawed § 52 sum (:math:`4R(4R - \rho)`) and his flawed § 60 sum (:math:`\frac{28}{9}R(4R - \rho)`) shared the spurious factor :math:`(4R - \rho)`, dividing them accidentally cancelled :math:`(4R - \rho)` and yielded the phantom universal ratio :math:`7 : 9`! The exact ratio depends on the triangle shape via :math:`\rho / R`:

     .. math::

        \frac{9\left(\overline{GS}^2 + \overline{GS'}^2 + \overline{GS''}^2 + \overline{GS'''}^2\right)}{\overline{OS}^2 + \overline{OS'}^2 + \overline{OS''}^2 + \overline{OS'''}^2}
        = \frac{16R(7R - \rho)}{16R(R - \rho)}
        = \frac{7R - \rho}{R - \rho}.

     *Equilateral check* (:math:`R = 1, \rho = \frac{1}{4}`, where :math:`G = O = K`, so :math:`\sum \overline{GS_i}^2 = \sum \overline{OS_i}^2 = 12`): The exact formula gives :math:`\frac{16}{9}\left(7 - \frac{1}{4}\right) = 12` and ratio :math:`\frac{9 \cdot 12}{12} = 9 = \frac{7 - 1/4}{1 - 1/4}` (indeed :math:`G = O` forces :math:`\sum \overline{GS_i}^2 / \sum \overline{OS_i}^2 = 1`, immediately refuting :math:`7/9`!).

2. Harmonic Range on the Euler Line & Stewart's Identity
--------------------------------------------------------

* **Projective Harmonic Range**: From :math:`GK = \frac{1}{3}KO`, :math:`GO = \frac{2}{3}KO`, :math:`GL = \frac{1}{6}KO`, and :math:`LO = LK = \frac{1}{2}KO`, the four centers along the :term:`Euler line <euler-line>` form a :term:`harmonic range <harmonic-range>` (:person:`Pappus <pappus>`, Book VII):

  .. math::

     (O, G; L, K) = \frac{OL}{GL} : \frac{OK}{GK} = \frac{+1/2}{-1/6} : \frac{+1}{+1/3} = \frac{-3}{+3} = -1.

  Notice that :math:`L` and :math:`K` divide :math:`OG` internally and externally in the exact ratio :math:`3 : 1`.
* **Equivalence with Euler (1765, § 18) & Stewart (1746)**: Feuerbach's law-of-cosines deduction (:ref:`Euclid II.12 <euclid:ii.12>`–:ref:`II.13 <euclid:ii.13>`):

  .. math::

     9\overline{GS}^2 = 6\overline{KS}^2 + 3\overline{OS}^2 - 2\overline{KO}^2

  is identical to :person:`Euler <euler>`'s four-center :person:`Stewart <stewart>` relation (:cite:`E325, § 18, p. 114 <euler_1765>`): substituting :math:`\overline{KO}^2 = \frac{9}{4}\overline{GO}^2` and multiplying by :math:`\frac{2}{3}` gives :math:`6\overline{GS}^2 + 3\overline{GO}^2 = 4\overline{KS}^2 + 2\overline{OS}^2` (Euler's :math:`4GH^2 + 2EG^2 = 3EF^2 + 6FG^2`).

3. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

In :func:`geometor.feuerbach.euler.prove_euler_1765_identities` and :func:`geometor.feuerbach.tangency.construct_feuerbach_tangency`, ``feuerbach_sec59_sum_LS2_13R2_4Rrho``, ``feuerbach_sec60_9sumGS2_16R_7R_minus_rho``, and ``is_harmonic(X4, X2, X5, X3)`` all verify identically over :math:`\mathbb{Q}`. On :math:`A=(0,0), B=(14,0), C=(5,12)` (:math:`G = \left(\frac{19}{3}, 4\right)`, :math:`S = (6, 4)`, :math:`R = \frac{65}{8}`, :math:`\rho = \frac{99}{52}`):

.. list-table:: Exact Rational Verification of §§ 58–60 on the (15, 13, 14) Triangle
   :header-rows: 1
   :widths: 34 66

   * - Quantity / Identity
     - Exact Rational Value
   * - § 58 linear sum :math:`\sum LS_i`
     - :math:`\frac{1 + 289 + 233 + 257}{16} = \frac{780}{16} = \frac{195}{4} = 6\left(\frac{65}{8}\right) = 6R`
   * - § 59 quadratic sum :math:`\sum \overline{LS_i}^2`
     - :math:`\frac{1 + 83521 + 54289 + 66049}{256} = \frac{50965}{64} = 13R^2 - 4\rho R = \overline{KO}^2 + \sum \overline{KS_i}^2`
   * - § 60 Euler-line segments from :math:`G`
     - :math:`\overline{GK}^2 = \frac{265}{576}`, :math:`\overline{GO}^2 = \frac{265}{144}`, :math:`\overline{GL}^2 = \frac{265}{2304}`
   * - § 60 incenter quadrance :math:`\overline{GS}^2`
     - :math:`\overline{GS}^2 = \frac{1}{9}` (notice :math:`G` and :math:`S` share :math:`y = 4` because :math:`a + b = 2c`!)
   * - § 60 exact excenter quadrances
     - :math:`\overline{GS'}^2 = \frac{2836}{9}`, :math:`\overline{GS''}^2 = \frac{7921}{36}`, :math:`\overline{GS'''}^2 = \frac{2329}{9}`
   * - § 60 exact sum vs. 1822 print
     - Exact :math:`\sum \overline{GS_i}^2 = \frac{28585}{36} = \frac{16}{9}R(7R - \rho)` (1822 print :math:`\frac{28}{9}R(4R - \rho) = \frac{55685}{72}`)
   * - § 60 exact ratio :math:`9\sum \overline{GS_i}^2 / \sum \overline{OS_i}^2`
     - :math:`\frac{5717}{647} = \frac{7R - \rho}{R - \rho}` (compare the 1822 print's spurious :math:`7`)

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
   * - `0059 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0059.png>`__
     - 39
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0059.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0059.notes.rst>`__)
   * - `0060 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0060.png>`__
     - 40
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0060.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0060.notes.rst>`__)
   * - `0061 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.png>`__
     - 41
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0061.notes.rst>`__)
