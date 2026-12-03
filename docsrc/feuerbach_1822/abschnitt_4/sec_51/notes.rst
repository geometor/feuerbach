:layout: book
:type: notes
:canonical_id: § 51 (Notes)
:breadcrumb_title: Notes
:order: 3
:folios: 0054, 0055, 0056
:page: 34–36
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s51:

§ 51: Orthocenter–Tritangent Quadrances (OS² = 2r² − 2ρR) — Notes
=================================================================

.. rubric:: Diagnosis of the 1822 Sign-Substitution Slip, Euler E325 Bridge & Heronian (15, 13, 14) Benchmark

1. Root-Cause Diagnosis of Feuerbach's 1822 Excenter Sign Slip (§ 51, p. 35)
----------------------------------------------------------------------------

Folio ``0055`` (p. 35) preserves one of the most instructive algebraic slips in 19th-century triangle geometry:

* **Exact Incenter Derivation**: Using :ref:`Euclid I.47 <euclid:i.47>`, :person:`Feuerbach <feuerbach>` proves from coordinates the exact polynomial identity:

  .. math::

     \overline{OS}^2
     = \frac{(-a + b + c)^2 (a - b + c)^2 (a + b - c)^2 - (-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{32\Delta^2}
     = 2r^2 - 2\rho R.

  Notice that the numerator's second term is **strictly even in** :math:`a, b, c` (it depends only on :math:`a^2, b^2, c^2`)!
* **Where the Slip Enters**: Immediately below on p. 35, Feuerbach applies his side-negation rule :math:`a \mapsto -a` directly to the abbreviated symbol :math:`2r^2 - 2\rho R`—treating :math:`R \mapsto -R` as in § 49 while overlooking that :math:`\rho = 2R\cos\alpha\cos\beta\cos\gamma = \frac{(-a^2+b^2+c^2)(a^2-b^2+c^2)(a^2+b^2-c^2)}{16abc\Delta}` **also** changes sign (:math:`\rho \mapsto -\rho`)! Consequently:

  .. math::

     \rho R = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{64\Delta^2}
     \quad \text{is strictly invariant under } a \mapsto -a, b \mapsto -b, c \mapsto -c!

  Thus the exact excenter identities are:

  .. math::

     \overline{OS'}^2 = 2r'^2 - 2\rho R, \qquad
     \overline{OS''}^2 = 2r''^2 - 2\rho R, \qquad
     \overline{OS'''}^2 = 2r'''^2 - 2\rho R,

  whereas the 1822 first edition prints ``+ 2\rho R`` in all three equations and *"sammt dem Rechteck..."* (*"together with the rectangle..."*) in the verbal statement.
* **Immediate Equilateral Counterexample**: For an equilateral triangle with circumradius :math:`R = 1` (sides :math:`a = b = c = \sqrt{3}`), :math:`O = S = K`, :math:`r = \frac{1}{2}`, :math:`r' = \frac{3}{2}`, :math:`\rho = \frac{1}{4}`, and :math:`OS' = 2`, so :math:`\overline{OS'}^2 = 4`. The exact formula gives :math:`2\left(\frac{3}{2}\right)^2 - 2\left(\frac{1}{4}\right)(1) = \frac{9}{2} - \frac{1}{2} = 4`, whereas the 1822 print's ``+ 2\rho R`` gives :math:`\frac{9}{2} + \frac{1}{2} = 5 \neq 4`.
* **Downstream Propagation & Isolation**: This single sign slip propagates only into **§ 52** (p. 36) and the excenter sum of **§ 60** (pp. 40–41). Crucially, it **never enters § 53, § 54, § 55, § 56, § 57 (Feuerbach's Theorem), § 58, or § 59**, all of which remain 100% exact!

2. Concordance with Euler (1765, § 18, Formula II)
--------------------------------------------------

In :cite:`Euler (1765/1767) <euler_1765>` (§ 18, Formula II, p. 114), the same orthocenter–incenter quadrance :math:`EG^2` appears in :term:`elementary symmetric polynomials <symmetric-polynomials>` as :math:`EG^2 = \frac{r_{\text{eul}}^2}{4\mathcal{A}^2} - p^2 + 3q - \frac{4r_{\text{eul}}}{p}`. Rewriting in terms of :math:`R, r, \rho` reduces Euler's four-term formula identically to Feuerbach's two-term :math:`\overline{OS}^2 = 2r^2 - 2\rho R`—precisely illustrating Feuerbach's methodological claim in § 49!

3. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

In :func:`geometor.feuerbach.euler.prove_euler_1765_identities`, all four residuals ``feuerbach_sec51_OS_inc`` through ``feuerbach_sec51_OS_exc`` (with ``- 2*rho*R``) cancel identically to ``0`` over :math:`\mathbb{Q}(a, b, c)`. On :math:`A=(0,0), B=(14,0), C=(5,12)` (:math:`O = \left(5, \frac{15}{4}\right)`, :math:`S = (6, 4)`, :math:`R = \frac{65}{8}`, :math:`\rho = \frac{99}{52}`, :math:`2\rho R = \frac{495}{16}`):

* Projections along :math:`AB`: :math:`AF = 6`, :math:`AP = 5`, :math:`AF - AP = 1`; vertical offsets :math:`OP = \frac{15}{4}`, :math:`SF = 4`, :math:`OP - SF = -\frac{1}{4}`.
* Exact incenter quadrance: :math:`\overline{OS}^2 = 1^2 + \left(-\frac{1}{4}\right)^2 = \frac{17}{16} = 2(4)^2 - \frac{495}{16} = \frac{512 - 495}{16}`.
* Exact excenter quadrances (vs. 1822 printed values shifted by :math:`+4\rho R = +\frac{990}{16}`):

  .. list-table:: Exact vs. 1822 Printed Excenter Quadrances in § 51 on (15, 13, 14)
     :header-rows: 1
     :widths: 20 26 27 27

     * - Excenter
       - Coordinates
       - Exact (:math:`2r_k^2 - 2\rho R`)
       - 1822 Print (:math:`2r_k^2 + 2\rho R`)
     * - :math:`S'` (:math:`r' = 14`)
       - :math:`(21, 14)`
       - :math:`\frac{5777}{16}`
       - :math:`\frac{6767}{16}`
     * - :math:`S''` (:math:`r'' = \frac{21}{2}`)
       - :math:`\left(-7, \frac{21}{2}\right)`
       - :math:`\frac{3033}{16}`
       - :math:`\frac{4023}{16}`
     * - :math:`S'''` (:math:`r''' = 12`)
       - :math:`(8, -12)`
       - :math:`\frac{4113}{16}`
       - :math:`\frac{5103}{16}`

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
   * - `0054 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.png>`__
     - 34
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0054.notes.rst>`__)
   * - `0055 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0055.png>`__
     - 35
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0055.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0055.notes.rst>`__)
   * - `0056 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.png>`__
     - 36
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0056.notes.rst>`__)
