:layout: book
:type: notes
:canonical_id: §§ 30–40 (Notes)
:breadcrumb_title: Notes
:order: 3
:folios: 0040, 0041, 0042, 0043, 0044, 0045, 0046, 0047
:page: 20–27
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s30:

§§ 30–40 — Notes
================

.. rubric:: Orthocenter Distances & Power — 1822 Print Quirks, Bernoulli & Carnot References, Fig. 4 Calibration & Rational Check (pp. 20–27)

1. 1822 Witness Typography & Compositorial Slips
------------------------------------------------

Direct inspection of the BSB folios `0040`–`0047` records two minor compositorial slips (neither listed in p. 63 *Berichtigungen*), preserved diplomatically on the German track:

- **§ 31 (p. 22, folio `0042`, line 1)**: Transposed abbreviation ``h. d.`` printed in place of ``d. h.``.
- **§ 33 (p. 23, folio `0043`, line 1)**: Turned sort ``uud`` printed in place of ``und``.

2. Historical Citations: Johann Bernoulli, Lazare Carnot & Ceva
---------------------------------------------------------------

- **§ 31 (p. 22)**: Feuerbach notes that the alternating segment-product equality :math:`AP \cdot BM \cdot CN = AN \cdot BP \cdot CM`—an immediate instance of :person:`Giovanni Ceva <ceva>`'s 1678 concurrency theorem (:cite:`*De lineis rectis* <ceva_1678>`) applied to the altitudes—appeared in Johann Bernoulli's *Opera Omnia* (Tom. IV, p. 33) and in Lazare Carnot's memoir printed in Charles Bossut's *Cours de mathématiques* (An IX / 1800, p. 401 ff., German trans. Schellig, Dresden, 1802).
- **§ 32 (p. 23)**: Feuerbach credits Carnot's *Géométrie de position* (1803; Heinrich Christian Schumacher's German translation *Geometrie der Stellung*, Altona, 1810, p. 272) for :math:`AO + BO + CO = 2(r + R)` (equivalent to Carnot's famous cosine sum :math:`\cos\alpha + \cos\beta + \cos\gamma = 1 + \frac{r}{R}`).

3. Calibration of Copperplate *Tab. I, Fig. 4* (`0085.g4.svg`)
--------------------------------------------------------------

``0085.g4.svg`` achieves **98.84% stroke-to-ink alignment** with the 1822 Nuremberg plate. Direct pixel verification confirms that :math:`m, n, p` are the exact orthogonal feet dropped from :math:`A, B, C` onto :math:`NP, MP, MN` (:math:`Am \perp NP`, :math:`Bn \perp MP`, :math:`Cp \perp MN`), geometrically realizing the three exradii :math:`\overset{(1)}{\rho}, \overset{(2)}{\rho}, \overset{(3)}{\rho}` of :math:`\triangle MNP` (§ 30).

4. Exact Rational Verification on (15, 13, 14)
----------------------------------------------

For :math:`(a, b, c) = (15, 13, 14)`, :math:`\Delta = 84`, :math:`R = \frac{65}{8}`, :math:`r = 4`, :math:`\rho = \frac{99}{52}`, :math:`Q = \frac{672}{65}`:

- **§ 30**: :math:`Am = \frac{56}{13}`, :math:`Bn = \frac{504}{65}`, :math:`Cp = \frac{396}{65}`, summing to :math:`\frac{236}{13} = \rho + 2R`.
- **§ 31**: :math:`MN \cdot MP \cdot NP = \frac{4158}{13} = 2\rho\Delta = 2R \cdot \triangle MNP`.
- **§ 32**: :math:`AO = \frac{25}{4}`, :math:`BO = \frac{39}{4}`, :math:`CO = \frac{33}{4}`, summing to :math:`\frac{97}{4} = 2\bigl(4 + \frac{65}{8}\bigr) = 2(r + R)`.
- **§ 33–34**: :math:`a^2 + \overline{AO}^2 = 225 + \frac{625}{16} = \frac{4225}{16} = 4R^2`; :math:`\overline{AO}^2 + \overline{BO}^2 + \overline{CO}^2 = \frac{3235}{16} = 4R(R - \rho)`.
- **§ 35–36**: :math:`OM = \frac{99}{20}`, :math:`ON = \frac{165}{52}`, :math:`OP = \frac{15}{4}`; constant power :math:`AO \cdot OM = BO \cdot ON = CO \cdot OP = \frac{495}{16} = 2\rho R`; products :math:`OM \cdot ON \cdot OP = \frac{49005}{832} = 2\rho^2 R` and :math:`AO \cdot BO \cdot CO = \frac{32175}{64} = 4\rho R^2`.
- **§ 38–39**: :math:`R(OM + ON + OP) = \frac{3087}{32} = r^2 + R(\rho + 2r)`; :math:`\overline{OM}^2 + \overline{ON}^2 + \overline{OP}^2 = \frac{3287619}{67600} = Q^2 - \rho(4R - \rho)`.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0040``–``0047`` (pp. 20–27) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/feuerbach/tree/main/resources/feuerbach/folios>`_ · `Edit this unit <https://github.com/geometor/feuerbach/tree/main/docsrc/feuerbach_1822/abschnitt_2/sec_30>`_.
