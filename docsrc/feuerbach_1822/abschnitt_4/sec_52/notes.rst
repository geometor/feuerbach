:layout: book
:type: notes
:canonical_id: §§ 52–53 (Notes)
:breadcrumb_title: Notes
:order: 4
:folios: 0056, 0057
:page: 36–37
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s52:

§§ 52–53: Orthocenter Distance Sum & Circumcenter–Orthocenter Quadrance KO² — Notes
===================================================================================

.. rubric:: Propagation Analysis for § 52, Equivalence with Euler § 18 III & Heronian (15, 13, 14) Benchmark

1. Exact Correction of § 52 vs. 1822 First Edition (Folio ``0056``, p. 36)
--------------------------------------------------------------------------

In **§ 52**, :person:`Feuerbach <feuerbach>` adds his four printed equations from **§ 51** together with his exact **§ 28** identity :math:`r^2 + r'^2 + r''^2 + r'''^2 = 4R(2R - \rho)`:

* **1822 Print Calculation**: :math:`(2r^2 - 2\rho R) + (2r'^2 + 2\rho R) + (2r''^2 + 2\rho R) + (2r'''^2 + 2\rho R) = 2 \cdot 4R(2R - \rho) + 4\rho R = 16R^2 - 4\rho R = 4R(4R - \rho)`.
* **Exact Calculation** (using the true :math:`\overline{OS_i}^2 = 2r_i^2 - 2\rho R` for all four centers):

  .. math::

     \overline{OS}^2 + \overline{OS'}^2 + \overline{OS''}^2 + \overline{OS'''}^2
     = 2 \cdot 4R(2R - \rho) - 8\rho R
     = 16R^2 - 16\rho R
     = 16R(R - \rho).

* **Equilateral Sanity Check** (:math:`R = 1, \rho = \frac{1}{4}`, :math:`OS = 0, OS' = OS'' = OS''' = 2`): The true sum is :math:`0 + 4 + 4 + 4 = 12 = 16(1)\left(1 - \frac{1}{4}\right)`, whereas :math:`4R(4R - \rho) = 4\left(4 - \frac{1}{4}\right) = 15 \neq 12`.
* **No Contamination of § 53**: Section **§ 53** derives :math:`\overline{KO}^2 = R^2 - 4\rho R` from scratch via :ref:`Euclid I.47 <euclid:i.47>` using only the exact expressions for :math:`Ac - AP` and :math:`OP - Kc` (§§ 35, 45). It is 100% independent of §§ 51–52.

2. Bridge to Euler (1765, § 18, Formula III)
--------------------------------------------

In :cite:`Euler (1765/1767) <euler_1765>` (§ 18, Formula III, p. 114), the circumcenter–orthocenter :term:`quadrance <quadrance>` is given as :math:`EH^2 = \frac{9r_{\text{eul}}^2}{16\mathcal{A}^2} - p^2 + 2q = 9R^2 - (a^2 + b^2 + c^2)`. Since :math:`a^2 + b^2 + c^2 = 4R^2(\sin^2\alpha + \sin^2\beta + \sin^2\gamma) = 8R^2(1 + \cos\alpha\cos\beta\cos\gamma) = 8R^2 + 4\rho R`, Euler's formula simplifies identically to Feuerbach's **§ 53**:

.. math::

   \overline{KO}^2 = 9R^2 - (8R^2 + 4\rho R) = R^2 - 4\rho R.

3. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

Both ``feuerbach_sec52_sum_OS2_16R_R_minus_rho`` and ``feuerbach_sec53_KO2`` vanish identically over :math:`\mathbb{Q}(a, b, c)` in :func:`geometor.feuerbach.euler.prove_euler_1765_identities`. On :math:`A=(0,0), B=(14,0), C=(5,12)` (:math:`K = \left(7, \frac{33}{8}\right)`, :math:`O = \left(5, \frac{15}{4}\right)`, :math:`R = \frac{65}{8}`, :math:`\rho = \frac{99}{52}`, :math:`\rho R = \frac{495}{32}`):

* **§ 52 exact sum**: :math:`\frac{17 + 5777 + 3033 + 4113}{16} = \frac{12940}{16} = \frac{3235}{4} = 16\left(\frac{65}{8}\right)\left(\frac{65}{8} - \frac{99}{52}\right) = 16R(R - \rho)` (whereas Feuerbach's printed :math:`4R(4R - \rho)` evaluates to :math:`\frac{7955}{8}`, exceeding the true value by :math:`12\rho R = \frac{1485}{8}`).
* **§ 53 projections & exact quadrance**: :math:`Ac - AP = 7 - 5 = 2 = \frac{15^2 - 13^2}{28}`, :math:`OP - Kc = \frac{15}{4} - \frac{33}{8} = -\frac{3}{8}`, whence:

  .. math::

     \overline{KO}^2 = 2^2 + \left(-\frac{3}{8}\right)^2 = \frac{265}{64} = \left(\frac{65}{8}\right)^2 - 4\left(\frac{495}{32}\right) = R^2 - 4\rho R.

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
   * - `0056 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.png>`__
     - 36
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.notes.rst>`__)
   * - `0057 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.png>`__
     - 37
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0057.notes.rst>`__)
