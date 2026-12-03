:layout: book
:canonical_id: §§ 19–22
:breadcrumb_title: §§ 19–22
:order: 1
:folios: 0035, 0036, 0037
:page: 15–17
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Fagnano's minimal-perimeter orthic triangle MNP, its perimeter 2Δ/R, the constant double-pedal chord Q = Δ/R, the altitude parallelepiped law, and the perimeter-to-radius proportion r : R (§§ 19–22).
:card_image: 0085.g2.svg
:media_style: vector

.. _fb-02-en:
.. _fb-en-s19:

§§ 19–22. The Orthic Triangle, Its Minimal Perimeter, and the Pedal Chord Q
===========================================================================

.. rubric:: Second Section: On the Intersection Point of the Perpendiculars Dropped from the Vertices of a Triangle onto the Opposite Sides (*Tab. I, Fig. 2* · pp. 15–17)

.. picture:: 0085.g2.svg
   :alt: Tab. I, Fig. 2 — Triangle ABC with altitudes AM, BN, CP intersecting at orthocenter O, orthic triangle MNP, and equal exterior angle arcs at M, N, P
   :caption: **Tab. I, Fig. 2 (§§ 19–22):** Base triangle :g:`ABC <0085.g2:< A B C >>` with altitudes :g:`AM <0085.g2:/ A M />`, :g:`BN <0085.g2:/ B N />`, :g:`CP <0085.g2:/ C P />` concurrent at the orthocenter :g:`O <0085.g2:O>`, forming the :term:`orthic triangle <orthic-triangle>` :g:`MNP <0085.g2:< M N P >>` with equal reflection angles (:g:`∠APN <0085.g2:< A P N )>` = :g:`∠BPM <0085.g2:< B P M )>`, :g:`∠ANP <0085.g2:< A N P )>` = :g:`∠CNM <0085.g2:< C N M )>`, :g:`∠CMN <0085.g2:< C M N )>` = :g:`∠BMP <0085.g2:< B M P )>`).

§ 19. Sides and Minimal Perimeter of the Orthic Triangle :math:`MNP`
--------------------------------------------------------------------

If from the three vertices of any arbitrary triangle :g:`ABC <0085.g2:< A B C >>` one drops upon its opposite sides the perpendiculars :g:`AM <0085.g2:/ A M />`, :g:`BN <0085.g2:/ B N />`, :g:`CP <0085.g2:/ C P />` (*Fig. 2*), which, as is well known, intersect in one and the same point :g:`O <0085.g2:O>`, then the feet of these perpendiculars determine a triangle :g:`MNP <0085.g2:< M N P >>` (:term:`orthic triangle <orthic-triangle>`), which is remarkable on the ground that among all triangles inscribed in triangle :g:`ABC <0085.g2:< A B C >>` it has the least perimeter [#p15_1]_. It will therefore not be without interest to consider this triangle more closely, and above all to determine its perimeter and area themselves, as well as the ratio of both to the perimeter and area of the given triangle :g:`ABC <0085.g2:< A B C >>`.

If we retain the notation used in the preceding section for triangle :g:`ABC <0085.g2:< A B C >>`, then :math:`AP = b \cos \alpha`, :math:`AN = c \cos \alpha`, hence :just:`[II. 13] <euclid:ii.13>` :math:`\overline{NP}^2 = (b^2 + c^2 - 2bc \cos \alpha) \cos^2 \alpha`; yet :math:`b^2 + c^2 - 2bc \cos \alpha = a^2`, consequently :math:`\overline{NP}^2 = a^2 \cos^2 \alpha` and

.. math::

   NP = a \cos \alpha; \quad \text{likewise } MP = b \cos \beta, \quad \text{and } MN = c \cos \gamma;

or, if one expresses the cosines through the sides:

.. math::

   MN = \frac{c(a^2 + b^2 - c^2)}{2ab}, \quad MP = \frac{b(a^2 - b^2 + c^2)}{2ac}, \quad NP = \frac{a(-a^2 + b^2 + c^2)}{2bc}.

If one adds these three values, then—because

.. math::

   a^2(-a^2 + b^2 + c^2) + b^2(a^2 - b^2 + c^2) + c^2(a^2 + b^2 - c^2) = 16\Delta^2,

there results

.. math::

   MN + MP + NP = \frac{8\Delta^2}{abc};

and since :math:`\frac{abc}{4\Delta} = R`, where :math:`R` represents as hitherto the radius of the circle circumscribed about triangle :g:`ABC <0085.g2:< A B C >>`, the sought perimeter emerges as

.. math::

   MN + MP + NP = \frac{2\Delta}{R}.

At the same time :math:`R(MN + MP + NP) = 2\Delta`.

That is: the rectangle formed by the perimeter of triangle :g:`MNP <0085.g2:< M N P >>` and the radius of the circle circumscribed about triangle :g:`ABC <0085.g2:< A B C >>` is equal to twice the area of the latter triangle.

If triangle :g:`ABC <0085.g2:< A B C >>` is obtuse-angled, for example at :g:`A <0085.g2:A>`, then the side :g:`NP <0085.g2:/ N P />` of triangle :g:`MNP <0085.g2:< M N P >>` lying opposite this obtuse angle becomes negative in the perimeter, so that then :math:`MN + MP - NP = \frac{2\Delta}{R}`. This remark holds equally for the theorems that follow.

§ 20. The Constant Double-Pedal Chord :math:`Q`
-----------------------------------------------

In this same triangle :g:`ABC <0085.g2:< A B C >>`, let one drop from any one of the considered altitude feet (*Fig. 3*)—for example from :g:`P <0085.g2:P>` in the side :g:`AB <0085.g2:/ A B />`—the perpendiculars :math:`PG`, :math:`PH` upon the two other sides :g:`AC <0085.g2:/ C A />`, :g:`BC <0085.g2:/ B C />`, and join their feet :math:`G`, :math:`H` by the straight line :math:`GH`, which we shall represent henceforth by :math:`Q`. Now because a circle can be circumscribed about the quadrilateral :math:`CGPH` :just:`[III. 22] <euclid:iii.22>` :just:`[III. 31] <euclid:iii.31>`, the angle :math:`GPH = 180^\circ - \gamma` and :math:`GHP = 90^\circ - \alpha`, consequently :math:`Q = PG \frac{\sin \gamma}{\cos \alpha}`; yet because :math:`CP = \frac{2\Delta}{c}`, we have :math:`PG = \frac{2\Delta}{c} \cos \alpha`, and since also :math:`\sin \gamma = \frac{c}{2R}`, it follows that :math:`Q = \frac{\Delta}{R}` and:

.. math::

   QR = \Delta.

Since moreover each of the three sides of triangle :g:`ABC <0085.g2:< A B C >>` enters uniformly into the value of :math:`Q`, one will obtain by the very same construction on the sides :g:`AC <0085.g2:/ C A />`, :g:`BC <0085.g2:/ B C />` in each case a line of the same magnitude as :math:`Q`, so that the theorem emerges:

If from the foot of any one of the three perpendiculars of a triangle one drops perpendiculars upon its two other sides, then the straight line joining the feet of these two perpendiculars to one another is of such a nature that the rectangle formed by it and the radius of the circle circumscribed about the triangle is equal to the area of the triangle.

Now since in § 19 we had :math:`MN + MP + NP = \frac{2\Delta}{R}`, it follows also that :math:`MN + MP + NP = 2Q`.

That is: the perimeter of triangle :g:`MNP <0085.g2:< M N P >>` is twice as great as the straight line which joins to one another the feet of those two perpendiculars dropped from any vertex of this triangle upon the sides of triangle :g:`ABC <0085.g2:< A B C >>`.

§ 21. Parallelepiped of the Three Altitudes
-------------------------------------------

Because :math:`AM = \frac{2\Delta}{a}`, :math:`BN = \frac{2\Delta}{b}`, :math:`CP = \frac{2\Delta}{c}`, we have :math:`AM \cdot BN \cdot CP = \frac{8\Delta^3}{abc}` (*Fig. 2*); and since from § 19 :math:`MN + MP + NP = \frac{8\Delta^2}{abc}`, there results:

.. math::

   AM \cdot BN \cdot CP = (MN + MP + NP)\Delta.

That is: the right parallelepiped formed by the three perpendiculars (:g:`AM <0085.g2:/ A M />`, :g:`BN <0085.g2:/ B N />`, :g:`CP <0085.g2:/ C P />`) of a triangle is equal to the right prism whose base is the triangle itself and whose altitude is the perimeter of the triangle determined by the feet of those perpendiculars.

§ 22. Perimeter Ratio of Orthic and Reference Triangles
-------------------------------------------------------

If :math:`r` represents as hitherto the radius of the circle inscribed in triangle :g:`ABC <0085.g2:< A B C >>`, then :math:`2\Delta = r(a + b + c)`; hence from § 19 :math:`MN + MP + NP = \frac{r(a + b + c)}{R}`, or:

.. math::

   MN + MP + NP : a + b + c = r : R.

That is: the perimeters of triangles :g:`MNP <0085.g2:< M N P >>` and :g:`ABC <0085.g2:< A B C >>` stand to one another respectively as the radii of the circles inscribed in and circumscribed about triangle :g:`ABC <0085.g2:< A B C >>`.

.. [#p15_1] :person:`Fagnano <fagnano>` perhaps taught this first in the treatise :cite:`*Problemata quaedam ad methodum max. et min. spectantia* <fagnano_1775>`, *Acta Erud.*, June 1775.

.. toctree::
   :hidden:

   de
   summary
   notes
