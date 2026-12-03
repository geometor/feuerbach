:layout: book
:canonical_id: §§ 52–53
:breadcrumb_title: §§ 52–53
:order: 4
:folios: 0056, 0057
:page: 36–37
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Sum of squared distances from the orthocenter O to the four tritangent centers (§ 52) and exact derivation of the circumcenter–orthocenter quadrance KO² = R² − 4ρR (§ 53).
:card_image: 0087.g1.svg
:media_style: vector

.. _fb-en-s52:

§§ 52–53. Sum of Orthocenter–Tritangent Quadrances and the Distance KO
======================================================================

.. rubric:: *§§. 52–53. Abstandsquadratsumme des Höhenschnittpunkts O und Abstand KO* — :person:`Karl Wilhelm Feuerbach <feuerbach>` (1822, pp. 36–37, *Tab. II, Fig. 7*)

.. picture:: 0087.g1.svg
   :alt: Tab. II, Fig. 7 — Triangle ABC with altitudes AM, BN, CP meeting at orthocenter O, circumcenter K with perpendicular Kc onto AB, and the Euler-line segment KO.
   :caption: *Tab. II, Fig. 7.* — Triangle :g:`ABC <0087.g1:< A B C >>` with altitudes :g:`AM <0087.g1:/ A M />`, :g:`BN <0087.g1:/ B N />`, :g:`CP <0087.g1:/ C P />` concurring at :g:`O <0087.g1:O>`, circumcenter :g:`K <0087.g1:K>` with perpendicular :g:`Kc <0087.g1:/ K c />` onto :g:`AB <0087.g1:/ A B />`, and joining segment :g:`KO <0087.g1:/ O K />`.

§ 52.
-----

If one adds the values found for the squares of :math:`OS, OS', OS'', OS'''`, then because (§ 28) :math:`r^2 + r'^2 + r''^2 + r'''^2 = 4R(2R - \rho)`, there comes:\ [#fn_en_s52_1]_

.. math::

   \overline{OS}^2 + \overline{OS'}^2 + \overline{OS''}^2 + \overline{OS'''}^2 = 4R(4R - \rho)

That is: *In every acute-angled triangle, the intersection point of its perpendiculars lies in such a way that the sum of the squares of its distances from the centers of the four touching circles is equal to the rectangle contained by twice the diameter of the circumscribed circle and the excess of this double diameter over the radius of that circle which is inscribed in the triangle determined by the feet of those perpendiculars.*

.. _fb-en-s53:

§ 53.
-----

If one joins the points :g:`K <0087.g1:K>`, :g:`O <0087.g1:O>` by a straight line :g:`KO <0087.g1:/ O K />`, then its square is :just:`[I. 47] <euclid:i.47>`:

.. math::

   \overline{KO}^2 = (Ac - AP)^2 + (OP - Kc)^2.

Now, however:

.. math::

   Ac - AP = \frac{a^2 - b^2}{2c},

and (§§ 35, 45)

.. math::

   OP - Kc = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2) - c^2(a^2 + b^2 - c^2)}{8c\Delta}.

If one accordingly substitutes these values into the expression for :math:`\overline{KO}^2`, then after due manipulation it will pass into this form:

.. math::

   \overline{KO}^2 = \frac{a^2 b^2 c^2 - (-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{16\Delta^2},

whence one obtains:

.. math::

   \overline{KO}^2 = R^2 - 4\rho R

That is: *In every acute-angled triangle, the square of the distance of the intersection point of its perpendiculars from the center of the circumscribed circle is equal to the square of the radius of this circle, less twice the rectangle contained by this very radius and the diameter of that circle which is inscribed in the triangle determined by the feet of those perpendiculars.*

----

.. rubric:: Footnotes

.. [#fn_en_s52_1] Propagated from the 1822 excenter sign slip of **§ 51**: summing the printed expressions :math:`(2r^2 - 2\rho R) + \sum_{k=1}^{3}(2r^{(k)2} + 2\rho R)` yields :math:`8R(2R - \rho) + 4\rho R = 4R(4R - \rho)`, whereas summing the exact expressions :math:`2r_i^2 - 2\rho R` yields :math:`8R(2R - \rho) - 8\rho R = 16R(R - \rho)`. Section **§ 53** below is completely independent of § 52 and 100% exact; see the **Notes** track.

.. toctree::
   :hidden:

   de
   summary
   notes
