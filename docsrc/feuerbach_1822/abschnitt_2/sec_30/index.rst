:layout: book
:canonical_id: §§ 30–40
:breadcrumb_title: §§ 30–40
:order: 3
:folios: 0040, 0041, 0042, 0043, 0044, 0045, 0046, 0047
:page: 20–27
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Perpendiculars Am, Bn, Cp from vertices to orthic sides, Bernoulli–Carnot segment-product law, Carnot's sum AO+BO+CO = 2(r+R), orthocenter power 2ρR, distance-square sums, and the equal-circumradius theorem for A, B, C, O (§§ 30–40).
:card_image: 0085.g4.svg
:media_style: vector

.. _fb-en-s30:

§§ 30–40. Orthocenter Distances, Power Products, and the Four Equal Circumcircles
=================================================================================

.. rubric:: Second Section — Orthic Exradii, Carnot's Laws, Orthocenter Power & Circumcircle Congruence (*Tab. I, Fig. 4* · pp. 20–27)

.. picture:: 0085.g4.svg
   :alt: Tab. I, Fig. 4 — Triangle ABC with altitudes AM, BN, CP meeting at O, orthic triangle MNP, and perpendiculars Am, Bn, Cp dropped from A, B, C onto NP, MP, MN
   :caption: **Tab. I, Fig. 4 (§§ 30–40):** Triangle :g:`ABC <0085.g4:< A B C >>` with altitudes :g:`AM <0085.g4:/ A M />`, :g:`BN <0085.g4:/ B N />`, :g:`CP <0085.g4:/ C P />` concurrent at :g:`O <0085.g4:O>`, :term:`orthic triangle <orthic-triangle>` :g:`MNP <0085.g4:< M N P >>`, and vertex perpendiculars :g:`Am <0085.g4:/ A m />` :math:`\perp` :g:`NP <0085.g4:/ N P />`, :g:`Bn <0085.g4:/ B n />` :math:`\perp` :g:`MP <0085.g4:/ P M />`, :g:`Cp <0085.g4:/ C p />` :math:`\perp` :g:`MN <0085.g4:/ M N />` representing the three exradii of :g:`MNP <0085.g4:< M N P >>`.

§ 30. Vertex Perpendiculars :math:`Am, Bn, Cp` as Exradii of :math:`MNP`
------------------------------------------------------------------------

If from the vertices :g:`A <0085.g4:A>`, :g:`B <0085.g4:B>`, :g:`C <0085.g4:C>` of triangle :g:`ABC <0085.g4:< A B C >>` (*Fig. 4*) one drops upon the opposite sides :g:`NP <0085.g4:/ N P />`, :g:`MP <0085.g4:/ P M />`, :g:`MN <0085.g4:/ M N />` of triangle :g:`MNP <0085.g4:< M N P >>` the perpendiculars :g:`Am <0085.g4:/ A m />`, :g:`Bn <0085.g4:/ B n />`, :g:`Cp <0085.g4:/ C p />`, then :math:`Am = \frac{2 \triangle ANP}{NP}`, and since from §§ 19 and 23 :math:`NP = a \cos \alpha` and :math:`\triangle ANP = \Delta \cos^2 \alpha`, there results:

.. math::

   Am = \frac{2\Delta \cos \alpha}{a}; \quad \text{likewise } Bn = \frac{2\Delta \cos \beta}{b}, \quad \text{and } Cp = \frac{2\Delta \cos \gamma}{c}.

If one adds these three expressions, then—because

.. math::

   ab \cos \gamma + ac \cos \beta + bc \cos \alpha = \frac{1}{2}(a^2 + b^2 + c^2),

there results:

.. math::

   a^2 + b^2 + c^2 = 4R(Am + Bn + Cp).

That is: the sum of the squares of the sides of triangle :g:`ABC <0085.g4:< A B C >>` is equal to twice the rectangle formed by the diameter of its circumscribed circle and the sum of the three distances of its vertices from the opposite sides of triangle :g:`MNP <0085.g4:< M N P >>`.

In combination with § 27 there immediately follows further from this:

.. math::

   Am + Bn + Cp = \rho + 2R;

both of which relations found here agree completely with those given in §§ 16 and 5, once one reflects that the perpendiculars :g:`Am <0085.g4:/ A m />`, :g:`Bn <0085.g4:/ B n />`, :g:`Cp <0085.g4:/ C p />` are nothing other than the radii :math:`\overset{(1)}{\rho}, \overset{(2)}{\rho}, \overset{(3)}{\rho}` (§ 24) of the externally touching circles of triangle :g:`MNP <0085.g4:< M N P >>`, and that the radius of the circle circumscribed about triangle :g:`MNP <0085.g4:< M N P >>` is equal to :math:`\frac{1}{2} R` (§ 26). By virtue of this remark one will immediately obtain from §§ 2, 5, 4, and 7 the following further relations, wherein I recall that (§ 20) :math:`Q = \frac{1}{2}(MN + MP + NP)`:

.. math::

   \rho \cdot Am \cdot Bn \cdot Cp &= \triangle \overline{MNP}^2 \\
   Am \cdot Bn + Am \cdot Cp + Bn \cdot Cp &= Q^2 \\
   Am \cdot Bn \cdot Cp &= \rho Q^2 = Q \cdot \triangle MNP \\
   \overline{Am}^2 + \overline{Bn}^2 + \overline{Cp}^2 &= (\rho + 2R)^2 - 2Q^2.

§ 31. Equal Parallelepipeds of the Six Side Segments and Orthic Sides
---------------------------------------------------------------------

If one multiplies together the values of the sides of triangle :g:`MNP <0085.g4:< M N P >>` given in § 19, further the segments :math:`AP = b \cos \alpha`, :math:`BM = c \cos \beta`, :math:`CN = a \cos \gamma` (*Fig. 2*), as well as :math:`BP = a \cos \beta`, :math:`CM = b \cos \gamma`, :math:`AN = c \cos \alpha`, then—because by §§ 23 and 24 :math:`\cos \alpha \cos \beta \cos \gamma = \frac{\triangle MNP}{2\Delta} = \frac{\rho}{2R}`—there results:

.. math::

   AP \cdot BM \cdot CN = AN \cdot BP \cdot CM = MN \cdot MP \cdot NP = 2R \cdot \triangle MNP = 2\rho\Delta.

That is, the three right parallelepipeds:

1. formed from three of the six segments :math:`AN, AP, BM, BP, CM, CN`, so chosen that none of them has a point in common with either of the other two;
2. formed from the three remaining of these six segments;
3. formed from the three sides of triangle :g:`MNP <0085.g4:< M N P >>`;

are all of the same solid volume—namely equal to the right prism whose base is either triangle :g:`MNP <0085.g4:< M N P >>` or :g:`ABC <0085.g4:< A B C >>`, and whose altitude is in the first case the diameter of the circle circumscribed about triangle :g:`ABC <0085.g4:< A B C >>`, and in the second case the diameter of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.

The property :math:`AP \cdot BM \cdot CN = AN \cdot BP \cdot CM` is already proved by a more general theorem of *Johann Bernoulli* (*Op. Tom. IV. pag. 33*). *Carnot* proves it likewise in a memoir on new properties of polygons found in Bossut's *Cours de mathématiques*, An. IX—1800, p. 401 ff., and published separately in German translation by *Schellig*, Dresden, 1802.

The equality of the first three products can moreover also be drawn here from the observation that the triangles :math:`ANP`, :math:`BMP`, :math:`CMN` are all similar to triangle :g:`ABC <0085.g4:< A B C >>` :just:`[VI. 4] <euclid:vi.4>`; which is readily evident, since circles can be circumscribed about the quadrilaterals :math:`ANOP`, :math:`CMON` :just:`[III. 22] <euclid:iii.22>`, and thus the angle :math:`APN = ACB`, and so forth.

§ 32. Carnot's Sum of Vertex-to-Orthocenter Distances
-----------------------------------------------------

Because the angle :math:`AOP = ABC`, we have :math:`AO = \frac{AP}{\sin \beta}`, and since :math:`AP = b \cos \alpha` and :math:`\sin \beta = \frac{b}{2R}`, it becomes:

.. math::

   AO = 2R \cos \alpha; \quad \text{likewise } BO = 2R \cos \beta, \quad \text{and } CO = 2R \cos \gamma;

hence :math:`AO + BO + CO = 2R(\cos \alpha + \cos \beta + \cos \gamma)`. And if one expresses these cosines through the sides, then—because

.. math::

   a(-a^2 + b^2 + c^2) + b(a^2 - b^2 + c^2) + c(a^2 + b^2 - c^2) = (-a + b + c)(a - b + c)(a + b - c) + 2abc,

there results:

.. math::

   \cos \alpha + \cos \beta + \cos \gamma = \frac{r + R}{R};

consequently:

.. math::

   AO + BO + CO = 2(r + R).

That is: in every acute-angled triangle, the sum of the three distances of the intersection point of its perpendiculars from its vertices is equal to the sum of the two diameters of the inscribed and circumscribed circles.

If the triangle is obtuse-angled, for example at :g:`C <0085.g4:C>`, then :math:`CO = -2R \cos \gamma`, and consequently then :math:`AO + BO - CO = 2(r + R)`.

This theorem is already found in *Carnot's* *Geometrie der Stellung* (see Schumacher's translation, p. 272, Altona, 1810). Below in §§ 71 and 73 we shall also obtain the sum of the distances of this point :g:`O <0085.g4:O>` from the sides of the triangle expressed through circle radii.

§ 33. Opposite Side and Orthocenter-Vertex Quadrance Law :math:`4R^2`
---------------------------------------------------------------------

We have :math:`a^2 + \overline{AO}^2 = a^2 + 4R^2 \cos^2 \alpha`, and if one expresses :math:`\cos \alpha` through the sides, then—because :math:`16\Delta^2 + (-a^2 + b^2 + c^2)^2 = 4b^2 c^2`—there results :math:`a^2 + \overline{AO}^2 = 4R^2`; which same value one will find in like manner for :math:`b^2 + \overline{BO}^2` and :math:`c^2 + \overline{CO}^2`, so that:

.. math::

   a^2 + \overline{AO}^2 = b^2 + \overline{BO}^2 = c^2 + \overline{CO}^2 = 4R^2.

That is: in every triangle, the square of each of its sides, together with the square of the distance of the opposite vertex from the intersection point of its perpendiculars, is equal to the square of the diameter of the circumscribed circle.

§ 34. Sum of Squares of the Vertex-to-Orthocenter Distances
-----------------------------------------------------------

From the equations obtained in the preceding paragraph there follows immediately:

.. math::

   a^2 + b^2 + c^2 + \overline{AO}^2 + \overline{BO}^2 + \overline{CO}^2 = 12R^2;

and if from this one subtracts that obtained in § 27, :math:`a^2 + b^2 + c^2 = 4\rho R + 8R^2`:

.. math::

   \overline{AO}^2 + \overline{BO}^2 + \overline{CO}^2 = 4R(R - \rho) = 4R^2 - 4\rho R.

That is: the sum of the squares of the three distances of the vertices of a triangle :g:`ABC <0085.g4:< A B C >>` from the intersection point of its perpendiculars is equal to the square of the diameter of the circumscribed circle, less the rectangle formed by this diameter and the diameter of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.

§ 35. Power of the Orthocenter :math:`2\rho R`
----------------------------------------------

We have :math:`OM = BO \cdot \cos \gamma`, and since from § 32 :math:`BO = 2R \cos \beta`, it follows that:

.. math::

   OM = 2R \cos \beta \cos \gamma; \quad \text{likewise } ON = 2R \cos \alpha \cos \gamma, \quad \text{and } OP = 2R \cos \alpha \cos \beta.

If one multiplies these values in order by those of :math:`AO, BO, CO` (§ 32), then—because :math:`\cos \alpha \cos \beta \cos \gamma = \frac{\rho}{2R}` (§ 24)—there results:

.. math::

   AO \cdot OM = BO \cdot ON = CO \cdot OP = 2\rho R.

That is: the intersection point :g:`O <0085.g4:O>` of the three perpendiculars of triangle :g:`ABC <0085.g4:< A B C >>` divides each of them into two such segments that the rectangle formed by them is equal to twice the rectangle of the two radii of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>` and the circle circumscribed about triangle :g:`ABC <0085.g4:< A B C >>`.

§ 36. Parallelepipeds of Orthocenter Distances to Sides and Vertices
--------------------------------------------------------------------

If one multiplies together the values of :math:`OM, ON, OP` as well as those of :math:`AO, BO, CO`, there results:

.. math::

   OM \cdot ON \cdot OP &= 2\rho^2 R \qquad (1) \\
   AO \cdot BO \cdot CO &= 4\rho R^2 \qquad (2)

That is:

1. The right parallelepiped formed by the three distances of point :g:`O <0085.g4:O>` from the sides of triangle :g:`ABC <0085.g4:< A B C >>` is equal to the right parallelepiped whose altitude is the diameter of the circumscribed circle and whose base is the square of the radius of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.
2. The right parallelepiped formed by the three distances of point :g:`O <0085.g4:O>` from the vertices of triangle :g:`ABC <0085.g4:< A B C >>` is equal to the right parallelepiped whose base is the square of the diameter of the circumscribed circle and whose altitude is the radius of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.

At the same time the ratio of these two parallelepipeds emerges:

.. math::

   OM \cdot ON \cdot OP : AO \cdot BO \cdot CO = \rho : 2R = \triangle MNP : 2\Delta.

Since further from §§ 4 and 24 :math:`\overset{(1)}{\rho} \overset{(2)}{\rho} \overset{(3)}{\rho} = \frac{1}{2}(MN + MP + NP) \triangle MNP` and from § 21 :math:`AM \cdot BN \cdot CP = (MN + MP + NP)\Delta`, it follows also that :math:`\overset{(1)}{\rho} \overset{(2)}{\rho} \overset{(3)}{\rho} : AM \cdot BN \cdot CP = \triangle MNP : 2\Delta`, and hence:

.. math::

   OM \cdot ON \cdot OP : AO \cdot BO \cdot CO = \overset{(1)}{\rho} \overset{(2)}{\rho} \overset{(3)}{\rho} : AM \cdot BN \cdot CP.

That is: the parallelepipeds described above stand to one another—specifically the first to the second—as the right parallelepiped formed by the radii of the three externally touching circles of triangle :g:`MNP <0085.g4:< M N P >>` stands to the right parallelepiped formed by the three perpendiculars of triangle :g:`ABC <0085.g4:< A B C >>`.

If one reflects that the straight lines :math:`AO, BO, CO` are simultaneously the diameters of the circles circumscribed about triangles :math:`NPO, MPO, MNO` :just:`[III. 31] <euclid:iii.31>`, and the straight lines :math:`OM, ON, OP` are simultaneously the distances of the vertices of triangle :g:`MNP <0085.g4:< M N P >>` from the center :g:`O <0085.g4:O>` of the circle inscribed in it, one will easily observe with the aid of § 26 the coincidence of the first two relations with the first relations in § 11 and § 12, as well as of the relations of §§ 33 and 34 with those of §§ 17 and 16.

§ 37. Pairwise Product Relations Among Orthocenter Segments
-----------------------------------------------------------

If one adds together the values of the straight lines :math:`AO, BO, CO` (§ 32) and likewise the products of each pair of them, and further performs the same with the straight lines :math:`OM, ON, OP` (§ 35), there follows—because :math:`\rho = 2R \cos \alpha \cos \beta \cos \gamma` (§ 24):

.. math::

   AO \cdot BO + AO \cdot CO + BO \cdot CO &= 2R(OM + ON + OP) \qquad (1) \\
   OM \cdot ON + OM \cdot OP + ON \cdot OP &= \rho(AO + BO + CO) \qquad (2)

That is, in every acute-angled triangle :g:`ABC <0085.g4:< A B C >>`:

1. The sum of the three rectangles formed by each pair of distances of point :g:`O <0085.g4:O>` from its vertices is equal to the rectangle formed by the sum of the distances of this point from its sides and the diameter of the circumscribed circle;
2. The sum of the three rectangles formed by each pair of distances of point :g:`O <0085.g4:O>` from its sides is equal to the rectangle formed by the sum of the distances of this point from its vertices and the radius of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.

For a triangle obtuse-angled, for example at :g:`A <0085.g4:A>`, these relations transform into the following:

.. math::

   -AO \cdot BO - AO \cdot CO + BO \cdot CO &= 2R(OM - ON - OP) \\
   OM \cdot ON + OM \cdot OP - ON \cdot OP &= \overset{(1)}{\rho}(-AO + BO + CO).

§ 38. Sum of Orthocenter Distances to the Sides
-----------------------------------------------

We have :math:`\cos \alpha \cos \beta + \cos \alpha \cos \gamma + \cos \beta \cos \gamma = \frac{1}{2}(\cos \alpha + \cos \beta + \cos \gamma)^2 - \frac{1}{2}(\cos^2 \alpha + \cos^2 \beta + \cos^2 \gamma)`. Now, however, (§ 32) :math:`\cos \alpha + \cos \beta + \cos \gamma = \frac{r + R}{R}` and (§§ 23, 24) :math:`\cos^2 \alpha + \cos^2 \beta + \cos^2 \gamma = 1 - 2\cos \alpha \cos \beta \cos \gamma = \frac{R - \rho}{R}`; consequently:

.. math::

   \cos \alpha \cos \beta + \cos \alpha \cos \gamma + \cos \beta \cos \gamma = \frac{r^2 + R(\rho + 2r)}{2R^2}.

If accordingly one adds the values of :math:`OM, ON, OP` given in § 35, there results:

.. math::

   R(OM + ON + OP) = r^2 + R(\rho + 2r).

That is: in every acute-angled triangle :g:`ABC <0085.g4:< A B C >>`, the rectangle formed by the sum of the three distances of point :g:`O <0085.g4:O>` from its sides and the radius of the circumscribed circle is equal to the square of the radius of the inscribed circle, together with the rectangle formed by the former radius and twice the latter radius plus the radius of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>`.

For a triangle :g:`ABC <0085.g4:< A B C >>` obtuse-angled, for example at :g:`A <0085.g4:A>`, this relation holds:

.. math::

   R(OM - ON - OP) = r^2 + R\bigl(2r - \overset{(1)}{\rho}\bigr).

§ 39. Sum of Squares of Orthocenter Distances to the Sides
----------------------------------------------------------

We have:

.. math::

   \cos^2 \alpha \cos^2 \beta + \cos^2 \alpha \cos^2 \gamma + \cos^2 \beta \cos^2 \gamma &= (\cos \alpha \cos \beta + \cos \alpha \cos \gamma + \cos \beta \cos \gamma)^2 \\
   &\quad - 2\cos \alpha \cos \beta \cos \gamma (\cos \alpha + \cos \beta + \cos \gamma).

If one substitutes on the right-hand side of this equality the expressions in circle radii known from §§ 38, 32, and 24, there results:

.. math::

   \cos^2 \alpha \cos^2 \beta + \cos^2 \alpha \cos^2 \gamma + \cos^2 \beta \cos^2 \gamma = \frac{r^2 \bigl[r(r + 4R) + 2R(\rho + 2R)\bigr] - \rho R^2 (4R - \rho)}{4R^4}.

Now, however, by §§ 5, 27, and 6 (2), :math:`r(r + 4R) + 2R(\rho + 2R) = r'r'' + r'r''' + r''r'''`, and by §§ 4 and 2, :math:`r^2(r'r'' + r'r''' + r''r''') = \Delta^2`; consequently the above expression reduces to this:

.. math::

   \cos^2 \alpha \cos^2 \beta + \cos^2 \alpha \cos^2 \gamma + \cos^2 \beta \cos^2 \gamma = \frac{\Delta^2 - \rho R^2 (4R - \rho)}{4R^4}.

If one now represents the sum :math:`\overline{OM}^2 + \overline{ON}^2 + \overline{OP}^2` through the values of these lines given in § 35, and then substitutes the expression just developed, there follows—because (§ 20) :math:`\Delta = QR`:

.. math::

   \overline{OM}^2 + \overline{ON}^2 + \overline{OP}^2 = Q^2 - \rho(4R - \rho),

and since also :math:`Q = \frac{1}{2}(MN + MP + NP)`, there arises from this the theorem:

In every acute-angled triangle :g:`ABC <0085.g4:< A B C >>`, the sum of the squares of the distances of point :g:`O <0085.g4:O>` from its sides is equal to the square of the semiperimeter of triangle :g:`MNP <0085.g4:< M N P >>`, less the rectangle formed by the excess of twice the diameter of the circle circumscribed about triangle :g:`ABC <0085.g4:< A B C >>` over the radius of the circle inscribed in triangle :g:`MNP <0085.g4:< M N P >>` and this latter radius.

§ 40. Congruence of the Four Circumcircles of an Orthocentric System
--------------------------------------------------------------------

Because :math:`AB \cdot AO \cdot BO = 4cR^2 \cos \alpha \cos \beta` and :math:`\triangle ABO = cR \cos \alpha \cos \beta`, it follows that the radius of the circle circumscribed about triangle :math:`ABO` :just:`[IV. 5] <euclid:iv.5>` equals :math:`\frac{AB \cdot AO \cdot BO}{4 \triangle ABO} = R`, which same value one finds likewise for each radius of the circles circumscribed about triangles :math:`ACO`, :math:`BCO`; whence one obtains the theorem:

The three vertices of every triangle together with the intersection point of its perpendiculars are four such points that the circles passing through any three of them are all of equal size.

Since we know from § 1 that when, for any arbitrary triangle :g:`MNP <0085.g4:< M N P >>`, the points :g:`A <0085.g4:A>`, :g:`B <0085.g4:B>`, :g:`C <0085.g4:C>` are in order the centers of the externally touching circles situated in the planes of the angles :math:`NMP`, :math:`MNP`, :math:`NPM`, and :g:`O <0085.g4:O>` is the center of the internally touching circle, the straight lines :g:`AM <0085.g4:/ A M />`, :g:`BN <0085.g4:/ B N />`, :g:`CP <0085.g4:/ C P />` intersect at point :g:`O <0085.g4:O>`, and the points :g:`M <0085.g4:M>`, :g:`N <0085.g4:N>`, :g:`P <0085.g4:P>` are simultaneously the feet of the perpendiculars in triangle :g:`ABC <0085.g4:< A B C >>`; one will easily recognize that by the theorem just proved this theorem too is established at the same time:

In every triangle, the centers of its four touching circles have such a position relative to one another that the circles passing through any three of them are all of equal size.

.. toctree::
   :hidden:

   de
   summary
   notes
