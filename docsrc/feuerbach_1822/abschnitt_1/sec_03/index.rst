:layout: book
:canonical_id: §§ 3–7
:breadcrumb_title: §§ 3–7
:order: 3
:folios: 0023, 0024, 0025
:page: 3–5
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Elementary symmetric identities among the four tritangent radii, including the pairwise exradius sum s², triple exradius product sΔ, Feuerbach's linear sum law r'+r''+r''' = r+4R, and squared exradius sum (§§ 3–7).
:card_image: ../sec_01/0085.g1.svg
:media_style: vector

.. _fb-en-s03:

§§ 3–7. Symmetric Polynomial Laws of the Tritangent Radii
=========================================================

.. rubric:: First Section — Elementary Symmetric Relations Among :math:`r, r', r'', r'''` (pp. 3–5)

§ 3. Sum of Pairwise Products of the Exradii
--------------------------------------------

If one multiplies the values of :math:`r'`, :math:`r''`, :math:`r'''` two by two together and adds the products, one obtains

.. math::

   r'r'' + r'r''' + r''r''' = \frac{4\triangle^2(a+b+c)}{(-a+b+c)(a-b+c)(a+b-c)},

and if one substitutes the value of :math:`\triangle`:

.. math::

   r'r'' + r'r''' + r''r''' = \frac{1}{4}(a+b+c)^2.

That is: the sum of the three rectangles formed by each pair of radii of the externally touching circles is equal to the square of the semiperimeter of the triangle.

§ 4. Triple Product of the Exradii
----------------------------------

If one substitutes :math:`a+b+c = \frac{2\triangle}{r}` from § 2 into this equation, then—because :math:`\triangle^2 = r r' r'' r'''`—there results :math:`r'r'' + r'r''' + r''r''' = \frac{r'r''r'''}{r}` and :math:`r(r'r'' + r'r''' + r''r''') = r'r''r'''`. If, on the other hand, one multiplies the equations :math:`r'r'' + r'r''' + r''r''' = \frac{1}{4}(a+b+c)^2` and :math:`r = \frac{2\triangle}{a+b+c}` together, one also has :math:`r(r'r'' + r'r''' + r''r''') = \frac{1}{2}(a+b+c)\triangle`. Thus we have:

.. math::

   r'r''r''' = r(r'r'' + r'r''' + r''r''') = \frac{1}{2}(a+b+c)\triangle.

That is: the right parallelepiped formed by the three radii of the externally touching circles is equal to a right prism whose base is either the sum of the three rectangles formed by each pair of these radii or the given triangle itself, and whose altitude is, in the first case, the radius of the inscribed circle, and in the second case, the semiperimeter of the triangle.

§ 5. Linear Sum Identity for the Four Radii
-------------------------------------------

If one adds the values of :math:`r'`, :math:`r''`, :math:`r'''`, then—because

.. math::

   (a+b+c)\bigl[(-a+b+c)(a-b+c) + (-a+b+c)(a+b-c) + (a-b+c)(a+b-c)\bigr]
   = (-a+b+c)(a-b+c)(a+b-c) + 8abc,

one obtains

.. math::

   r' + r'' + r''' = \frac{(-a+b+c)(a-b+c)(a+b-c) + 8abc}{8\triangle}.

Now, however, :math:`\frac{(-a+b+c)(a-b+c)(a+b-c)}{8\triangle} = r`, and—if :math:`R` represents the radius of the circle circumscribed about triangle :math:`ABC` :just:`[IV. 5] <euclid:iv.5>`—as is well known :math:`R = \frac{abc}{4\triangle}`, whence one obtains:

.. math::

   r' + r'' + r''' = r + 4R.

That is: the sum of the radii of the three externally touching circles is equal to the radius of the inscribed circle together with twice the diameter of the circumscribed circle.

§ 6. Pairwise Sum and Difference Identities
-------------------------------------------

If one multiplies each of the radii :math:`r'`, :math:`r''`, :math:`r'''` by :math:`r` and adds the products, then—because

.. math::

   (-a+b+c)(a-b+c) + (-a+b+c)(a+b-c) + (a-b+c)(a+b-c) = 4(ab+ac+bc) - (a+b+c)^2,

there results:

.. math::

   r(r' + r'' + r''') = ab + ac + bc - \frac{1}{4}(a+b+c)^2.

Now from § 3 we have :math:`r'r'' + r'r''' + r''r''' = \frac{1}{4}(a+b+c)^2`.

If one therefore adds these two equations, there follows:

.. math::

   rr' + rr'' + rr''' + r'r'' + r'r''' + r''r''' = ab + ac + bc \qquad (1)

That is: the sum of the six rectangles formed by each pair of radii of the four touching circles of a triangle is equal to the sum of the three rectangles formed by each pair of sides of the same.

If, on the contrary, one subtracts the first of those two equations from the second, there follows:

.. math::

   r'r'' + r'r''' + r''r''' - r(r' + r'' + r''') = \frac{1}{2}(a^2 + b^2 + c^2) \qquad (2)

That is: the sum of the three rectangles formed by each pair of radii of the three externally touching circles, less the rectangle of the sum of these radii and the radius of the inscribed circle, is equal to half the sum of the squares of the sides of the triangle.

§ 7. Sum of Squares of the Exradii
----------------------------------

Because :math:`r'^2 + r''^2 + r'''^2 = (r' + r'' + r''')^2 - 2(r'r'' + r'r''' + r''r''')`, by §§ 3 and 5 we obtain:

.. math::

   r'^2 + r''^2 + r'''^2 = (r + 4R)^2 - \frac{1}{2}(a+b+c)^2.

That is: the sum of the squares of the radii of the three externally touching circles is equal to the square of the sum of the radius of the inscribed circle and twice the diameter of the circumscribed circle, less half the square of the perimeter of the triangle.

Below in § 28 we shall obtain yet another expression for the sum of the squares of these radii.

.. toctree::
   :hidden:

   de
   summary
   notes
