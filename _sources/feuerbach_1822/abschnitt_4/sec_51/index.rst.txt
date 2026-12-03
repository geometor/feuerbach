:layout: book
:canonical_id: § 51
:breadcrumb_title: § 51
:order: 3
:folios: 0054, 0055, 0056
:page: 34–36
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Derivation of the exact orthocenter–incenter distance formula OS² = 2r² − 2ρR via orthic inradius ρ, followed by Feuerbach's 1822 excenter extension OS^(k)² = 2r^(k)² + 2ρR and remark on obtuse triangles (§ 51).
:card_image: 0087.g1.svg
:media_style: vector

.. _fb-en-s51:

§ 51. Distances from the Orthocenter O to the Four Tritangent Centers S, S', S'', S'''
======================================================================================

.. rubric:: *§. 51. Abstände des Höhenschnittpunkts O von den vier Berührungskreismittelpunkten* — :person:`Karl Wilhelm Feuerbach <feuerbach>` (1822, pp. 34–36, *Tab. II, Fig. 7*)

.. picture:: 0087.g1.svg
   :alt: Tab. II, Fig. 7 — Triangle ABC with altitudes AM, BN, CP concurring at orthocenter O, incircle (S) with perpendicular SF, joining segment OS, and excircles (S'), (S''), (S''').
   :caption: *Tab. II, Fig. 7.* — Triangle :g:`ABC <0087.g1:< A B C >>` with altitudes :g:`AM <0087.g1:/ A M />`, :g:`BN <0087.g1:/ B N />`, :g:`CP <0087.g1:/ C P />` intersecting at :g:`O <0087.g1:O>`, incircle :g:`(S) <0087.g1:( S F )>` with perpendicular :g:`SF <0087.g1:/ S F />` onto :g:`AB <0087.g1:/ A B />`, joining segment :g:`OS <0087.g1:/ O S />`, and externally touching circles :g:`(S') <0087.g1:( S' )>`, :g:`(S'') <0087.g1:( S'' )>`, :g:`(S''') <0087.g1:( S''' )>`.

If :g:`O <0087.g1:O>` is as hitherto the intersection point of the perpendiculars :g:`AM <0087.g1:/ A M />`, :g:`BN <0087.g1:/ B N />`, :g:`CP <0087.g1:/ C P />` of the triangle :g:`ABC <0087.g1:< A B C >>`, and one draws :g:`OS <0087.g1:/ O S />`, then :just:`[I. 47] <euclid:i.47>`:

.. math::

   \overline{OS}^2 = (AF - AP)^2 + (OP - SF)^2.

Now, however, :math:`AF = \frac{1}{2}(-a + b + c)` and :math:`AP = \frac{-a^2 + b^2 + c^2}{2c}`, consequently:

.. math::

   AF - AP = \frac{(a - b + c)(a + b - c) - c(a + b - c)}{2c};

furthermore, because (§ 35) :math:`OP = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)}{8c\Delta}`, and (§ 2) :math:`SF = \frac{2\Delta}{a + b + c}`, one has:

.. math::

   OP - SF = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2) - c(-a + b + c)(a - b + c)(a + b - c)}{8c\Delta}.

If one now substitutes into the expression for :math:`\overline{OS}^2`, one will finally be able to bring it into this form:

.. math::

   \overline{OS}^2 = \frac{(-a + b + c)^2 (a - b + c)^2 (a + b - c)^2 - (-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{32\Delta^2},

whence, upon introducing the circle radii :math:`r, \rho, R`, there results:

.. math::

   \overline{OS}^2 = 2r^2 - 2\rho R

That is: *In every acute-angled triangle, the square of the distance of the intersection point of its perpendiculars from the center of the inscribed circle is equal to twice the square of the radius of this circle, less the rectangle contained by the diameter of the circumscribed circle and the radius of that circle which is inscribed in the triangle determined by the feet of those perpendiculars.*

If one sets :math:`a, b, c` successively negative in this expression, one obtains for the distances of the point :g:`O <0087.g1:O>` from the centers :g:`S' <0087.g1:S'>`, :g:`S'' <0087.g1:S''>`, :g:`S''' <0087.g1:S'''>` these expressions:\ [#fn_en_s51_1]_

.. math::

   \overline{OS'}^2 &= 2r'^2 + 2\rho R \\
   \overline{OS''}^2 &= 2r''^2 + 2\rho R \\
   \overline{OS'''}^2 &= 2r'''^2 + 2\rho R

That is: *In every acute-angled triangle, the square of the distance of the intersection point of its perpendiculars from the center of any externally touching circle is equal to twice the square of the radius of this circle, together with the rectangle contained by the diameter of the circumscribed circle and the radius of that circle which is inscribed in the triangle determined by the feet of those perpendiculars.*

There will be no difficulty in transforming and expressing these theorems, as well as the following ones, for the obtuse-angled triangle, if one merely recalls the nature of the radius :math:`\rho` described in § 24.

----

.. rubric:: Footnotes

.. [#fn_en_s51_1] Historical sign-substitution slip in the 1822 first edition: because both :math:`R` and :math:`\rho` reverse sign under :math:`a \mapsto -a`, their product :math:`\rho R` is invariant, so the exact excenter identities are :math:`\overline{OS^{(k)}}^2 = 2r^{(k)2} - 2\rho R` (with ``-`` rather than ``+``). Feuerbach's proof of his Nine-Point Circle Tangency Theorem in **§ 57** bypasses these three excenter equations completely and remains 100% exact; see the **Notes** track.

.. toctree::
   :hidden:

   de
   summary
   notes
