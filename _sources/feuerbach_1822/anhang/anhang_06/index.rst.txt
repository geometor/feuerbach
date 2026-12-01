:layout: book
:canonical_id: 6. Satz
:breadcrumb_title: 6. Satz
:order: 3
:folio: 6. Satz
:tracks: English: index | German: de | Summary: summary | Notes: notes
:excerpt: 6th Proposition (6. Satz): Synthetic proof that orthocenter O divides each altitude CP into segments whose rectangle CO · OP equals 2Rρ.

.. _fb-en-anhang-6:

6th Proposition (6. Satz): Altitude-Segment Rectangle CO · OP = 2Rρ
===================================================================

**Enunciation.** *The intersection point* :math:`O` *of the altitudes in an acute-angled triangle* :math:`ABC` *divides each of them* :math:`CP` *into two such segments* :math:`CO, OP` *that the rectangle contained by them equals the rectangle contained by the diameter of the circle circumscribed about triangle* :math:`ABC` *and the radius of the circle inscribed in the triangle* :math:`MNP` *formed by the feet of those altitudes.*

**Proof.** Erect from :math:`O` upon side :math:`MP` the perpendicular :math:`OJ`. Because :just:`[III. 22] <III.22>` a circle can be circumscribed about the quadrilateral :math:`ANOP`, we have :just:`[III. 21] <III.21>` :math:`\angle NPO = \angle NAO`, and for the very same reason :math:`\angle MPO = \angle MBO`. Because however :just:`[I. 15] <I.15>` :math:`\angle AON = \angle BOM` and :math:`\angle ANB = \text{right} = \angle AMB`, we have :math:`\angle NAO = \angle MBO`, consequently also :math:`\angle NPO = \angle MPO`. In just the same way it is proved that :math:`\angle NMO = \angle PMO`; therefore :just:`[IV. 4] <IV.4>` :math:`O` is the center of the circle inscribed in triangle :math:`MNP` and the perpendicular :math:`OJ` is a radius [:math:`\rho`] of this circle.

Now pass through the vertex :math:`A` and the center :math:`K` of the circle circumscribed about triangle :math:`ABC` a diameter :math:`AG = 2R` of the same, and draw :math:`BG`; then :just:`[III. 31] <III.31>` :math:`\angle ABG = \text{right}` and :just:`[III. 21] <III.21>` :math:`\angle AGB = \angle ACB`, consequently :math:`\angle GAB = \angle CBN`. Since now :math:`\angle MBO = \angle MPO`, we also have :math:`\angle GAB = \angle MPO`, and hence the right triangles :math:`ABG, OPJ` are equiangular, so that :just:`[VI. 4] <VI.4>` :math:`AG : BG = OP : OJ`.

Erect furthermore from :math:`K` upon :math:`AB` the perpendicular :math:`KD`; then triangles :math:`ADK, ABG` are equiangular, whence :just:`[VI. 4] <VI.4>` :math:`AD : DK = AB : BG`, and because :just:`[III. 3] <III.3>` :math:`AB = 2\,AD`, we also have :math:`BG = 2\,KD`. By the 1st Proposition, however, :math:`CO = 2\,KD`, consequently :math:`BG = CO`; and therefore :math:`AG : CO = OP : OJ` and :just:`[VI. 16] <VI.16>`:

.. math::

   \operatorname{Rect}(AG, OJ) = \operatorname{Rect}(CO, OP) \qquad \Longleftrightarrow \qquad CO \cdot OP = 2R\rho. \qquad \text{Q.E.D.}

.. toctree::
   :hidden:

   de
   summary
   notes
