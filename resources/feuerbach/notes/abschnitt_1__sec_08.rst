.. _fb-notes-s08:

§§ 8–11. Contact Triangles — Scholarly & Symbolic Notes
=======================================================

.. rubric:: 1822 Errata, Sign-Involution Method & Rational Benchmark Verification (pp. 5–9)

1. 1822 Witness Typography & Feuerbach's *Berichtigungen* (p. 63)
-----------------------------------------------------------------

Two entries in Feuerbach's p. 63 *Berichtigungen* (folio `0083`) pertain to §§ 8–11:

- **p. 5 (folio `0025`, § 8)**: *"S. 5 Z. 11 v. O. lies das Komma vor des nach Kreises"* (adjusting comma placement in the description of :math:`\triangle D'E'F'`).
- **p. 8 (folio `0028`, § 11)**: *"S. 8 Z. 9 v. U. st. hierinn l. hierin"* (normalizing doubled ``nn``).
- **Exponent Convention (§ 10, p. 7)**: Throughout 1822, Feuerbach sets :math:`\cos \frac{1}{2}\alpha^2` to mean :math:`(\cos \frac{1}{2}\alpha)^2 = \cos^2 \frac{1}{2}\alpha`, preserved diplomatically in the German track and written in standard modern LaTeX in the English track for clarity.

2. Algebraic Structure of Feuerbach's Side-Negation Rule
--------------------------------------------------------

Replacing :math:`a \mapsto -a` in Heron's factors permutes :math:`(a+b+c) \leftrightarrow (-a+b+c)` and sends :math:`(a-b+c) \mapsto -(a+b-c)`, :math:`(a+b-c) \mapsto -(a-b+c)`. Consequently the product :math:`16\triangle^2` is strictly invariant (so :math:`\triangle` keeps its positive branch), while :math:`R = \frac{abc}{4\triangle}` negates and :math:`(r, r', r'', r''') \mapsto (r', r, -r''', -r'')`. Every rational function of :math:`(a, b, c)` constructed from the incircle thus generates its three excircle counterparts mechanically—an algebraic duality that Feuerbach wields throughout Sections I, IV, and V.

3. Exact Rational Verification on (15, 13, 14)
----------------------------------------------

For :math:`(a, b, c) = (15, 13, 14)`, :math:`\triangle = 84`, :math:`R = \frac{65}{8}`, :math:`(r, r', r'', r''') = (4, 14, \frac{21}{2}, 12)`:

- **§ 8 (Contact Areas)**: :math:`\delta = \frac{1344}{65}`, :math:`\delta' = \frac{4704}{65}`, :math:`\delta'' = \frac{3528}{65}`, :math:`\delta''' = \frac{4032}{65}`; every ratio :math:`\delta^{(k)}/r^{(k)} = \frac{336}{65} = \frac{\triangle}{2R}`.
- **§ 9 (Area Sum)**: :math:`\delta' + \delta'' + \delta''' = \frac{12264}{65} = \frac{1344}{65} + 168 = \delta + 2\triangle`.
- **§ 10 (Incontact Side-Square Sum)**: :math:`\overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2 = \frac{2 \cdot 16 \cdot (73/2)}{65/8} = \frac{9344}{65}`.
- **§ 11 (Vertex-Distance Products)**: :math:`AS \cdot BS \cdot CS = 4(16)\bigl(\frac{65}{8}\bigr) = 520` and :math:`AS' \cdot BS' \cdot CS' = 4(196)\bigl(\frac{65}{8}\bigr) = 6370`.
