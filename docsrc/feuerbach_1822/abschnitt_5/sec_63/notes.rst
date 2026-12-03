:layout: book
:type: notes
:canonical_id: §§ 63–70 (Notes)
:breadcrumb_title: Notes
:order: 2
:folios: 0063, 0064, 0065, 0066, 0067
:page: 43–47
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s63:

Critical & Symbolic Notes — §§ 63–70: Contact-Orthic Chain & Fraktur Radii
==========================================================================

.. rubric:: Philological Apparatus, 1822 Errata & Exact Symbolic Verification (Folios 0063–0067, Tab. III Fig. 9–10)

1. Angle-Doubling Involution & Homothety (§ 63)
-----------------------------------------------

For any triangle :math:`\triangle ABC` with angles :math:`(\alpha, \beta, \gamma)`:

* The incircle contact triangle :math:`\triangle DEF` is always acute, with angles :math:`(90^\circ - \frac{1}{2}\alpha,\; 90^\circ - \frac{1}{2}\beta,\; 90^\circ - \frac{1}{2}\gamma)`.
* Passing from an acute triangle to its :term:`orthic triangle <orthic-triangle>` applies the map :math:`\theta \mapsto 180^\circ - 2\theta`, which restores the original angles: :math:`180^\circ - 2(90^\circ - \frac{1}{2}\alpha) = \alpha`.
* By the tangent-chord theorem (:ref:`Euclid III.32 <euclid:iii.32>`), :math:`\angle AEF = \angle FDE = \angle Emp`, so :math:`mp \parallel AC` (and cyclically :math:`mn \parallel AB`, :math:`np \parallel BC`), yielding a pure homothety of linear ratio :math:`\frac{r}{2R}` and area ratio :math:`\frac{r^2}{4R^2}`.
* By contrast, every excircle contact triangle :math:`\delta', \delta'', \delta'''` is always obtuse (since :math:`90^\circ + \frac{1}{2}\alpha > 90^\circ` for :math:`D'E'F'` at :math:`D'`), which is why :person:`Feuerbach <feuerbach>` proves in **§ 66** that :math:`\mathfrak{r}` is always an inradius while :math:`\mathfrak{r}', \mathfrak{r}'', \mathfrak{r}'''` are always exradii—unaffected by whether :math:`\triangle ABC` itself is acute or obtuse.

2. Critical Typographic Distinction: Fraktur :math:`\mathfrak{r}` vs. Roman :math:`r`
-------------------------------------------------------------------------------------

Beginning in **§ 66** (p. 45, folio ``0065``), Feuerbach introduces four **Fraktur** letters :math:`\mathfrak{r}, \mathfrak{r}', \mathfrak{r}'', \mathfrak{r}'''` alongside the **Roman** tritangent radii :math:`r, r', r'', r'''`. Preserving this typeface distinction is algebraically indispensable—especially in mixed identities such as :math:`d^2 + e^2 + f^2 = 4r(\mathfrak{r} + 2r)` (§ 69) and :math:`\rho'\rho''\rho''' = \mathfrak{r}\rho r` (§ 76).

3. Exact Rational Verification on the Canonical (15, 13, 14) Triangle
---------------------------------------------------------------------

On :math:`(a, b, c) = (15, 13, 14)` (:math:`\triangle = 84`, :math:`R = \frac{65}{8}`, :math:`r = 4`, :math:`(r', r'', r''') = (14, \frac{21}{2}, 12)`, :math:`\rho = \frac{99}{52}`, :math:`Q = \frac{\triangle}{R} = \frac{672}{65}`):

* **Contact & nested orthic areas (§§ 63–64)**:

  .. math::

     (\delta, \delta', \delta'', \delta''') = \left(\frac{1344}{65},\; \frac{4704}{65},\; \frac{3528}{65},\; \frac{4032}{65}\right), \qquad
     (\mu, \mu', \mu'', \mu''') = \left(\frac{21504}{4225},\; \frac{263424}{4225},\; \frac{148176}{4225},\; \frac{193536}{4225}\right).

  Their sum is :math:`\sum \mu^{(k)} = \frac{125328}{845}`, and adding :math:`\triangle MNP = \frac{16632}{845}` gives :math:`\frac{141960}{845} = 168 = 2\triangle` identically.
* **Fraktur radii (§§ 66–68)**:

  .. math::

     (\mathfrak{r}, \mathfrak{r}', \mathfrak{r}'', \mathfrak{r}''') = \left(\frac{64}{65},\; \frac{784}{65},\; \frac{441}{65},\; \frac{576}{65}\right).

  Their sum is :math:`\frac{1865}{65} = \frac{373}{13} = 2\left(\frac{65}{4} - \frac{99}{52}\right) = 2(2R - \rho)` (**§ 68**), and :math:`16\mathfrak{r}\mathfrak{r}'\mathfrak{r}''\mathfrak{r}''' = \frac{203928109056}{17850625} = \left(\frac{672}{65}\right)^4 = Q^4` (**§ 67**).

4. 1822 Printing Slips & Contemporary Marginalia (Folios 0063–0067)
-------------------------------------------------------------------

* **Folio 0063 (p. 43, § 63)**: Two entries in the 1822 *Berichtigungen* (folio ``0083``) address this page: inserting :math:`\triangle` before ``DEF`` (line 9) and inserting *der* after *ist* in *so ist [der] Winkel AE'F'* (5th line from bottom, also inserted in ink by a 19th-century reader on the BSB copy). Mechanical typos ``Berührunpspunkte`` and ``Perpendiikel`` are documented in ``0063.notes.rst``.
* **Folio 0064 (p. 44, § 65)**: The 1822 print misprints :math:`\sin\alpha + \sin\beta + \sin\gamma = \frac{r\triangle}{R}` instead of :math:`\frac{\triangle}{rR}` (cf. § 62, p. 42). A 19th-century reader crossed out the numerator :math:`r` in ink and inserted :math:`r` before :math:`R` in the denominator. The English translation restores the exact formula :math:`\frac{\triangle}{rR}` while the diplomatic German track preserves the printed witness.
* **Folio 0065 (p. 45, § 66)**: Entry 10 of the 1822 *Berichtigungen* adds commas after each of :math:`\mathfrak{r}, \mathfrak{r}', \mathfrak{r}''` on line 6.
* **Folio 0067 (p. 47, § 69)**: The third displayed equation prints :math:`f''^2` (two primes) instead of :math:`f'''^2` (three primes) in :math:`d'''^2 + e'''^2 + f'''^2 = 4\mathfrak{r}'''(r' + r'' - r)`. Corrected cleanly in the English track and preserved verbatim in the German diplomatic witness.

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
   * - `0063 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0063.png>`__
     - 43
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0063.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0063.notes.rst>`__)
   * - `0064 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0064.png>`__
     - 44
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0064.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0064.notes.rst>`__)
   * - `0065 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0065.png>`__
     - 45
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0065.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0065.notes.rst>`__)
   * - `0066 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0066.png>`__
     - 46
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0066.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0066.notes.rst>`__)
   * - `0067 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0067.png>`__
     - 47
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0067.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0067.notes.rst>`__)
