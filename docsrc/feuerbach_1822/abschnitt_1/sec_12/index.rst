:layout: book
:canonical_id: §§ 12–18
:breadcrumb_title: §§ 12–18
:order: 5
:folios: 0029, 0030, 0031, 0032, 0033, 0034
:page: 9–14
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Sub-triangle circumradii A, B, C, cyclic-quadrilateral chord identities among S, S', S'', S''', the total six-edge squared sum 48R², the opposite-edge orthocentric invariant 16R², and the architectural pivot to Section II (§§ 12–18).
:card_image: ../sec_01/0085.g1.svg
:media_style: vector

.. _fb-en-s12:

§§ 12–18. Sub-Triangle Circumradii and Mutual Center-Chord Invariants
=====================================================================

.. rubric:: First Section — Mutual Distances Among the Four Tritangent Centers (pp. 9–14)

§ 12. Triple Products of the Sub-Triangle Circumradii
-----------------------------------------------------

If one describes circles about the triangles :just:`[IV. 5] <euclid:iv.5>`

.. math::

   BCS, ACS, ABS; \quad BCS', ACS', ABS'; \quad BCS'', ACS'', ABS''; \quad BCS''', ACS''', ABS'''

and represents their radii in order by the following letters:

.. math::

   \mathfrak{A}, \mathfrak{B}, \mathfrak{C}; \quad \mathfrak{A}', \mathfrak{B}', \mathfrak{C}'; \quad \mathfrak{A}'', \mathfrak{B}'', \mathfrak{C}''; \quad \mathfrak{A}''', \mathfrak{B}''', \mathfrak{C}''',

then :math:`\mathfrak{A} = \frac{BC \cdot BS \cdot CS}{4\triangle BCS}`; and if one substitutes the values of :math:`BS`, :math:`CS`, then—because :math:`\triangle BCS = \frac{1}{2}ar`—there results:

.. math::

   \mathfrak{A} = \frac{r}{2 \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma}; \quad \text{likewise } \mathfrak{B} = \frac{r}{2 \sin \frac{1}{2}\alpha \sin \frac{1}{2}\gamma}, \quad \text{and } \mathfrak{C} = \frac{r}{2 \sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta}.

If one multiplies these three values together, then—because (§ 10 [recte § 11]) :math:`\sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma = \frac{r}{4R}`—there results:

.. math::

   \mathfrak{A}\mathfrak{B}\mathfrak{C} = 2rR^2;

and when one sets :math:`a`, :math:`b`, :math:`c` successively negative in this expression:

.. math::

   \mathfrak{A}'\mathfrak{B}'\mathfrak{C}' &= 2r'R^2 \\
   \mathfrak{A}''\mathfrak{B}''\mathfrak{C}'' &= 2r''R^2 \\
   \mathfrak{A}'''\mathfrak{B}'''\mathfrak{C}''' &= 2r'''R^2.

That is: in every triangle, the right parallelepiped formed by the radii of those three circles which pass through the center of any one of its touching circles and each pair of its vertices is equal to the right parallelepiped whose altitude is the diameter of this last circle and whose base is the square of the radius of the circumscribed circle.

§ 13. Sums of Squares of the Sub-Triangle Circumradii
-----------------------------------------------------

If one raises the values of :math:`\mathfrak{A}`, :math:`\mathfrak{B}`, :math:`\mathfrak{C}` to the square and adds them, there results

.. math::

   \mathfrak{A}^2 + \mathfrak{B}^2 + \mathfrak{C}^2 = \frac{r^2\bigl(\sin^2 \frac{1}{2}\alpha + \sin^2 \frac{1}{2}\beta + \sin^2 \frac{1}{2}\gamma\bigr)}{4 \sin^2 \frac{1}{2}\alpha \sin^2 \frac{1}{2}\beta \sin^2 \frac{1}{2}\gamma}.

Now since we have already found in § 10 that :math:`\cos^2 \frac{1}{2}\alpha + \cos^2 \frac{1}{2}\beta + \cos^2 \frac{1}{2}\gamma = 2 + \frac{r}{2R}`, we have:

.. math::

   \sin^2 \frac{1}{2}\alpha + \sin^2 \frac{1}{2}\beta + \sin^2 \frac{1}{2}\gamma = 1 - \frac{r}{2R},

and therefore, when one also substitutes :math:`\sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma = \frac{r}{4R}` in the above expression:

.. math::

   \mathfrak{A}^2 + \mathfrak{B}^2 + \mathfrak{C}^2 = 2R(2R - r).

That is: in every triangle, the sum of the squares of the radii of those three circles which pass through the center of the inscribed circle and each pair of vertices of the triangle is equal to the rectangle of the diameter of the circumscribed circle and the excess of this diameter over the radius of that inscribed circle.

If in this expression one transforms :math:`+a`, :math:`+b`, :math:`+c` successively into :math:`-a`, :math:`-b`, :math:`-c`, there also follows:

.. math::

   \mathfrak{A}'^2 + \mathfrak{B}'^2 + \mathfrak{C}'^2 &= 2R(2R + r') \\
   \mathfrak{A}''^2 + \mathfrak{B}''^2 + \mathfrak{C}''^2 &= 2R(2R + r'') \\
   \mathfrak{A}'''^2 + \mathfrak{B}'''^2 + \mathfrak{C}'''^2 &= 2R(2R + r''').

That is: in every triangle, the sum of the squares of the radii of those three circles which pass through the center of any externally touching circle and each pair of vertices of the triangle is equal to the rectangle of the diameter of the circumscribed circle and the sum of this diameter and the radius of that externally touching circle.

§ 14. Constant Products of Vertex Distances and Opposite Sub-Radii
------------------------------------------------------------------

If one multiplies the values of :math:`AS`, :math:`BS`, :math:`CS` stated in § 11 in order by those of :math:`\mathfrak{A}`, :math:`\mathfrak{B}`, :math:`\mathfrak{C}`, then :math:`AS \cdot \mathfrak{A} = BS \cdot \mathfrak{B} = CS \cdot \mathfrak{C} = \frac{r^2}{2 \sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma}`, and therefore, because :math:`\sin \frac{1}{2}\alpha \sin \frac{1}{2}\beta \sin \frac{1}{2}\gamma = \frac{r}{4R}`:

.. math::

   AS \cdot \mathfrak{A} = BS \cdot \mathfrak{B} = CS \cdot \mathfrak{C} = 2rR.

If one sets :math:`a`, :math:`b`, :math:`c` successively negative herein and considers merely the absolute values of these results, one obtains in addition:

.. math::

   AS' \cdot \mathfrak{A}' &= BS' \cdot \mathfrak{B}' = CS' \cdot \mathfrak{C}' = 2r'R \\
   AS'' \cdot \mathfrak{A}'' &= BS'' \cdot \mathfrak{B}'' = CS'' \cdot \mathfrak{C}'' = 2r''R \\
   AS''' \cdot \mathfrak{A}''' &= BS''' \cdot \mathfrak{B}''' = CS''' \cdot \mathfrak{C}''' = 2r'''R.

That is: in every triangle, the rectangle formed by the distance of the center of any circle touching its three sides from any vertex of the triangle and the radius of the circle passing through the two remaining vertices and that center is equal to twice the rectangle of the radii of the circumscribed circle and that touching circle.

§ 15. Cyclic Quadrilaterals and Center-Chord Parallelepipeds
------------------------------------------------------------

Since one will readily recognize that circles can be circumscribed about the quadrilaterals :math:`BCSS'`, :math:`ACSS''`, :math:`ABSS'''`, as well as about :math:`BCS''S'''`, :math:`ACS'S'''`, :math:`ABS'S''` :just:`[III. 22] <euclid:iii.22>`, it follows :just:`[III. 31] <euclid:iii.31>`:

.. math::

   \begin{array}{lll}
   \mathfrak{A} = \mathfrak{A}' = \frac{1}{2}SS' & \mathfrak{B} = \mathfrak{B}'' = \frac{1}{2}SS'' & \mathfrak{C} = \mathfrak{C}''' = \frac{1}{2}SS''' \\
   \mathfrak{A}'' = \mathfrak{A}''' = \frac{1}{2}S''S''' & \mathfrak{B}' = \mathfrak{B}''' = \frac{1}{2}S'S''' & \mathfrak{C}' = \mathfrak{C}'' = \frac{1}{2}S'S''
   \end{array}

Let one now again set, for a more convenient overview of the ensuing calculation:

.. math::

   \begin{array}{lll}
   SS' = A & SS'' = B & SS''' = C \\
   S''S''' = A' & S'S''' = B' & S'S'' = C'
   \end{array}

Then from § 12 one has these four equations:

.. math::

   ABC &= 16rR^2 \qquad (1) \\
   AB'C' &= 16r'R^2 \qquad (2) \\
   A'BC' &= 16r''R^2 \qquad (3) \\
   A'B'C &= 16r'''R^2 \qquad (4)

If one multiplies the last three equations together and divides the resulting equation by the first, then—because (§ 2) :math:`r'r''r''' = \frac{\triangle^2}{r}`—there results :math:`A'B'C' = \frac{16\triangle R^2}{r}`; and since :math:`\frac{\triangle}{r} = \frac{1}{2}(a + b + c)`:

.. math::

   A'B'C' = 8(a + b + c)R^2.

Let one now divide this equation successively by the 2nd, 3rd, and 4th of those derived from § 12; there thus arise three new equations—namely between :math:`A`, :math:`A'`, and :math:`B`, :math:`B'`, and :math:`C`, :math:`C'`—from which let one solve for :math:`A`, :math:`B`, :math:`C` in terms of :math:`A'`, :math:`B'`, :math:`C'`.

If one now substitutes the values of :math:`A`, :math:`B`, :math:`C` expressed through :math:`A'`, :math:`B'`, :math:`C'` one after another into the 1st equation :math:`ABC = 16rR^2`, there result after suitable reduction the following three further equations:

.. math::

   A'BC &= 8(-a+b+c)R^2 \\
   AB'C &= 8(a-b+c)R^2 \\
   ABC' &= 8(a+b-c)R^2.

If one adds these, then—since we have also found :math:`A'B'C' = 8(a+b+c)R^2`—there results:

.. math::

   A'B'C' = A'BC + AB'C + ABC' = 8(a+b+c)R^2.

That is: the three centers of the externally touching circles have such a position relative to the center of the inscribed circle that the right parallelepiped formed by their mutual distances from one another is equal to the sum of the three right parallelepipeds formed by the distances of each pair of them from one another and from the center of the inscribed circle—namely equal to the right parallelepiped whose base is the square of the diameter of the circumscribed circle and whose altitude is twice the perimeter of the triangle.

§ 16. Squared Distance Sums Among the Four Tritangent Centers
-------------------------------------------------------------

From § 13, with the aid of the notation last introduced, one has these four relations:

.. math::

   A^2 + B^2 + C^2 &= 8R(2R - r) \qquad (1) \\
   A^2 + B'^2 + C'^2 &= 8R(2R + r') \qquad (2) \\
   A'^2 + B^2 + C'^2 &= 8R(2R + r'') \qquad (3) \\
   A'^2 + B'^2 + C^2 &= 8R(2R + r''') \qquad (4)

If one adds the last three together and subtracts the first from this sum, there results:

.. math::

   A'^2 + B'^2 + C'^2 = 8R(4R + r) = 8R(r' + r'' + r''').

That is: the centers of the three externally touching circles lie so that the sum of the squares of their mutual distances from one another is equal to twice the rectangle formed by the sum of the diameters of these circles and the diameter of the circle circumscribed about the triangle.

If one adds the equation just found to the first, there results:

.. math::

   A^2 + B^2 + C^2 + A'^2 + B'^2 + C'^2 = 48R^2;

and if from this one subtracts the 2nd, 3rd, and 4th in succession, one gains the following further relations:

.. math::

   A'^2 + B^2 + C^2 &= 8R(4R - r') \\
   A^2 + B'^2 + C^2 &= 8R(4R - r'') \\
   A^2 + B^2 + C'^2 &= 8R(4R - r''').

That is: the sum of the squares of the three distances of any two centers of the externally touching circles from one another and from the center of the inscribed circle is equal to four times the rectangle formed by the diameter of the circumscribed circle and the excess of twice this diameter over the radius of the third externally touching circle.

§ 17. Opposite-Edge Orthocentric Invariant :math:`16R^2`
--------------------------------------------------------

From § 13 [recte §§ 14–15] one obtains the following relations:

.. math::

   AS \cdot A &= BS \cdot B = CS \cdot C = 4rR \qquad (1) \\
   AS' \cdot A &= BS' \cdot B' = CS' \cdot C' = 4r'R \qquad (2) \\
   AS'' \cdot A' &= BS'' \cdot B = CS'' \cdot C' = 4r''R \qquad (3) \\
   AS''' \cdot A' &= BS''' \cdot B' = CS''' \cdot C = 4r'''R \qquad (4)

If one combines the first members of the last three relations, then—because :math:`r' + r'' + r''' = r + 4R` and :math:`AS'' + AS''' = A'`—there results :math:`AS' \cdot A + A'^2 = 4rR + 16R^2`. If one substitutes herein from Relation (1) :math:`4rR = AS \cdot A`, then—because :math:`AS' - AS = SS' = A`—there results :math:`A^2 + A'^2 = 16R^2`; which same value one finds in a like way for :math:`B^2 + B'^2` and :math:`C^2 + C'^2`, so that:

.. math::

   A^2 + A'^2 = B^2 + B'^2 = C^2 + C'^2 = 16R^2.

That is: the centers of the four circles touching the three sides of a triangle lie so that the square of the distance between any two of them, together with the square of the distance between the remaining two, is in every case of the same magnitude—namely equal to four times the square of the diameter of the circumscribed circle.

From this follows immediately that :math:`A^2 + B^2 + C^2 + A'^2 + B'^2 + C'^2 = 48R^2`, which relation has already occurred in § 16.

§ 18. Methodological Retrospect and Transition to the Orthocentric System
-------------------------------------------------------------------------

One will easily perceive for what reason we still retained in §§ 12, 13, 14 the special notation for the straight lines :math:`A`, :math:`B`, :math:`C`, :math:`A'`, :math:`B'`, :math:`C'`. Without this, the theorems set forth there would hardly have been discovered, and we at the same time gained the advantage of not having to derive the values of these lines directly from the figure by geometric inspection—whereby all theorems from § 12 onward could accordingly be developed solely from the values of :math:`\mathfrak{A}`, :math:`\mathfrak{B}`, :math:`\mathfrak{C}` by pure calculation.

As we now break off this series of investigations here, I draw attention to a remark made in § 1, according to which the vertices of triangle :math:`ABC` are simultaneously the feet of the perpendiculars in triangle :math:`S'S''S'''`. This remark prompts us now to adopt triangle :math:`S'S''S'''` as the elementary triangle and to derive the remaining parts of the figure from it. We shall thereby be in a position to obtain further noteworthy properties of this system of spatial magnitudes far more simply and elegantly than could be done here.

.. toctree::
   :hidden:

   de
   summary
   notes
