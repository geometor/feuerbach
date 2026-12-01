:layout: book
:canonical_id: § 2
:breadcrumb_title: § 2
:order: 2
:folio: § 2
:tracks: English: index | German: de | Summary: summary | Notes: notes
:excerpt: Closed-form expressions for the inradius r and three exradii r', r'', r''' in terms of area Δ and semiperimeter s, yielding L'Huilier's symmetric product law rr'r''r''' = Δ² (§ 2).

.. _fb-en-s02:

§ 2: Expressions of the Four Radii and L'Huilier's Theorem
==========================================================

Let the radii of the circles around the centers :math:`S, S', S'', S'''` be denoted in order by the letters :math:`r, r', r'', r'''`; then as is well known their values are:

.. math::

   r = \frac{2\Delta}{a + b + c}, \qquad
   r' = \frac{2\Delta}{-a + b + c}, \qquad
   r'' = \frac{2\Delta}{a - b + c}, \qquad
   r''' = \frac{2\Delta}{a + b - c},

where according to customary notation :math:`a, b, c` denote in order the sides :math:`BC, AC, BA` and :math:`\Delta` the area of triangle :math:`ABC`.

Multiplying these expressions of the four radii together, and using Heron's identity :math:`(a+b+c)(-a+b+c)(a-b+c)(a+b-c) = 16\Delta^2`, one obtains:

.. math::

   r\,r'\,r''\,r''' = \frac{16\Delta^4}{16\Delta^2} = \Delta^2,

that is: *In every triangle the radii of the four circles touching its three sides are so constituted that between the rectangle contained by any two of them and the rectangle contained by the remaining two, the given triangle itself is the mean geometric proportional.* This proposition is due to :person:`L'Huilier <lhuilier>`; he proves it in :cite:`*Annales de mathématiques* <lhuilier_1810>`, Nov. 1810, No. V.

.. toctree::
   :hidden:

   de
   summary
   notes
