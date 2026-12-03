:layout: book
:canonical_id: 7. Satz
:breadcrumb_title: 7. Satz
:order: 4
:folios: 0081
:page: 61
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: 7th Proposition (7. Satz): Pure Euclidean proof that the sum of squares of the sides of an acute triangle ABC equals 8R^2 + 4ρR (p. 61).
:card_image: 0091.g2.svg
:media_style: vector

.. _fb-en-anhang-7:

7th Proposition (7. Satz): Sum of Squares of the Sides AB² + AC² + BC² = 8R² + 4ρR
==================================================================================

.. rubric:: Karl Wilhelm Feuerbach — *Synthetic Appendix, 7th Proposition* (1822, p. 61, Tab. IV, Fig. 15)

.. picture:: 0091.g2.svg
   :alt: Tab. IV, Fig. 15 — Triangle ABC with median CD, altitude CP, midpoint D of AB, orthocenter O, and circumcircle (K)
   :caption: **Tab. IV, Fig. 15 (7th Proposition):** Triangle :g:`ABC <0091.g2:< A B C >>` with median :g:`CD <0091.g2:/ C D />` to midpoint :g:`D <0091.g2:D>` of :g:`AB <0091.g2:/ A B />`, altitude :g:`CP <0091.g2:/ C P />` through orthocenter :g:`O <0091.g2:O>`, and base segments :g:`AP <0091.g2:/ A P />`, :g:`BP <0091.g2:/ B P />`, :g:`PD <0091.g2:/ P D />`.

.. enunciation::

   The sum of the squares of the sides of an acute-angled triangle :g:`ABC <0091.g2:< A B C >>` (*Fig. 15*) is equal to double the square of the diameter of the circumscribed circle, together with the rectangle of this diameter by the diameter of the circle inscribed in triangle :g:`MNP <0091.g2:< M N P >>`, which the feet of the perpendiculars in triangle :g:`ABC <0091.g2:< A B C >>` form.

Let :g:`O <0091.g2:O>` be the point of intersection of the perpendiculars. Draw from any vertex :g:`C <0091.g2:C>` of triangle :g:`ABC <0091.g2:< A B C >>` to the midpoint :g:`D <0091.g2:D>` of the opposite side :g:`AB <0091.g2:/ A B />` the straight line :g:`CD <0091.g2:/ C D />`. Because :g:`AB <0091.g2:/ A B />` is bisected at :g:`D <0091.g2:D>`, we have :just:`[II. 5] <euclid:ii.5>`:

.. math::

   AP \cdot BP + \overline{PD}^2 = \frac{1}{4}\overline{AB}^2.

Because, however, :math:`A\hat{B}N = A\hat{C}P`, the triangles :math:`APC` and :math:`BPO` are equiangular, thus :math:`AP : CP = OP : BP` :just:`[VI. 4] <euclid:vi.4>` and :math:`AP \cdot BP = CP \cdot OP` :just:`[VI. 16] <euclid:vi.16>`. Since now :math:`CP = CO + OP`, we also have :math:`AP \cdot BP = CO \cdot OP + \overline{OP}^2` :just:`[II. 3] <euclid:ii.3>`. Hence:

.. math::

   CO \cdot OP + \overline{OP}^2 + \overline{PD}^2 = \frac{1}{4}\overline{AB}^2.

Now by :just:`[I. 47] <euclid:i.47>` and :just:`[II. 4] <euclid:ii.4>`, :math:`\overline{CD}^2 = \overline{CO}^2 + 2CO \cdot OP + \overline{OP}^2 + \overline{PD}^2`, therefore:

.. math::

   \overline{CD}^2 = \frac{1}{4}\overline{AB}^2 + \overline{CO}^2 + CO \cdot OP.

Further, by a well-known corollary to :just:`[II. 12] <euclid:ii.12>`, :math:`\overline{AC}^2 + \overline{BC}^2 = \frac{1}{2}\overline{AB}^2 + 2\overline{CD}^2`, consequently also:

.. math::

   \overline{AC}^2 + \overline{BC}^2 = \overline{AB}^2 + 2\overline{CO}^2 + 2CO \cdot OP;

and adding :math:`\overline{AB}^2` to both sides:

.. math::

   \overline{AB}^2 + \overline{AC}^2 + \overline{BC}^2 = 2\overline{AB}^2 + 2\overline{CO}^2 + 2CO \cdot OP.

If one now denotes the radii of the circle circumscribed about triangle :g:`ABC <0091.g2:< A B C >>` and the circle inscribed in triangle :g:`MNP <0091.g2:< M N P >>` by :math:`R, \rho`, then by the 2nd Proposition :math:`\overline{AB}^2 + \overline{CO}^2 = 4R^2` and by the 6th Proposition :math:`CO \cdot OP = 2\rho R`. Therefore:

.. math::

   \overline{AB}^2 + \overline{AC}^2 + \overline{BC}^2 = 8R^2 + 4\rho R.

.. toctree::
   :hidden:

   de
   summary
   notes
