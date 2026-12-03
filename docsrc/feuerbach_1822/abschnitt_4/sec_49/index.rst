:layout: book
:canonical_id: § 49
:breadcrumb_title: § 49
:order: 1
:folios: 0053, 0054
:page: 33–34
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes
:excerpt: Derivation of Euler's circumcenter–incenter formula KS² = R² − 2rR and its three excenter counterparts KS^(k)² = R² + 2r^(k)R, with Feuerbach's historical tribute to Euler (1765), L'Huilier (1810), and Fuß (1797) (§ 49).
:card_image: 0087.g1.svg
:media_style: vector

.. _fb-en-s49:

Fourth Section: Determination of the Mutual Position of the Principal Points Considered Hitherto (§ 49)
=======================================================================================================

.. rubric:: *Vierter Abschnitt: Bestimmung der gegenseitigen Lage der vornehmsten bisher betrachteten Punkte* — :person:`Karl Wilhelm Feuerbach <feuerbach>` (1822, pp. 33–34, *Tab. II, Fig. 7*)

§ 49.
-----

.. picture:: 0087.g1.svg
   :alt: Tab. II, Fig. 7 — Feuerbach's masterplate showing triangle ABC, incircle (S) with perpendicular SF, excircles (S'), (S''), (S'''), altitudes AM, BN, CP meeting at O, circumcenter K with perpendicular Kc, nine-point center L with circle (LP), centroid G on median Cc, and the Euler line OLGK.
   :caption: *Tab. II, Fig. 7.* — Triangle :g:`ABC <0087.g1:< A B C >>` with incircle :g:`(S) <0087.g1:( S F )>`, excircles :g:`(S') <0087.g1:( S' )>`, :g:`(S'') <0087.g1:( S'' )>`, :g:`(S''') <0087.g1:( S''' )>`, circumcenter :g:`K <0087.g1:K>`, perpendiculars :g:`Kc <0087.g1:/ K c />` and :g:`SF <0087.g1:/ S F />` onto :g:`AB <0087.g1:/ A B />`, and joining segment :g:`KS <0087.g1:/ S K />`.

If :g:`K <0087.g1:K>` and :g:`S <0087.g1:S>` are the centers of the circles circumscribed about and inscribed in the triangle :g:`ABC <0087.g1:< A B C >>`, and from them one drops onto the side :g:`AB <0087.g1:/ A B />` the perpendiculars :g:`Kc <0087.g1:/ K c />`, :g:`SF <0087.g1:/ S F />`, then :just:`[I. 47] <euclid:i.47>`:

.. math::

   \overline{KS}^2 = (Ac - AF)^2 + (SF - Kc)^2.

Now, however, :math:`Ac = \frac{1}{2} c` and :math:`AF = \frac{1}{2}(-a + b + c)`, consequently:

.. math::

   Ac - AF = \frac{1}{2}(a - b);

furthermore, because (§ 2) :math:`SF = \frac{2\Delta}{a + b + c}` and (§ 45) :math:`Kc = \frac{c(a^2 + b^2 - c^2)}{8\Delta}`, one has:

.. math::

   SF - Kc = \frac{(-a + b + c)(a - b + c)(a + b - c) - c(a^2 + b^2 - c^2)}{8\Delta}.

If one now substitutes into the above expression for the square of :g:`KS <0087.g1:/ S K />`, one obtains after due expansion:

.. math::

   \overline{KS}^2 = \frac{a^2 b^2 c^2 - abc(-a + b + c)(a - b + c)(a + b - c)}{16\Delta^2};

whence, by the known values of the circle radii :math:`r` and :math:`R`, there results:

.. math::

   \overline{KS}^2 = R^2 - 2rR

That is: *In every triangle, the square of the distance between the two centers of the inscribed and circumscribed circles is equal to the square of the radius of the circumscribed circle, less twice the rectangle contained by this radius and the radius of the inscribed circle.*

If furthermore, just as in § 1, :g:`S' <0087.g1:S'>`, :g:`S'' <0087.g1:S''>`, :g:`S''' <0087.g1:S'''>` are the centers of the externally touching circles :g:`(S') <0087.g1:( S' )>`, :g:`(S'') <0087.g1:( S'' )>`, :g:`(S''') <0087.g1:( S''' )>` of the triangle :g:`ABC <0087.g1:< A B C >>`, one will obtain their distances from the point :g:`K <0087.g1:K>` by setting :math:`a, b, c` successively negative in the expression just found; whence there results:

.. math::

   \overline{KS'}^2 &= R^2 + 2r'R \\
   \overline{KS''}^2 &= R^2 + 2r''R \\
   \overline{KS'''}^2 &= R^2 + 2r'''R.

That is: *In every triangle, the square of the distance of the center of the circumscribed circle from the center of any one of its externally touching circles is equal to the square of the radius of that circle, together with twice the rectangle contained by this radius and the radius of that externally touching circle.*

The first theorem :math:`\overline{KS}^2 = R^2 - 2rR` is proved by :person:`L'Huilier <lhuilier>` in No. V of the :cite:`*Annales* cited above <lhuilier_1810>` in a very laborious and circuitous manner. It originates with :person:`Euler <euler>` and is found in a memoir: :cite:`*Solutio facilis problematum quorundam geometricorum difficillimorum*, Nov. Commentar. Petrop. T. XI, p. A. 1765, § 18, VI <euler_1765>`. :person:`Fuß <fuss>` proves it purely geometrically and very simply (:cite:`*de quadrilateris, quibus circulus tam inscribere quam circumscribere licet*; Nov. Act. Petrop. T. X, Petrop. 1797, p. 103, § 32 <fuss_1797>`). :person:`Euler <euler>` determines in the aforementioned memoir for the rectilinear triangle the mutual position of the intersection point of its perpendiculars, of its center of gravity, as well as of the centers of the inscribed and circumscribed circles, from the sides of the triangle. Because, however, he did not introduce the radius :math:`\rho` into the calculus, he could not arrive for the determination of the remaining distances at similarly simple results and geometric theorems such as we shall develop here.

.. toctree::
   :hidden:

   de
   summary
   notes
