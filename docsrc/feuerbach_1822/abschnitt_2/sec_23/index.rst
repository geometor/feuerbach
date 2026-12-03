:layout: book
:canonical_id: §§ 23–29
:breadcrumb_title: §§ 23–29
:order: 2
:folios: 0037, 0038, 0039, 0040
:page: 17–20
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Area of the orthic triangle, introduction of Feuerbach's signed orthic inradius ρ = 2R cos α cos β cos γ, discovery of the nine-point radius R/2, and the quadratic invariant a²+b²+c²+r²+r'²+r''²+r'''² = 16R² (§§ 23–29).
:card_image: 0085.g3.svg
:media_style: vector

.. _fb-en-s23:

§§ 23–29. The Orthic Inradius :math:`\rho`, Circumradius :math:`\frac{1}{2}R`, and Quadratic Laws
==================================================================================================

.. rubric:: Second Section — Orthic Area, Signed Inradius :math:`\rho`, Nine-Point Radius & Side-Radius Sums (*Tab. I, Fig. 3* · pp. 17–20)

.. picture:: 0085.g3.svg
   :alt: Tab. I, Fig. 3 — Triangle ABC with altitude CP and secondary perpendiculars PG onto AC and PH onto BC forming triangle PGH with chord GH = Q = Δ/R
   :caption: **Tab. I, Fig. 3 (Companion to §§ 20, 23–29):** Triangle :g:`ABC <0085.g3:< A B C >>` with altitude :g:`CP <0085.g3:/ C P />` onto :g:`AB <0085.g3:/ A B />` and secondary perpendiculars :g:`PG <0085.g3:/ P G />` upon :g:`AC <0085.g3:/ C A />` and :g:`PH <0085.g3:/ P H />` upon :g:`BC <0085.g3:/ B C />`, yielding triangle :g:`PGH <0085.g3:< P G H >>` whose chord :g:`GH <0085.g3:/ G H />` equals :math:`Q = \Delta/R`, half the perimeter of the orthic triangle :math:`MNP`.

§ 23. Area of the Orthic Triangle :math:`MNP`
---------------------------------------------

Because :math:`AN = c \cos \alpha`, :math:`AP = b \cos \alpha`, and :math:`\frac{1}{2}bc \sin \alpha = \Delta`, there results :math:`\triangle ANP = \Delta \cos^2 \alpha`; likewise :math:`\triangle BMP = \Delta \cos^2 \beta`, and :math:`\triangle CMN = \Delta \cos^2 \gamma`; consequently :math:`\triangle MNP = \Delta (1 - \cos^2 \alpha - \cos^2 \beta - \cos^2 \gamma)`. Yet because :math:`\cos^2 \gamma = (\cos \alpha \cos \beta - \sin \alpha \sin \beta)^2` and :math:`\sin^2 \alpha \sin^2 \beta = 1 - \cos^2 \alpha - \cos^2 \beta + \cos^2 \alpha \cos^2 \beta`, we have:

.. math::

   \cos^2 \alpha + \cos^2 \beta + \cos^2 \gamma = 1 - 2 \cos \alpha \cos \beta \cos \gamma,

and therefore:

.. math::

   \triangle MNP = 2\Delta \cos \alpha \cos \beta \cos \gamma = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{4 a^2 b^2 c^2} \Delta.

§ 24. The Orthic Inradius :math:`\rho` and the Acute/Obtuse Sign Rule
---------------------------------------------------------------------

If :math:`\rho` represents the radius of the circle inscribed in triangle :math:`MNP`, and :math:`\overset{(1)}{\rho}, \overset{(2)}{\rho}, \overset{(3)}{\rho}` represent in order the radii of its externally touching circles situated in the planes of the angles :math:`PMN`, :math:`MNP`, :math:`NPM`, then by §§ 2 and 23, for the acute-angled triangle :g:`ABC <0085.g3:< A B C >>`:

.. math::

   \rho = \frac{4\Delta \cos \alpha \cos \beta \cos \gamma}{a \cos \alpha + b \cos \beta + c \cos \gamma}, \qquad \overset{(1)}{\rho} = \frac{4\Delta \cos \alpha \cos \beta \cos \gamma}{-a \cos \alpha + b \cos \beta + c \cos \gamma},

and for a triangle :g:`ABC <0085.g3:< A B C >>` obtuse-angled at :g:`A <0085.g3:A>`:

.. math::

   \rho = -\frac{4\Delta \cos \alpha \cos \beta \cos \gamma}{-a \cos \alpha + b \cos \beta + c \cos \gamma}, \qquad \overset{(1)}{\rho} = -\frac{4\Delta \cos \alpha \cos \beta \cos \gamma}{a \cos \alpha + b \cos \beta + c \cos \gamma}.

Now since in general from § 19 :math:`a \cos \alpha + b \cos \beta + c \cos \gamma = \frac{2\Delta}{R}`, one obtains for the acute-angled triangle :g:`ABC <0085.g3:< A B C >>`:

.. math::

   \rho = 2R \cos \alpha \cos \beta \cos \gamma = \frac{(-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2)}{16abc\Delta},

whereas for that obtuse-angled at :g:`A <0085.g3:A>`, :math:`\overset{(1)}{\rho} = -2R \cos \alpha \cos \beta \cos \gamma`; from which one manifestly sees that in general, when triangle :g:`ABC <0085.g3:< A B C >>` becomes obtuse-angled, for instance at :g:`A <0085.g3:A>`, the value of :math:`\rho`—or the radius of the circle inscribed in triangle :math:`MNP`—passes over into the negative value of :math:`\overset{(1)}{\rho}`, or the radius of that externally touching circle of this triangle which touches the side :math:`NP` lying opposite this obtuse angle :g:`A <0085.g3:A>`. From now on, therefore, as we introduce the radius :math:`\rho` into the calculation, we may fittingly restrict ourselves to the acute-angled triangle, since one can immediately transform the ensuing theorems for the obtuse-angled triangle by changing :math:`\rho` into :math:`-\overset{(1)}{\rho}`, :math:`-\overset{(2)}{\rho}`, :math:`-\overset{(3)}{\rho}`, according as angle :g:`A <0085.g3:A>`, :g:`B <0085.g3:B>`, or :g:`C <0085.g3:C>` is taken to be obtuse.

One should also notice that the vertices :g:`A <0085.g3:A>`, :g:`B <0085.g3:B>`, :g:`C <0085.g3:C>` together with the intersection point :math:`O` of the perpendiculars of triangle :g:`ABC <0085.g3:< A B C >>` are simultaneously the centers of the four circles touching the three sides of triangle :math:`MNP`, and that for the acute-angled triangle :g:`ABC <0085.g3:< A B C >>` the intersection point of its perpendiculars, whereas for the obtuse-angled triangle the vertex of the obtuse angle, falls in every case into the center of the circle inscribed in triangle :math:`MNP`. This follows very easily from the observation that, because circles can be circumscribed about the quadrilaterals :math:`ANOP`, :math:`BMOP` :just:`[III. 22] <euclid:iii.22>`, the angle :math:`APN = BPM` :just:`[III. 21] <euclid:iii.21>`, which takes place likewise at :math:`M` and :math:`N`. For the obtuse-angled triangle one can make use of the very same figure if one merely interchanges the letter :math:`O` with one of the vertices :g:`A <0085.g3:A>`, :g:`B <0085.g3:B>`, :g:`C <0085.g3:C>`.

From this general point of view, therefore, :math:`\rho` or :math:`\overset{(1)}{\rho}, \overset{(2)}{\rho}, \overset{(3)}{\rho}`—according as triangle :g:`ABC <0085.g3:< A B C >>` is acute-angled or obtuse-angled at :g:`A <0085.g3:A>`, :g:`B <0085.g3:B>`, :g:`C <0085.g3:C>`—represents in every case the radius of that circle touching the three sides of triangle :math:`MNP` whose center lies at the intersection point :math:`O` of the perpendiculars of triangle :g:`ABC <0085.g3:< A B C >>`.

§ 25. Area Ratio of Orthic and Reference Triangles
--------------------------------------------------

Since therefore :math:`\rho = 2R \cos \alpha \cos \beta \cos \gamma` and from § 23 :math:`\triangle MNP = 2\Delta \cos \alpha \cos \beta \cos \gamma`, it follows that:

.. math::

   \triangle MNP : \Delta = \rho : R.

That is: the area of triangle :math:`MNP` stands to the area of triangle :g:`ABC <0085.g3:< A B C >>` as the radius of the circle inscribed in the first stands to the radius of the circle circumscribed about the second triangle.

§ 26. Circumradius of the Orthic Triangle (:math:`\frac{1}{2}R`)
----------------------------------------------------------------

The radius of the circle circumscribed about triangle :math:`MNP` (:term:`nine-point circle <nine-point-circle>`) is equal to

.. math::

   \frac{MN \cdot MP \cdot NP}{4 \triangle MNP} = \frac{abc \cos \alpha \cos \beta \cos \gamma}{8\Delta \cos \alpha \cos \beta \cos \gamma} = \frac{1}{2} R,

that is, equal to half the radius of the circle circumscribed about triangle :g:`ABC <0085.g3:< A B C >>`.

§ 27. Sum of Squares of the Sides in Terms of :math:`R` and :math:`\rho`
------------------------------------------------------------------------

Because :math:`\rho = 2R \cos \alpha \cos \beta \cos \gamma` (§ 24), we have :math:`\rho + 2R = 2R(1 + \cos \alpha \cos \beta \cos \gamma)`. Now let one represent the cosines through the sides; then, since

.. math::

   16\Delta^2 (a^2 + b^2 + c^2) = 8a^2 b^2 c^2 + (-a^2 + b^2 + c^2)(a^2 - b^2 + c^2)(a^2 + b^2 - c^2),

there results :math:`\rho + 2R = \frac{a^2 + b^2 + c^2}{4R}`, consequently:

.. math::

   a^2 + b^2 + c^2 = 4R(\rho + 2R) = 4\rho R + 8R^2.

That is: the sum of the squares of the sides of triangle :g:`ABC <0085.g3:< A B C >>` is equal to the rectangle formed by the diameters of the circle inscribed in triangle :math:`MNP` and the circle circumscribed about triangle :g:`ABC <0085.g3:< A B C >>`, together with twice the square of the latter diameter.

With the aid of the preceding paragraph (§ 26), one will readily recognize that this theorem is none other than the first theorem asserted in § 16, merely translated into the system presently under consideration.

§ 28. Sum of Squares of the Four Tritangent Radii
-------------------------------------------------

If one multiplies both of the relations found in § 6 on both sides by :math:`2` and subtracts the second from the first, one obtains by § 5:

.. math::

   2(ab + ac + bc) - a^2 - b^2 - c^2 = 4r(r + 4R);

and if one adds :math:`2(a^2 + b^2 + c^2)` to both sides of this equation, while inserting on the right-hand side the value :math:`a^2 + b^2 + c^2 = 4R(\rho + 2R)` found in the preceding paragraph, one has :math:`(a + b + c)^2 = 4r(r + 4R) + 8R(\rho + 2R)`. Let one substitute this value of :math:`(a + b + c)^2` into the relation :math:`r'^2 + r''^2 + r'''^2 = (r + 4R)^2 - \frac{1}{2}(a + b + c)^2` found in § 7, whence there results :math:`r'^2 + r''^2 + r'''^2 = 8R^2 - r^2 - 4\rho R`, or:

.. math::

   r^2 + r'^2 + r''^2 + r'''^2 = 4R(2R - \rho) = 8R^2 - 4\rho R.

That is: in every acute-angled triangle :g:`ABC <0085.g3:< A B C >>`, the sum of the squares of the radii of its four touching circles is equal to twice the square of the diameter of the circumscribed circle, less the rectangle formed by this diameter and the diameter of the circle inscribed in triangle :math:`MNP`.

§ 29. Combined Side-and-Radius Quadrance Invariant :math:`16R^2`
----------------------------------------------------------------

If one adds the equation just obtained to that developed in § 27, there follows immediately:

.. math::

   a^2 + b^2 + c^2 + r^2 + r'^2 + r''^2 + r'''^2 = 16R^2.

That is: in every triangle, the sum of the squares of its three sides and of the radii of its four touching circles is equal to four times the square of the diameter of the circumscribed circle.

.. toctree::
   :hidden:

   de
   summary
   notes
