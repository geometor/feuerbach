:layout: book
:type: summary
:canonical_id: §§ 3–7 (Summary)
:breadcrumb_title: Summary
:order: 3
:folios: 0023, 0024, 0025
:page: 3–5
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-summary-s03:

§§ 3–7. Symmetric Polynomial Laws of the Tritangent Radii — Summary
===================================================================

.. rubric:: Analytical Synopsis of §§ 3–7 (pp. 3–5)

Building immediately on :person:`L'Huilier <lhuilier>`'s product theorem (§ 2), Feuerbach derives the complete elementary symmetric basis of the three exradii :math:`(r', r'', r''')` in terms of the side-length invariants :math:`(a, b, c)`, area :math:`\triangle`, inradius :math:`r`, and circumradius :math:`R`:

.. list-table:: Symmetric Exradius Identities (§§ 3–7)
   :header-rows: 1
   :widths: 12 44 44

   * - Section
     - Algebraic Identity
     - Geometric Meaning
   * - **§ 3**
     - :math:`r'r'' + r'r''' + r''r''' = s^2 = \frac{1}{4}(a+b+c)^2`
     - Pairwise exradius rectangles equal the squared semiperimeter.
   * - **§ 4**
     - :math:`r'r''r''' = r(r'r'' + r'r''' + r''r''') = s\triangle`
     - Reciprocal law :math:`\frac{1}{r} = \frac{1}{r'} + \frac{1}{r''} + \frac{1}{r'''}` in solid-volume form.
   * - **§ 5**
     - :math:`r' + r'' + r''' = r + 4R`
     - Fundamental linear bridge linking all four tritangent radii to the circumdiameter :math:`2R`.
   * - **§ 6 (1)**
     - :math:`\sum_{i < j} r_i r_j = ab + ac + bc`
     - All six pairwise radius rectangles recover :person:`Euler <euler>`'s second :term:`symmetric polynomial <symmetric-polynomials>` :math:`q = ab + ac + bc`.
   * - **§ 6 (2)**
     - :math:`(r'r'' + r'r''' + r''r''') - r(r'+r''+r''') = \frac{1}{2}(a^2+b^2+c^2)`
     - Recovers half the sum of squared sides (:term:`quadrances <quadrance>`).
   * - **§ 7**
     - :math:`r'^2 + r''^2 + r'''^2 = (r + 4R)^2 - 2s^2`
     - Sum of exradius squares, recast in § 28 via the orthic inradius :math:`\rho` as :math:`r^2 + r'^2 + r''^2 + r'''^2 = 4R(2R - \rho)`.

Together, §§ 3–5 determine the monic cubic polynomial whose roots are the three exradii :math:`r', r'', r'''`:

.. math::

   x^3 - (r + 4R)x^2 + s^2 x - s\triangle = 0.
