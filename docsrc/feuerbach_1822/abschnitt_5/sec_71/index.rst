:layout: book
:canonical_id: §§ 71–90
:breadcrumb_title: §§ 71–90
:order: 3
:folios: 0068, 0069, 0070, 0071, 0072, 0073, 0074, 0075, 0076, 0077
:page: 48–57
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Corner-subtriangle inradii, symmetric distance and circumradius identities, congruence and reciprocal center-swapping of triangles O'O''O''' and DEF, shared nine-point center, and orthocenter triangle M'N'P' (§§ 71–90, pp. 48–57).
:card_image: 0089.g5.svg
:media_style: vector

.. _fb-en-s71:

§§ 71–90: Corner Incircles, Triangle O'O''O''' & Reciprocal Center Duality with DEF
===================================================================================

.. rubric:: Karl Wilhelm Feuerbach — *Fifth Section* (1822, pp. 48–57, Tab. III, Fig. 11–13)

.. _fb-en-sec71:

§ 71. Sum of Orthocenter Distances to the Sides via the Fraktur Radius
----------------------------------------------------------------------

From § 58 it follows at once that :math:`OM + ON + OP = \rho + 2r + \frac{r^2}{R}`, and therefore, because (§ 66) :math:`\mathfrak{r} = \frac{r^2}{2R}` (*Fig. 8, 9*):

.. math::

   OM + ON + OP = \rho + 2(r + \mathfrak{r}),

that is:

.. enunciation::

   The sum of the three distances :g:`OM <0089.g4:/ O M />`, :g:`ON <0089.g4:/ O N />`, :g:`OP <0089.g4:/ O P />` of the point of intersection :g:`O <0089.g4:O>` of the perpendiculars in triangle :g:`ABC <0089.g4:< A B C >>` from its sides is equal to the radius of the circle inscribed in triangle :g:`MNP <0089.g4:< M N P >>`, together with the diameters of the circles inscribed in triangles :g:`mnp <0089.g6:< m n p >>` and :g:`ABC <0089.g4:< A B C >>`.

If triangle :g:`ABC <0089.g4:< A B C >>` is obtuse-angled—for example, at :g:`A <0089.g4:A>`—then :math:`OM - ON - OP = 2(r + \mathfrak{r}) - \overset{(1)}{\rho}`.

.. _fb-en-sec72:

§ 72. Inradii of the Three Corner Subtriangles *ANP*, *BMP*, *CMN*
------------------------------------------------------------------

.. picture:: 0089.g4.svg
   :alt: Tab. III, Fig. 11 — Triangle ABC, altitudes AM, BN, CP meeting at O, and corner incircles centered at O', O'', O''' of triangles ANP, BMP, CMN
   :caption: **Tab. III, Fig. 11 (§§ 72–84):** Triangle :g:`ABC <0089.g4:< A B C >>` with altitudes :g:`AM <0089.g4:/ A M />`, :g:`BN <0089.g4:/ B N />`, :g:`CP <0089.g4:/ C P />` concurrent at :g:`O <0089.g4:O>`, :term:`orthic triangle <orthic-triangle>` :g:`MNP <0089.g4:< M N P >>`, corner subtriangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>`, and their inscribed circles :g:`(O') <0089.g4:( O1 )>`, :g:`(O'') <0089.g4:( O2 )>`, :g:`(O''') <0089.g4:( O3 )>` with perpendiculars :g:`p' <0089.g4:/ O1 f1 />`, :g:`p'' <0089.g4:/ O2 f2 />`, :g:`p''' <0089.g4:/ O3 f3 />` onto the opposite sides.

If, as hitherto, :g:`M <0089.g4:M>`, :g:`N <0089.g4:N>`, :g:`P <0089.g4:P>` represent the feet of the perpendiculars in triangle :g:`ABC <0089.g4:< A B C >>` (*Fig. 11*), and one inscribes circles in the triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>`, whose radii we shall denote in order by the letters :math:`\rho', \rho'', \rho'''`, then :math:`\rho' = \frac{2\triangle ANP}{AN + AP + NP}`; consequently, because (§ 23) :math:`\triangle ANP = \triangle \cos^2\alpha` and (§ 19) :math:`AN + AP + NP = (a + b + c)\cos\alpha`:

.. math::

   \rho' = r\cos\alpha; \qquad \text{likewise } \rho'' = r\cos\beta, \qquad \text{and } \rho''' = r\cos\gamma.

Taking these values together, because (§ 32) :math:`\cos\alpha + \cos\beta + \cos\gamma = \frac{r + R}{R}` and (§ 66) :math:`r^2 = 2\mathfrak{r}R`, there arises:

.. math::

   \rho' + \rho'' + \rho''' = r + 2\mathfrak{r},

that is:

.. enunciation::

   The sum of the radii of the circles :g:`(O') <0089.g4:( O1 )>`, :g:`(O'') <0089.g4:( O2 )>`, :g:`(O''') <0089.g4:( O3 )>` inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>` is equal to the radius of the circle inscribed in triangle :g:`ABC <0089.g4:< A B C >>`, together with the diameter of the circle inscribed in triangle :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*).

When triangle :g:`ABC <0089.g4:< A B C >>` is obtuse-angled—for example, at :g:`A <0089.g4:A>`—we have :math:`\rho'' + \rho''' - \rho' = r + 2\mathfrak{r}`.

.. _fb-en-sec73:

§ 73. Five-Inradius Sum Formula for the Orthocenter Distances
-------------------------------------------------------------

If one substitutes the value :math:`r + 2\mathfrak{r} = \rho' + \rho'' + \rho'''` into the relation found in § 71, there also follows:

.. math::

   OM + ON + OP = r + \rho + \rho' + \rho'' + \rho''',

that is:

.. enunciation::

   The sum of the three distances :g:`OM <0089.g4:/ O M />`, :g:`ON <0089.g4:/ O N />`, :g:`OP <0089.g4:/ O P />` of the point of intersection :g:`O <0089.g4:O>` of the perpendiculars in triangle :g:`ABC <0089.g4:< A B C >>` from its sides is equal to the sum of the radii of the circles inscribed in the five triangles :g:`ABC <0089.g4:< A B C >>`, :g:`MNP <0089.g4:< M N P >>`, :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, and :g:`CMN <0089.g4:< C M N >>`.

For a triangle :g:`ABC <0089.g4:< A B C >>` obtuse-angled at :g:`A <0089.g4:A>`, we have :math:`OM - ON - OP = r - \overset{(1)}{\rho} - \rho' + \rho'' + \rho'''`.

.. _fb-en-sec74:

§ 74. Sum of Squares of the Corner Inradii
------------------------------------------

If one squares the values of :math:`\rho', \rho'', \rho'''` and adds them, then because (§§ 23, 24) :math:`\cos^2\alpha + \cos^2\beta + \cos^2\gamma = \frac{R - \rho}{R}`, there arises:

.. math::

   \rho'^2 + \rho''^2 + \rho'''^2 = 2\mathfrak{r}(R - \rho),

that is:

.. enunciation::

   The sum of the squares of the radii of the circles inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>` is equal to the rectangle of the diameter of the circle inscribed in triangle :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*) by the difference of the radii of the circle circumscribed about triangle :g:`ABC <0089.g4:< A B C >>` and the circle inscribed in triangle :g:`MNP <0089.g4:< M N P >>`.

.. _fb-en-sec75:

§ 75. Sum of Pairwise Products of the Corner Inradii
----------------------------------------------------

Because :math:`2(\rho'\rho'' + \rho'\rho''' + \rho''\rho''') = (\rho' + \rho'' + \rho''')^2 - \rho'^2 - \rho''^2 - \rho'''^2`, it follows from §§ 72 and 74 that:

.. math::

   \rho'\rho'' + \rho'\rho''' + \rho''\rho''' = 2\mathfrak{r}^2 + \mathfrak{r}(\rho + 2r),

that is:

.. enunciation::

   The sum of the three rectangles of each pair of radii of the circles inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>` is equal to double the square of the radius of the circle inscribed in triangle :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*), together with the rectangle of this radius by the radius of the circle inscribed in triangle :g:`MNP <0089.g4:< M N P >>` plus the diameter of the circle inscribed in triangle :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec76:

§ 76. Product of the Three Corner Inradii
-----------------------------------------

If one multiplies the values of :math:`\rho', \rho'', \rho'''` together, then because :math:`\cos\alpha \cos\beta \cos\gamma = \frac{\rho}{2R}`, there arises:

.. math::

   \rho'\rho''\rho''' = \mathfrak{r}\rho r,

that is:

.. enunciation::

   The right parallelepiped formed by the radii of the circles inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>` is equal to the right parallelepiped formed by the radii of the circles inscribed in triangles :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*), :g:`MNP <0089.g4:< M N P >>`, and :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec77:

§ 77. Area Ratio of the Corner-Inradius Triangle to the Upper-Altitude Triangle
-------------------------------------------------------------------------------

If one denotes by :math:`\triangle'` the area of the triangle determined by the radii :math:`\rho', \rho'', \rho'''`, and by :math:`\triangle''` the area of the triangle formed by the straight lines :g:`AO <0089.g4:/ A O />`, :g:`BO <0089.g4:/ B O />`, :g:`CO <0089.g4:/ C O />`, and further denotes by :math:`P` the product :math:`(\cos\alpha + \cos\beta + \cos\gamma)(-\cos\alpha + \cos\beta + \cos\gamma)(\cos\alpha - \cos\beta + \cos\gamma)(\cos\alpha + \cos\beta - \cos\gamma)`, then :math:`\triangle' = \frac{1}{4}r^2\sqrt{P}` and :math:`\triangle'' = R^2\sqrt{P}`; consequently, because :math:`r^2 = 2\mathfrak{r}R`:

.. math::

   \triangle' : \triangle'' = \mathfrak{r} : 2R,

that is:

.. enunciation::

   The area of the triangle formed by the radii of the circles inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>` is to the area of the triangle formed by the straight lines :g:`AO <0089.g4:/ A O />`, :g:`BO <0089.g4:/ B O />`, :g:`CO <0089.g4:/ C O />` as the radius of the circle inscribed in triangle :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*) is to the diameter of the circle circumscribed about triangle :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec78:

§ 78. Product of Vertex Distances to the Corner Incenters *O'*, *O''*, *O'''*
-----------------------------------------------------------------------------

If :g:`O' <0089.g4:O1>`, :g:`O'' <0089.g4:O2>`, :g:`O''' <0089.g4:O3>` are the centers of the circles inscribed in triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>`, and one draws the straight lines :g:`AO' <0089.g4:/ A O1 />`, :g:`BO'' <0089.g4:/ B O2 />`, :g:`CO''' <0089.g4:/ C O3 />`, then:

.. math::

   AO' = \frac{\rho'}{\sin\frac{1}{2}\alpha}, \qquad BO'' = \frac{\rho''}{\sin\frac{1}{2}\beta}, \qquad CO''' = \frac{\rho'''}{\sin\frac{1}{2}\gamma},

consequently :math:`AO' \cdot BO'' \cdot CO''' = \frac{\rho'\rho''\rho'''}{\sin\frac{1}{2}\alpha \sin\frac{1}{2}\beta \sin\frac{1}{2}\gamma}`. Now, however, (§ 76) :math:`\rho'\rho''\rho''' = \mathfrak{r}\rho r` and :math:`\sin\frac{1}{2}\alpha \sin\frac{1}{2}\beta \sin\frac{1}{2}\gamma = \frac{r}{4R}`, consequently:

.. math::

   AO' \cdot BO'' \cdot CO''' = 4\mathfrak{r}\rho R = 2\rho r^2,

that is:

.. enunciation::

   The right parallelepiped formed by the distances :g:`AO' <0089.g4:/ A O1 />`, :g:`BO'' <0089.g4:/ B O2 />`, :g:`CO''' <0089.g4:/ C O3 />` is equal to the right parallelepiped whose base is the square of the radius of the circle inscribed in triangle :g:`ABC <0089.g4:< A B C >>` and whose altitude is the diameter of the circle inscribed in triangle :g:`MNP <0089.g4:< M N P >>`.

Moreover, just as in § 31, one will be able to assemble from the remaining six distances :g:`NO' <0089.g4:/ N O1 />`, :g:`PO' <0089.g4:/ P O1 />`, :g:`MO'' <0089.g4:/ M O2 />`, :g:`PO'' <0089.g4:/ P O2 />`, :g:`MO''' <0089.g4:/ M O3 />`, :g:`NO''' <0089.g4:/ N O3 />` two further products of equal magnitude, which also follows easily from the similarity of the triangles :g:`ANP <0089.g4:< A N P >>`, :g:`BMP <0089.g4:< B M P >>`, :g:`CMN <0089.g4:< C M N >>`. This remark is also to be applied to the following section.

.. _fb-en-sec79:

§ 79. Product of the Circumradii of Triangles *NPO'*, *MPO''*, *MNO'''*
-----------------------------------------------------------------------

Denote the radii of the circles circumscribed about triangles :math:`NPO'`, :math:`MPO''`, :math:`MNO'''` by :math:`\mathfrak{R}', \mathfrak{R}'', \mathfrak{R}'''`; then :math:`\mathfrak{R}' = \frac{NP \cdot NO' \cdot PO'}{4\triangle NPO'}`. However, :math:`NP = a\cos\alpha`, :math:`NO' = \frac{\rho'}{\sin\frac{1}{2}\beta}`, :math:`PO' = \frac{\rho'}{\sin\frac{1}{2}\gamma}`, and :math:`\triangle NPO' = \frac{1}{2}a\rho'\cos\alpha`, consequently:

.. math::

   \mathfrak{R}' = \frac{\rho'}{2\sin\frac{1}{2}\beta \sin\frac{1}{2}\gamma}; \qquad
   \text{likewise } \mathfrak{R}'' = \frac{\rho''}{2\sin\frac{1}{2}\alpha \sin\frac{1}{2}\gamma}, \qquad
   \text{and } \mathfrak{R}''' = \frac{\rho'''}{2\sin\frac{1}{2}\alpha \sin\frac{1}{2}\beta}.

Multiplying these three values together, because (§ 76) :math:`\rho'\rho''\rho''' = \mathfrak{r}\rho r`, :math:`\sin\frac{1}{2}\alpha \sin\frac{1}{2}\beta \sin\frac{1}{2}\gamma = \frac{r}{4R}`, and :math:`r^2 = 2\mathfrak{r}R` (§ 66), there arises:

.. math::

   \mathfrak{R}'\mathfrak{R}''\mathfrak{R}''' = \rho r R,

that is:

.. enunciation::

   The right parallelepiped formed by the radii of the circles circumscribed about triangles :math:`NPO'`, :math:`MPO''`, :math:`MNO'''` is equal to the right parallelepiped formed by the radii of the circles inscribed in triangle :g:`MNP <0089.g4:< M N P >>` and inscribed in and circumscribed about triangle :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec80:

§ 80. Perpendiculars from the Corner Incenters *O'*, *O''*, *O'''* to the Opposite Sides
----------------------------------------------------------------------------------------

From each of the centers :g:`O' <0089.g4:O1>`, :g:`O'' <0089.g4:O2>`, :g:`O''' <0089.g4:O3>` drop a perpendicular upon that side of triangle :g:`ABC <0089.g4:< A B C >>` which the corresponding circle does not touch, and denote these three perpendiculars in order by :g:`p' <0089.g4:/ O1 f1 />`, :g:`p'' <0089.g4:/ O2 f2 />`, :g:`p''' <0089.g4:/ O3 f3 />`; then evidently:

.. math::

   \begin{aligned}
   ap' + (b + c)\rho' &= 2\triangle, \\
   bp'' + (a + c)\rho'' &= 2\triangle, \\
   cp''' + (a + b)\rho''' &= 2\triangle.
   \end{aligned}

Now, however, when one expresses the values of the radii :math:`\rho', \rho'', \rho'''` (§ 72) through the sides of triangle :g:`ABC <0089.g4:< A B C >>`:

.. math::

   \rho' = \frac{(-a^2 + b^2 + c^2)\triangle}{bc(a + b + c)}, \qquad
   \rho'' = \frac{(a^2 - b^2 + c^2)\triangle}{ac(a + b + c)}, \qquad
   \rho''' = \frac{(a^2 + b^2 - c^2)\triangle}{ab(a + b + c)}.

Substituting these values into the expressions above, one obtains after suitable transformation:

.. math::

   p' = \frac{b(a^2 - b^2 + c^2) + c(a^2 + b^2 - c^2) + 2abc}{abc(a + b + c)}\triangle,

and, reintroducing the radii :math:`\rho'', \rho''', r`:

.. math::

   \begin{aligned}
   p' &= \rho'' + \rho''' + r, \\
   \text{likewise}\qquad p'' &= \rho' + \rho''' + r, \\
   \text{and}\qquad p''' &= \rho' + \rho'' + r,
   \end{aligned}

that is:

.. enunciation::

   Each of the perpendiculars :g:`p' <0089.g4:/ O1 f1 />`, :g:`p'' <0089.g4:/ O2 f2 />`, :g:`p''' <0089.g4:/ O3 f3 />` dropped from the centers :g:`O' <0089.g4:O1>`, :g:`O'' <0089.g4:O2>`, :g:`O''' <0089.g4:O3>` upon that side of triangle :g:`ABC <0089.g4:< A B C >>` which the corresponding circle does not touch is equal to the sum of the radius of the circle inscribed in triangle :g:`ABC <0089.g4:< A B C >>` and the radii of those circles belonging to the other two centers.

.. _fb-en-sec81:

§ 81. Constant Sum of Each Opposite Perpendicular and Its Own Corner Inradius
-----------------------------------------------------------------------------

If in each of the equations just found one adds to both sides the missing radius among :math:`\rho', \rho'', \rho'''`, then by § 72 one obtains immediately:

.. math::

   p' + \rho' = p'' + \rho'' = p''' + \rho''' = r + \rho' + \rho'' + \rho''' = 2(r + \mathfrak{r}),

that is:

.. enunciation::

   The perpendiculars :g:`p' <0089.g4:/ O1 f1 />`, :g:`p'' <0089.g4:/ O2 f2 />`, :g:`p''' <0089.g4:/ O3 f3 />` described in § 80 all become equal to one another when to each one adds the radius of that circle from whose center it was dropped; and indeed equal to the sum of the diameters of the circles inscribed in triangles :g:`mnp <0089.g6:< m n p >>` (*Fig. 9*) and :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec82:

§ 82. Distances of Orthocenter *J* of Contact Triangle *DEF* to the Sides of *ABC*
----------------------------------------------------------------------------------

If from the point of intersection :g:`J <0089.g6:J>` of the perpendiculars in triangle :g:`DEF <0089.g6:< D E F >>` (*Fig. 9*) one drops perpendiculars upon the sides :g:`BC <0089.g6:/ B C />`, :g:`AC <0089.g6:/ C A />`, :g:`AB <0089.g6:/ A B />` of triangle :g:`ABC <0089.g6:< A B C >>`, and denotes these three perpendiculars in order by :math:`\pi', \pi'', \pi'''`, then :math:`\pi' = DJ \sin JDC`. However, (§ 32) :math:`DJ = 2r\sin\frac{1}{2}\alpha` and the angle :math:`JDC = EDC + EDJ = 90^\circ + \frac{1}{2}(\beta - \gamma)`, consequently :math:`\pi' = 2r\sin\frac{1}{2}\alpha \cos\frac{1}{2}(\beta - \gamma)`. Now, :math:`\sin\frac{1}{2}\alpha = \cos\frac{1}{2}(\beta + \gamma)` and :math:`2\cos\frac{1}{2}(\beta + \gamma)\cos\frac{1}{2}(\beta - \gamma) = \cos\beta + \cos\gamma`, so one obtains :math:`\pi' = r(\cos\beta + \cos\gamma)`, and by § 72:

.. math::

   \begin{aligned}
   \pi' &= \rho'' + \rho''', \\
   \text{likewise}\qquad \pi'' &= \rho' + \rho''', \\
   \text{and}\qquad \pi''' &= \rho' + \rho'',
   \end{aligned}

that is:

.. enunciation::

   The distance of point :g:`J <0089.g6:J>` from any side of triangle :g:`ABC <0089.g6:< A B C >>` is equal to the sum of the radii of those two of the circles hitherto considered about :g:`O' <0089.g4:O1>`, :g:`O'' <0089.g4:O2>`, :g:`O''' <0089.g4:O3>` (*Fig. 11*) which touch that very side.

.. _fb-en-sec83:

§ 83. Constant Sum of Each Distance of *J* and Its Complementary Corner Inradius
--------------------------------------------------------------------------------

If in each of the equations just found one adds to both sides the missing radius among :math:`\rho', \rho'', \rho'''`, then by § 72 one obtains immediately:

.. math::

   \pi' + \rho' = \pi'' + \rho'' = \pi''' + \rho''' = \rho' + \rho'' + \rho''' = r + 2\mathfrak{r},

that is:

.. enunciation::

   The distances of point :g:`J <0089.g6:J>` from the sides of triangle :g:`ABC <0089.g6:< A B C >>` all become equal to one another when to each one adds the radius of that one of the circles about :g:`O' <0089.g4:O1>`, :g:`O'' <0089.g4:O2>`, :g:`O''' <0089.g4:O3>` (*Fig. 11*) which does not touch the corresponding side; and indeed equal to the radius of the circle inscribed in triangle :g:`ABC <0089.g6:< A B C >>`, together with the diameter of the circle inscribed in triangle :g:`mnp <0089.g6:< m n p >>`.

.. _fb-en-sec84:

§ 84. Constant Difference Between the Perpendiculars *p* and *π*
----------------------------------------------------------------

Substituting the equations found in § 82 into those of § 80, there follows at once:

.. math::

   p' - \pi' = p'' - \pi'' = p''' - \pi''' = r,

that is:

.. enunciation::

   Each of the perpendiculars :g:`p' <0089.g4:/ O1 f1 />`, :g:`p'' <0089.g4:/ O2 f2 />`, :g:`p''' <0089.g4:/ O3 f3 />` described in § 80 exceeds that one of the perpendiculars :math:`\pi', \pi'', \pi'''` (§ 82) dropped upon the same side of triangle :g:`ABC <0089.g4:< A B C >>` by the radius of the circle inscribed in triangle :g:`ABC <0089.g4:< A B C >>`.

.. _fb-en-sec85:

§ 85. Congruence of the Corner-Incenter Triangle *O'O''O'''* with Contact Triangle *DEF*
----------------------------------------------------------------------------------------

.. picture:: 0089.g5.svg
   :alt: Tab. III, Fig. 12 — Triangle ABC, incircle S with contact triangle DEF, orthic triangle MNP, congruent parallel triangle O'O''O''', rays SO', SO'', SO''', SF, and perpendiculars Ee and Dd onto AB
   :caption: **Tab. III, Fig. 12 (§§ 85–87):** Triangle :g:`ABC <0089.g5:< A B C >>` with incircle :g:`(S) <0089.g5:( S F )>` and contact triangle :g:`DEF <0089.g5:< D E F >>`, altitudes :g:`AM <0089.g5:/ A M />`, :g:`BN <0089.g5:/ B N />`, :g:`CP <0089.g5:/ C P />` and :g:`MNP <0089.g5:< M N P >>`, congruent parallel triangle :g:`O'O''O''' <0089.g5:< O1 O2 O3 >>`, rays :g:`SO' <0089.g5:/ S O1 />`, :g:`SO'' <0089.g5:/ S O2 />`, :g:`SO''' <0089.g5:/ S O3 />`, :g:`SF <0089.g5:/ S F />`, and perpendiculars :g:`Ee <0089.g5:/ E e />`, :g:`Dd <0089.g5:/ D d />` onto :g:`AB <0089.g5:/ A B />`.

If one joins by straight lines the centers :g:`O' <0089.g5:O1>`, :g:`O'' <0089.g5:O2>`, :g:`O''' <0089.g5:O3>` of the circles inscribed in triangles :math:`ANP`, :math:`BMP`, :math:`CMN` (*Fig. 12*), and from :g:`O' <0089.g5:O1>`, :g:`O'' <0089.g5:O2>` drops upon :g:`AB <0089.g5:/ A B />` the perpendiculars :g:`O'e <0089.g5:/ O1 e />`, :g:`O''d <0089.g5:/ O2 d />`, then:

.. math::

   \overline{O'O''}^2 = (Pe + Pd)^2 + (\rho'' - \rho')^2.

Now, however:

.. math::

   \begin{aligned}
   Pe &= \frac{1}{2}(-AN + AP + NP) = \frac{(a + b - c)(-a^2 + b^2 + c^2)}{4bc}, \\
   Pd &= \frac{1}{2}(-BM + BP + MP) = \frac{(a + b - c)(a^2 - b^2 + c^2)}{4ac};
   \end{aligned}

further, expressing the values of the radii :math:`\rho', \rho''` (§ 72) through the sides of triangle :g:`ABC <0089.g5:< A B C >>`:

.. math::

   \rho'' - \rho' = \frac{\triangle}{abc(a + b + c)}\left[-a(-a^2 + b^2 + c^2) + b(a^2 - b^2 + c^2)\right].

Substituting now into the expression for :math:`\overline{O'O''}^2`, there results finally :math:`\overline{O'O''}^2 = \frac{4(a + b - c)\triangle^2}{ab(a + b + c)}`, and setting :math:`a + b - c = \frac{4ab\cos^2\frac{1}{2}\gamma}{a + b + c}`, we obtain :math:`\overline{O'O''}^2 = 4r^2\cos^2\frac{1}{2}\gamma`, or:

.. math::

   \begin{aligned}
   O'O'' &= 2r\cos\frac{1}{2}\gamma; \\
   \text{likewise one finds}\qquad O'O''' &= 2r\cos\frac{1}{2}\beta, \\
   \text{and}\qquad O''O''' &= 2r\cos\frac{1}{2}\alpha.
   \end{aligned}

These values of the straight lines :g:`O'O'' <0089.g5:/ O1 O2 />`, :g:`O'O''' <0089.g5:/ O3 O1 />`, :g:`O''O''' <0089.g5:/ O2 O3 />` are the very same ones which we gave in § 10 for the sides :g:`DE <0089.g5:/ D E />`, :g:`DF <0089.g5:/ F D />`, :g:`EF <0089.g5:/ E F />` of triangle :g:`DEF <0089.g5:< D E F >>`, and accordingly there follows the proposition:

.. enunciation::

   If one joins by straight lines the centers :g:`O' <0089.g5:O1>`, :g:`O'' <0089.g5:O2>`, :g:`O''' <0089.g5:O3>` of the circles inscribed in triangles :math:`ANP`, :math:`BMP`, :math:`CMN`, there arises the very same triangle as that formed by the points of contact :g:`D <0089.g5:D>`, :g:`E <0089.g5:E>`, :g:`F <0089.g5:F>` of the circle inscribed in triangle :g:`ABC <0089.g5:< A B C >>`.

.. _fb-en-sec86:

§ 86. Parallelism of *O'O''O'''* and *DEF*, and Orthocenters of the Contact Corner Triangles
--------------------------------------------------------------------------------------------

If one prolongs the perpendicular :g:`O'e <0089.g5:/ O1 e />` until it meets side :g:`AC <0089.g5:/ C A />` at :g:`E <0089.g5:E>`, then :math:`AE = \frac{Ae}{\cos\alpha}`, and because :math:`Ae = \frac{1}{2}(-a + b + c)\cos\alpha`, we have :math:`AE = \frac{1}{2}(-a + b + c)`, whence one recognizes that :g:`E <0089.g5:E>` is that point in which the circle :g:`(S) <0089.g5:( S F )>` inscribed in triangle :g:`ABC <0089.g5:< A B C >>` touches side :g:`AC <0089.g5:/ C A />`. In the same way it is shown that the prolongation of the perpendicular :g:`O''d <0089.g5:/ O2 d />` meets side :g:`BC <0089.g5:/ B C />` at its point of contact :g:`D <0089.g5:D>` with that inscribed circle. Since now :g:`O''D <0089.g5:/ D O2 />` runs parallel to :g:`O'E <0089.g5:/ E O1 />`, and from § 85 it is known that :math:`DE = O'O''`, it follows also that :g:`DE <0089.g5:/ D E />` runs parallel to :g:`O'O'' <0089.g5:/ O1 O2 />`.

In the very same manner it is proved that, when :g:`F <0089.g5:F>` is the third point of contact of the circle inscribed in triangle :g:`ABC <0089.g5:< A B C >>`, :g:`DF <0089.g5:/ F D />` runs parallel to :g:`O'O''' <0089.g5:/ O3 O1 />` and :g:`EF <0089.g5:/ E F />` runs parallel to :g:`O''O''' <0089.g5:/ O2 O3 />`; so that the congruent triangles :g:`DEF <0089.g5:< D E F >>` and :g:`O'O''O''' <0089.g5:< O1 O2 O3 >>` are situated in such a way that their sides opposite the equal angles run parallel to one another.

From the proof of this proposition it also follows that the centers :g:`O' <0089.g5:O1>`, :g:`O'' <0089.g5:O2>`, :g:`O''' <0089.g5:O3>` of the circles inscribed in triangles :math:`ANP`, :math:`BMP`, :math:`CMN` are at the same time the points of intersection of the perpendiculars in triangles :math:`AEF`, :math:`BDF`, :math:`CDE`.

.. _fb-en-sec87:

§ 87. The Incenter *S* of *ABC* Is the Orthocenter of Triangle *O'O''O'''*
--------------------------------------------------------------------------

If :g:`S <0089.g5:S>` is the center of the circle inscribed in triangle :g:`ABC <0089.g5:< A B C >>`, and one draws the straight lines :g:`SF <0089.g5:/ S F />`, :g:`SO' <0089.g5:/ S O1 />`, :g:`SO'' <0089.g5:/ S O2 />`, :g:`SO''' <0089.g5:/ S O3 />`, then:

.. math::

   \overline{O'S}^2 = (SF - O'e)^2 + (AF - Ae)^2.

However, (§ 72) :math:`SF - O'e = r(1 - \cos\alpha)` and :math:`AF - Ae = \frac{1}{2}(-a + b + c)(1 - \cos\alpha)`.

Substituting now, after setting :math:`1 - \cos\alpha = \frac{(a - b + c)(a + b - c)}{2bc}`, one obtains finally :math:`\overline{O'S}^2 = \frac{(-a + b + c)(a - b + c)^2(a + b - c)^2}{4bc(a + b + c)} = 4r^2\sin^2\frac{1}{2}\alpha`, consequently:

.. math::

   \begin{aligned}
   O'S &= 2r\sin\frac{1}{2}\alpha; \\
   \text{likewise there arises}\qquad O''S &= 2r\sin\frac{1}{2}\beta, \\
   \text{and}\qquad O'''S &= 2r\sin\frac{1}{2}\gamma.
   \end{aligned}

Now, however (*Fig. 9*), because angle :math:`FDE = 90^\circ - \frac{1}{2}\alpha`, :math:`DEF = 90^\circ - \frac{1}{2}\beta`, :math:`EFD = 90^\circ - \frac{1}{2}\gamma`, by § 32 we also have :math:`DJ = 2r\sin\frac{1}{2}\alpha`, :math:`EJ = 2r\sin\frac{1}{2}\beta`, :math:`FJ = 2r\sin\frac{1}{2}\gamma`; thus :math:`O'S = DJ`, :math:`O''S = EJ`, :math:`O'''S = FJ`, whence it is manifest that if one lays triangle :g:`DEF <0089.g6:< D E F >>` (*Fig. 9*) upon triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>` so that both coincide (§ 85), the point :g:`J <0089.g6:J>` of the first will fall upon the point :g:`S <0089.g6:S>` of the second. Since now :g:`J <0089.g6:J>` (§ 63) is the point of intersection of the perpendiculars in triangle :g:`DEF <0089.g6:< D E F >>`, :g:`S <0089.g6:S>` is also the point of intersection of the perpendiculars in triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`, and there follows the proposition:

.. enunciation::

   The center :g:`S <0089.g5:S>` of the circle inscribed in triangle :g:`ABC <0089.g5:< A B C >>` is at the same time the point of intersection of the perpendiculars in triangle :g:`O'O''O''' <0089.g5:< O1 O2 O3 >>`.

.. _fb-en-sec88:

§ 88. The Orthocenter *J* of *DEF* Is the Circumcenter of Triangle *O'O''O'''*
------------------------------------------------------------------------------

.. picture:: 0089.g6.svg
   :alt: Tab. III, Fig. 13 — Triangle ABC, incircle S around DEF, congruent circumcircle around O'O''O''' centered at J, nested orthic triangle mnp, segment JS, and perpendiculars O'e, Jg onto AB
   :caption: **Tab. III, Fig. 13 (§§ 88–89):** Congruent circles of equal radius :math:`r`: the incircle :g:`(S) <0089.g6:( S F )>` circumscribing :g:`DEF <0089.g6:< D E F >>` and the circle :g:`(J) <0089.g6:( O1 O2 O3 )>` centered at orthocenter :g:`J <0089.g6:J>` circumscribing :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`, connected by :g:`JS <0089.g6:/ J S />` with perpendiculars :g:`O'e <0089.g6:/ O1 e />` and :g:`Jg <0089.g6:/ J g />` onto :g:`AB <0089.g6:/ A B />`.

If :g:`J <0089.g6:J>`, as hitherto, is the point of intersection of the perpendiculars :g:`Dm <0089.g6:/ D m />`, :g:`En <0089.g6:/ E n />`, :g:`Fp <0089.g6:/ F p />` in triangle :g:`DEF <0089.g6:< D E F >>` (*Fig. 13*), and :g:`O' <0089.g6:O1>`, :g:`O'' <0089.g6:O2>`, :g:`O''' <0089.g6:O3>` again represent the centers of the circles inscribed in triangles :math:`ANP`, :math:`BMP`, :math:`CMN` (*Fig. 11*), and one draws the straight line :math:`O'J` as well as from :g:`O' <0089.g6:O1>`, :g:`J <0089.g6:J>` upon :g:`AB <0089.g6:/ A B />` the perpendiculars :g:`O'e <0089.g6:/ O1 e />`, :g:`Jg <0089.g6:/ J g />`, then:

.. math::

   \overline{O'J}^2 = (Jg - O'e)^2 + (Fe - Fg)^2.

Now, however, (§ 82) :math:`Jg = \rho' + \rho''` and :math:`O'e = \rho'`, consequently:

.. math::

   Jg - O'e = \rho'' = r\cos\beta,

and because the prolongation of :g:`O'e <0089.g6:/ O1 e />` meets :g:`AC <0089.g6:/ C A />` at :g:`E <0089.g6:E>` (§ 86), we have :math:`Fe = EF\cos AFE = r\sin\alpha`. Further, :math:`\overline{Fg}^2 = \overline{FJ}^2 - \overline{Jg}^2 = r^2\left(4\sin^2\frac{1}{2}\gamma - (\cos\alpha + \cos\beta)^2\right)`; however:

.. math::

   4\sin^2\frac{1}{2}\gamma - (\cos\alpha + \cos\beta)^2 = (\sin\alpha - \sin\beta)^2,

hence :math:`Fg = r(\sin\alpha - \sin\beta)` and:

.. math::

   Fe - Fg = r\sin\beta.

Substituting now into the expression for :math:`\overline{O'J}^2`, there arises :math:`\overline{O'J}^2 = r^2(\sin^2\beta + \cos^2\beta) = r^2`, thus :math:`O'J = r`, which very same value one will find likewise for the straight lines :math:`O''J` and :math:`O'''J`, so that :g:`J <0089.g6:J>` is the center of the circle :g:`(O'O''O''') <0089.g6:( O1 O2 O3 )>` circumscribed about triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`. One obtains accordingly the proposition:

.. enunciation::

   The point of intersection :g:`J <0089.g6:J>` of the perpendiculars in triangle :g:`DEF <0089.g6:< D E F >>` is at the same time the center of the circle :g:`(O'O''O''') <0089.g6:( O1 O2 O3 )>` circumscribed about triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`.

.. _fb-en-sec89:

§ 89. Coincidence of Nine-Point Centers and Half-Turn Symmetry Between *DEF* and *O'O''O'''*
--------------------------------------------------------------------------------------------

Because :g:`J <0089.g6:J>` is the point of intersection of the perpendiculars in triangle :g:`DEF <0089.g6:< D E F >>` and :g:`S <0089.g6:S>` is at the same time the center of the circle circumscribed about this triangle, the center of the circle circumscribed about triangle :g:`mnp <0089.g6:< m n p >>` lies (§ 55) at the midpoint of the straight line :g:`SJ <0089.g6:/ J S />`. Since now, however, by § 88 the point :g:`J <0089.g6:J>` is also the center of the circle circumscribed about triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`, and by § 87 the point :g:`S <0089.g6:S>` is at the same time the point of intersection of the perpendiculars in this triangle, the center of the circle through the feet of the perpendiculars of triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>` likewise lies at the midpoint of the straight line :g:`SJ <0089.g6:/ J S />` (§ 55); and thus is manifest the proposition:

.. enunciation::

   The center of the circle passing through the feet of the perpendiculars in triangle :g:`DEF <0089.g6:< D E F >>` is at the same time the center of the circle passing through the feet of the perpendiculars in triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>`.

One may therefore imagine triangle :g:`O'O''O''' <0089.g6:< O1 O2 O3 >>` as having arisen by triangle :g:`DEF <0089.g6:< D E F >>` revolving in the plane of triangle :g:`ABC <0089.g6:< A B C >>` around the center of the circle circumscribed about triangle :g:`mnp <0089.g6:< m n p >>` until it has come into the position in which each of its sides runs parallel to its original direction.

.. _fb-en-sec90:

§ 90. Congruence and Parallelism of the Corner-Orthocenter Triangle *M'N'P'* with *MNP*
---------------------------------------------------------------------------------------

If :math:`M', N', P'` are, as in § 41, the points of intersection of the perpendiculars in triangles :math:`ANP`, :math:`BMP`, :math:`CMN` (*Fig. 5*), there arises by simple geometric consideration the proposition:

.. enunciation::

   If one joins these points of intersection :math:`M', N', P'` by straight lines, there arises the very same triangle as that determined by the feet :math:`M, N, P` of the perpendiculars in triangle :math:`ABC`, and indeed in such a position that the sides opposite the equal angles of these two triangles run parallel to one another.

For let one join the vertices of triangles :math:`M'N'P'` and :math:`MNP` by straight lines; then the prolongations of :math:`M'N`, :math:`M'P` are perpendicular to sides :math:`AB`, :math:`AC`, and because :math:`OP`, :math:`ON` are also perpendicular to :math:`AB`, :math:`AC`, it follows that :math:`M'N = OP`. For a similar reason :math:`MN' = OP`, consequently :math:`M'N = MN'`, and because these lines run parallel to one another, :math:`MN = M'N'` and :math:`MN` also runs parallel to :math:`M'N'`; which is proved in the same way of the sides :math:`MP`, :math:`M'P'` and :math:`NP`, :math:`N'P'`.

Since, moreover, several of the propositions hitherto discovered by the analytical path also admit simple geometric proofs, it will not be uninteresting to present some of them here.

.. toctree::
   :hidden:

   de
   summary
   notes
