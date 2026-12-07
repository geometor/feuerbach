:layout: book
:type: notes
:canonical_id: §§ 3–7 (Notes)
:breadcrumb_title: Notes
:order: 3
:folios: 0023, 0024, 0025
:page: 3–5
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s03:

§§ 3–7 — Notes
==============

.. rubric:: Symmetric Polynomial Laws of the Tritangent Radii — 1822 Witness Errata, Euler Bridge & Rational Verification (pp. 3–5)

1. Press Correction in § 7 (p. 4, Folio `0024`)
-----------------------------------------------

In the bottom display equation of **§ 7** on p. 4 (`0024.png`), the denominator ``2`` in :math:`-\frac{1}{2}(a+b+c)^2` shows a visible press/hand correction over an originally set ``4``. Algebraically, subtracting :math:`2(r'r'' + r'r''' + r''r''') = 2 \cdot \frac{1}{4}(a+b+c)^2 = \frac{1}{2}(a+b+c)^2` strictly requires ``2``, confirmed verbatim by Feuerbach's own prose on p. 5: *"weniger dem halben Quadrat vom Umfange des Dreiecks"* (*"less half the square of the perimeter of the triangle"*).

2. Bridge to Euler's *Solutio facilis* (1765, § 10)
---------------------------------------------------

In :cite:`*Solutio facilis* <euler_1765>` (§ 10), :person:`Euler <euler>` generated every metric invariant from the three :term:`elementary symmetric polynomials <symmetric-polynomials>` :math:`p = a + b + c`, :math:`q = ab + ac + bc`, and :math:`r_{\text{Eul}} = abc`. Feuerbach's **§§ 2–6** establish the exact polynomial dictionary between Euler's side-basis :math:`(p, q, r_{\text{Eul}})` and the radius-basis :math:`(R, r, r', r'', r''')`:

.. math::

   p = 2\sqrt{r'r'' + r'r''' + r''r'''}, \qquad
   q = r(r'+r''+r''') + r'r'' + r'r''' + r''r''', \qquad
   r_{\text{Eul}} = 4R\sqrt{rr'r''r'''}.

In particular, **§ 4** is the cleared-denominator form of the harmonic reciprocal identity :math:`\frac{1}{r} = \frac{1}{r'} + \frac{1}{r''} + \frac{1}{r'''}`.

3. Exact Rational Verification on (15, 13, 14)
----------------------------------------------

With :math:`(a, b, c) = (15, 13, 14)`, :math:`s = 21`, :math:`\triangle = 84`, :math:`R = \frac{65}{8}`, and :math:`(r, r', r'', r''') = (4, 14, \frac{21}{2}, 12)`:

- **§ 3**: :math:`r'r'' + r'r''' + r''r''' = 147 + 168 + 126 = 441 = 21^2 = s^2`.
- **§ 4**: :math:`r'r''r''' = 14 \cdot \frac{21}{2} \cdot 12 = 1764 = 4 \cdot 441 = 21 \cdot 84`.
- **§ 5**: :math:`r' + r'' + r''' = \frac{73}{2} = 4 + 4 \cdot \frac{65}{8} = r + 4R`.
- **§ 6 (1)**: :math:`4 \cdot \frac{73}{2} + 441 = 146 + 441 = 587 = 15\cdot 13 + 15\cdot 14 + 13\cdot 14`.
- **§ 6 (2)**: :math:`441 - 146 = 295 = \frac{1}{2}(225 + 169 + 196)`.
- **§ 7**: :math:`14^2 + \bigl(\frac{21}{2}\bigr)^2 + 12^2 = \frac{1801}{4} = \bigl(\frac{73}{2}\bigr)^2 - \frac{1}{2}(42)^2`.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0023``–``0025`` (pp. 3–5) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/feuerbach/tree/main/resources/feuerbach/folios>`_ · `Edit this unit <https://github.com/geometor/feuerbach/tree/main/docsrc/feuerbach_1822/abschnitt_1/sec_03>`_.
