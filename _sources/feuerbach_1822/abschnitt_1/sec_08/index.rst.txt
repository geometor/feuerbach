:layout: book
:canonical_id: §§ 8–11
:breadcrumb_title: §§ 8–11
:order: 4
:folios: 0025, 0026, 0027, 0028, 0029
:page: 5–9
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Proportional area laws for the four contact triangles DEF and D'E'F' via Feuerbach's side-negation symmetry, sum of squared contact-triangle sides, and triple vertex-to-center distance products 4r²R (§§ 8–11).
:card_image: ../sec_01/0085.g1.svg
:media_style: vector

.. _fb-en-s08:

§§ 8–11. Contact Triangles and Vertex-to-Center Products
========================================================

.. rubric:: First Section — Contact-Triangle Areas, Side-Square Sums & Half-Angle Products (pp. 5–9)

§ 8. Area Proportionality of the Four Contact Triangles
-------------------------------------------------------

If :math:`D`, :math:`E`, :math:`F` are the points of contact of the circle inscribed in triangle :math:`ABC` with its sides :math:`BC`, :math:`AC`, :math:`AB`, then:

.. math::

   \triangle DEF = \triangle - \triangle AEF - \triangle BDF - \triangle CDE.

Now, by a well-known property of the circle :just:`[III. 36] <euclid:iii.36>`, :math:`AE = AF = \frac{1}{2}(-a+b+c)`; therefore, if we denote by the letters :math:`\alpha`, :math:`\beta`, :math:`\gamma` in order the angles of triangle :math:`ABC` lying opposite the sides :math:`a`, :math:`b`, :math:`c`, we have :math:`\triangle AEF = \frac{1}{8}(-a+b+c)^2 \sin \alpha`, and because :math:`\sin \alpha = \frac{2\triangle}{bc}`, we also have:

.. math::

   \triangle AEF = \frac{(-a+b+c)^2\triangle}{4bc}; \quad \text{likewise } \triangle BDF = \frac{(a-b+c)^2\triangle}{4ac}, \quad \text{and } \triangle CDE = \frac{(a+b-c)^2\triangle}{4ab}.

If one substitutes these values into the expression for :math:`\triangle DEF`, then—since

.. math::

   4abc - a(-a+b+c)^2 - b(a-b+c)^2 - c(a+b-c)^2 = (-a+b+c)(a-b+c)(a+b-c),

there results:

.. math::

   \triangle DEF = \frac{r\triangle}{2R}.

Since the triangle :math:`D'E'F'` formed by the points of contact :math:`D'`, :math:`E'`, :math:`F'` of the externally touching circle situated in the plane of angle :math:`CAB` with the sides :math:`BC`, :math:`AC`, :math:`AB` of triangle :math:`ABC` is determined in altogether the same manner by the radius :math:`r' = \frac{2\triangle}{-a+b+c}` as the triangle :math:`DEF` just considered is determined by the radius :math:`r = \frac{2\triangle}{a+b+c}`, and one obtains the former radius from the latter by setting :math:`a` negative in the expression of the latter, one will readily see that the value of triangle :math:`D'E'F'` can immediately be deduced from that found for triangle :math:`DEF` by putting :math:`-a` in place of :math:`+a` in the latter. Thereupon :math:`r` becomes :math:`r'` and :math:`+R` becomes :math:`-R`, whereas :math:`\triangle` remains unchanged, and accordingly we obtain :math:`\triangle D'E'F' = -\frac{r'\triangle}{2R}`, where however the sign :math:`(-)` does not come into consideration, since here we inquire only after the absolute value of the triangle.

In the same way the expressions for the two remaining triangles formed by the points of contact of the circles of radii :math:`r''`, :math:`r'''` follow when, in the value of triangle :math:`DEF`, one puts :math:`-b` in place of :math:`+b` for the first and :math:`-c` in place of :math:`+c` for the other; so that in general, if :math:`\delta`, :math:`\delta'`, :math:`\delta''`, :math:`\delta'''` signify the areas of those triangles determined by the points of contact of the circles of radii :math:`r`, :math:`r'`, :math:`r''`, :math:`r'''`, one will obtain:

.. math::

   \frac{\delta}{r} = \frac{\delta'}{r'} = \frac{\delta''}{r''} = \frac{\delta'''}{r'''} = \frac{\triangle}{2R}.

And from this arises the theorem: in every triangle, the triangle determined by the points of contact of any circle touching its three sides stands to the given triangle as the radius of that very circle stands to the diameter of the circle circumscribed about the given triangle.

§ 9. Area Sum Identity of the Four Contact Triangles
----------------------------------------------------

If one adds together the values just found for the triangles :math:`\delta'`, :math:`\delta''`, :math:`\delta'''`, then—because in § 5 we found :math:`r' + r'' + r''' = r + 4R`—there results :math:`\delta' + \delta'' + \delta''' = \frac{r\triangle}{2R} + 2\triangle`, and since (§ 8) :math:`\delta = \frac{r\triangle}{2R}`:

.. math::

   \delta' + \delta'' + \delta''' = \delta + 2\triangle.

That is: if one joins the points of contact of each externally touching circle and likewise of the inscribed circle to one another by straight lines, there arise four triangles such that the areas of the first three taken together are equal to the area of the last together with twice the given triangle.

§ 10. Sum of Squares of the Sides of the Contact Triangles
----------------------------------------------------------

Since the straight line :math:`AS` bisects both :math:`EF` and the angle :math:`CAB`, we have :math:`\frac{1}{2}EF = r \cos \frac{1}{2}\alpha`; hence:

.. math::

   EF = 2r \cos \frac{1}{2}\alpha; \quad \text{likewise } DF = 2r \cos \frac{1}{2}\beta, \quad \text{and } DE = 2r \cos \frac{1}{2}\gamma.

If one raises these three expressions to the square, then :math:`\overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2 = 4r^2\bigl(\cos^2 \frac{1}{2}\alpha + \cos^2 \frac{1}{2}\beta + \cos^2 \frac{1}{2}\gamma\bigr)`, and if one expresses these cosines of the half-angles through the sides, then—because

.. math::

   a(-a+b+c) + b(a-b+c) + c(a+b-c) = (-a+b+c)(a-b+c) + (-a+b+c)(a+b-c) + (a-b+c)(a+b-c),

by a transformation stated in § 5:

.. math::

   \cos^2 \frac{1}{2}\alpha + \cos^2 \frac{1}{2}\beta + \cos^2 \frac{1}{2}\gamma = \frac{r + 4R}{2R};

and therefore by § 5:

.. math::

   \overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2 = \frac{2r^2(r' + r'' + r''')}{R},

or

.. math::

   \overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2 : 2r^2 = r' + r'' + r''' : R.

That is: in every triangle, the sum of the squares of the sides of the triangle formed by the points of contact of the inscribed circle stands to twice the square of the radius of this circle as the sum of the radii of the three externally touching circles stands to the radius of the circumscribed circle.

To obtain the value of :math:`\overline{D'F'}^2 + \overline{D'E'}^2 + \overline{E'F'}^2`, let one merely put :math:`-a` in place of :math:`+a` in the value of :math:`\overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2`, just as above (§ 8) in determining triangle :math:`D'E'F'` from triangle :math:`DEF`; thereupon :math:`r`, :math:`r'`, :math:`r''`, :math:`r'''`, :math:`R` transform in order into :math:`r'`, :math:`r`, :math:`-r'''`, :math:`-r''`, :math:`-R`, and thus :math:`\overline{D'E'}^2 + \overline{D'F'}^2 + \overline{E'F'}^2 = \frac{2r'^2(r'' + r''' - r)}{R}`.

In the same way the expressions for the squares of the sides of the two remaining triangles whose areas we denoted above by :math:`\delta''`, :math:`\delta'''` follow when, in the value of :math:`\overline{DE}^2 + \overline{DF}^2 + \overline{EF}^2`, one puts :math:`-b` in place of :math:`+b` for the first and :math:`-c` in place of :math:`+c` for the other; so that if the letters :math:`d'`, :math:`e'`, :math:`f'`; :math:`d''`, :math:`e''`, :math:`f''`; :math:`d'''`, :math:`e'''`, :math:`f'''` indicate the sides of the triangles :math:`\delta'`, :math:`\delta''`, :math:`\delta'''`, one will obtain:

.. math::

   d'^2 + e'^2 + f'^2 : 2r'^2 &= r'' + r''' - r : R \\
   d''^2 + e''^2 + f''^2 : 2r''^2 &= r' + r''' - r : R \\
   d'''^2 + e'''^2 + f'''^2 : 2r'''^2 &= r' + r'' - r : R.

That is: in every triangle, the sum of the squares of the sides of the triangle formed by the points of contact of any one of its externally touching circles stands to twice the square of the radius of this circle as the sum of the radii of the two remaining externally touching circles, less the radius of the inscribed circle, stands to the radius of the circumscribed circle.

We shall moreover return once again to the consideration of the sides of these triangles :math:`\delta`, :math:`\delta'`, :math:`\delta''`, :math:`\delta'''` in §§ 69 and 70.

§ 11. Triple Product of Vertex Distances to Each Tritangent Center
------------------------------------------------------------------

We have :math:`AS = \frac{r}{\sin \frac{1}{2}\alpha}`, :math:`BS = \frac{r}{\sin \frac{1}{2}\beta}`, :math:`CS = \frac{r}{\sin \frac{1}{2}\gamma}`; hence :math:`AS \cdot BS \cdot CS = \frac{r^3}{\sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma}`.

Now, however, when one represents the sines of these half-angles through the sides:

.. math::

   \sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma = \frac{(-a+b+c)(a-b+c)(a+b-c)}{8abc} = \frac{r}{4R};

consequently:

.. math::

   AS \cdot BS \cdot CS = 4r^2 R.

If one sets :math:`a`, :math:`b`, :math:`c` successively negative herein, one further obtains—disregarding the sign :math:`(-)` with which these results will appear, as without influence on the consideration of their absolute magnitude:

.. math::

   AS' \cdot BS' \cdot CS' &= 4r'^2 R \\
   AS'' \cdot BS'' \cdot CS'' &= 4r''^2 R \\
   AS''' \cdot BS''' \cdot CS''' &= 4r'''^2 R.

That is: the center of every circle touching the three sides of a triangle lies so that the right parallelepiped formed by its three distances from the vertices of the triangle is equal to the right parallelepiped whose base is the square of the diameter of this circle and whose altitude is the radius of the circumscribed circle.

.. toctree::
   :hidden:

   de
   summary
   notes
