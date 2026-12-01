:layout: book
:canonical_id: §§ 63–65
:breadcrumb_title: §§ 63–65
:order: 2
:folio: §§ 63–65
:tracks: English: index | German: de | Summary: summary | Notes: notes
:excerpt: Geometric-mean area chain μ^(k) : δ^(k) = δ^(k) : Δ for orthic triangles inside the four contact triangles, the five-triangle area sum 2Δ, and the half-perimeter law (§§ 63–65).

.. _fb-en-s63:

.. folio:: §§ 63–65
   :page: 43–44

§§ 63–65: Orthic Triangles μ, μ', μ'', μ''' Inside the Four Contact Triangles
=============================================================================

* **§ 63 (Mean-Proportional Chain)**: Let :math:`D, E, F` be the contact points of the incircle of :math:`\triangle ABC`, and let :math:`m, n, p` be the feet of the altitudes of :math:`\triangle DEF` intersecting at its orthocenter :math:`J` (*Fig. 9*). Because :math:`\angle FDE = 90^\circ - \tfrac{1}{2}\alpha`, :math:`\angle DEF = 90^\circ - \tfrac{1}{2}\beta`, :math:`\angle EFD = 90^\circ - \tfrac{1}{2}\gamma`, § 23 gives :math:`\triangle mnp = 2\,\triangle DEF\,\sin\tfrac{1}{2}\alpha\sin\tfrac{1}{2}\beta\sin\tfrac{1}{2}\gamma = \frac{r}{2R}\triangle DEF`, while (§ 8) :math:`\frac{\triangle DEF}{\Delta} = \frac{r}{2R}`. Denoting by :math:`\delta, \delta', \delta'', \delta'''` the four contact triangles and by :math:`\mu, \mu', \mu'', \mu'''` their respective orthic triangles, setting :math:`a, b, c` negative successively yields the fourfold geometric-mean chain:

  .. math::

     \mu : \delta = \delta : \Delta, \qquad
     \mu' : \delta' = \delta' : \Delta, \qquad
     \mu'' : \delta'' = \delta'' : \Delta, \qquad
     \mu''' : \delta''' = \delta''' : \Delta,

  and all five triangles :math:`\mu, \mu', \mu'', \mu''', ABC` are mutually similar with parallel corresponding sides!

* **§ 64 (The Five-Triangle Area Sum = 2Δ, p. 44)**: Since :math:`\mu^{(k)} = \frac{r^{(k)2}}{4R^2}\Delta`, summing via (§ 28) :math:`r^2 + r'^2 + r''^2 + r'''^2 = 4R(2R - \rho)` and (§ 25) :math:`\frac{\rho\Delta}{R} = \triangle MNP` yields for any acute triangle:

  .. math::

     \mu + \mu' + \mu'' + \mu''' + \triangle MNP = 2\Delta

  (and for an obtuse triangle, :math:`\mu + \mu' + \mu'' + \mu''' - \triangle MNP = 2\Delta`).

* **§ 65 (Half-Perimeter Theorem)**: Since :math:`mn = r\sin\gamma`, :math:`mp = r\sin\beta`, :math:`np = r\sin\alpha` and :math:`\sin\alpha + \sin\beta + \sin\gamma = \frac{s}{2R} = \frac{\Delta}{rR}`, comparison with :math:`MN + MP + NP = \frac{2\Delta}{R}` gives:

  .. math::

     mn + mp + np = \frac{1}{2}(MN + MP + NP).

.. toctree::
   :hidden:

   de
   summary
   notes
