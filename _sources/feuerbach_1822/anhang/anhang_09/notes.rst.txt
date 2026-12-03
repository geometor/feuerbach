:layout: book
:type: notes
:canonical_id: 9. Satz (Notes)
:breadcrumb_title: Notes
:order: 6
:folios: 0082
:page: 62
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-05-notes:
.. _fb-notes-anhang-09:

Critical & Symbolic Notes — Synthetic Appendix, 9th Proposition
===============================================================

.. rubric:: All Nine Points, Historical Priority & Exact Symbolic Verification (Folio 0082, Tab. IV Fig. 17)

1. All Nine Concyclic Points Revealed in a Single Synthetic Proof
-----------------------------------------------------------------

Although the enunciation of **9. Satz** (p. 62, folio ``0082``) names only the circumcircle of the :term:`orthic triangle <orthic-triangle>` :math:`\triangle MNP` and its center :math:`L = \operatorname{mid}(OK)`, :person:`Feuerbach <feuerbach>`'s proof constructively exhibits **all three triads** of the :term:`Nine-Point Circle <nine-point-circle>`:

1. The three **side midpoints** (represented by :math:`D = \operatorname{mid}(AB)`, proven at distance :math:`DL = \frac{1}{2}CK = \frac{1}{2}R`).
2. The three **Euler midpoints** between vertices and orthocenter (represented by :math:`J = \operatorname{mid}(CO)`, proven diametrally opposite :math:`D` with :math:`JL = DL = \frac{1}{2}R` and :math:`JD = CK = R`).
3. The three **altitude feet** (:math:`P` via :math:`LP = LD = \frac{1}{2}R`, and cyclically :math:`M, N`).

Historically, this circle had been discovered independently in 1820–1821 by :person:`Charles Julien Brianchon <brianchon>` and :person:`Jean-Victor Poncelet <poncelet>` (:cite:`Brianchon & Poncelet 1821 <brianchon_poncelet_1821>`), was rediscovered and enriched with the fourfold tangency theorem (**§ 57**) by :person:`Feuerbach <feuerbach>` in 1822, and received its enduring name (*cercle des neuf points*) twenty years later from :person:`Olry Terquem <terquem>` (:cite:`Terquem 1842 <terquem_1842>`). For modern synthetic treatments of both this proof and synthetic proofs of Feuerbach's tangency theorem itself, see :person:`Nathan Altshiller-Court <altshiller-court>` (:cite:`College Geometry, Ch. IV–V <altshiller_court_1952>`).

2. Exact Rational Verification on the Canonical (15, 13, 14) Triangle
---------------------------------------------------------------------

In ``geometor.feuerbach.tangency.construct_nine_point_circle``, for :math:`A = (0, 0)`, :math:`B = (14, 0)`, :math:`C = (5, 12)` (:math:`R = \frac{65}{8}`):

* :math:`O = X(4) = (5, \frac{15}{4})`, :math:`K = X(3) = (7, \frac{33}{8})`, so :math:`L = X(5) = \operatorname{mid}(OK) = (6, \frac{63}{16})`.
* Side midpoint :math:`D = (7, 0)`, Euler midpoint :math:`J = \operatorname{mid}(CO) = (5, \frac{63}{8})`, altitude foot :math:`P = (5, 0)`, and midpoint foot :math:`E = (6, 0)` (confirming :math:`PE = DE = 1`).
* Exact :term:`quadrance <quadrance>` from :math:`L` to every one of the nine points:

  .. math::

     Q(L, P) = Q(L, D) = Q(L, J) = Q(L, M) = Q(L, N) = \frac{4225}{256} = \left(\frac{65}{16}\right)^2 = \left(\frac{R}{2}\right)^2.

3. 1822 Witness & Plate Calibration Notes
-----------------------------------------

* **Folio 0082 (p. 62)**: Line 14 prints a turned ``u`` sort ``nnd`` for ``und`` after :math:`\frac{1}{2}CO` (silently normalized in ``0082.rst`` and logged in ``0082.notes.rst``). Below the closing line sits a centered decorative rule and the ink library stamp *Bayerische Staatsbibliothek München*.
* **Plate calibration (``0091.g4.svg``)**: Pure 6-DOF Euclidean construction calibrated against **Tab. IV, Fig. 17** at ``99.9%`` stroke-to-ink overlap.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Primary source witness: Karl Wilhelm Feuerbach, *Eigenschaften einiger merkwürdigen Punkte des geradlinigen Dreiecks, und mehrerer durch sie bestimmten Linien und Figuren* (Nürnberg: Bei Riegel und Wießner, 1822; Bayerische Staatsbibliothek München ``bsb10053455``).

.. list-table::
   :header-rows: 1
   :widths: 12 10 24 54

   * - Folio
     - 1822 p.
     - Calibrated Assets
     - Witness Notes & Archival Links
   * - `0082 <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0082.png>`__
     - 62
     - —
     - Visually verified 1822 Nuremberg first-edition folio scan. (`folio <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0082.rst>`__ · `notes <https://github.com/geometor/feuerbach/blob/main/resources/feuerbach/folios/0082.notes.rst>`__)
