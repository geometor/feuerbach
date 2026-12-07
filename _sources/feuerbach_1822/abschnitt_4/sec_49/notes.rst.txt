:layout: book
:type: notes
:canonical_id: § 49 (Notes)
:breadcrumb_title: Notes
:order: 1
:folios: 0053, 0054
:page: 33–34
:tracks: English: index | German (1822): de | Summary: summary | Notes: notes

.. _fb-notes-s49:

§ 49 — Notes
============

.. rubric:: Circumcenter–Tritangent Quadrances (Euler–Fuß) — Historical Citations, Sign-Negation Principle & Heronian Grounding (pp. 33–34)

1. Historical & Philological Apparatus
--------------------------------------

* **Section Boundary (1822 Print)**: Folio ``0053`` (unnumbered p. [33], quire signature ``5``) opens *Vierter Abschnitt* (*Bestimmung der gegenseitigen Lage der vornehmsten bisher betrachteten Punkte*) and introduces *Tab. II, Fig. 7* in the right margin—the masterplate that governs all of §§ 49–60.
* **Three Primary Citations on p. 34 (Folio ``0054``)**:
  - :person:`Simon L'Huilier <lhuilier>` (:cite:`1810 <lhuilier_1810>`): *Annales de mathématiques pures et appliquées* (Gergonne), Tom. I, Nov. 1810, pp. 149–159.
  - :person:`Leonhard Euler <euler>` (:cite:`E325, 1765/1767 <euler_1765>`): *Novi Commentarii Academiae Scientiarum Imperialis Petropolitanae*, Tom. XI, § 18, Formula VI (:math:`GH^2 = \frac{r^2}{16\mathcal{A}^2} - \frac{r}{p} = R^2 - 2r_{\text{in}}R`).
  - :person:`Nicolaus Fuß <fuss>` (:cite:`1797 <fuss_1797>`): *Nova Acta Academiae Scientiarum Imperialis Petropolitanae*, Tom. X, p. 103, § 32. Notice the minor Latin declension slip in Feuerbach's 1822 print (``quibus circulus tam inscribere`` for the accusative ``circulum``, preserved verbatim on the German witness track).
* **Euclidean Underpinnings**: Circumcircle and incircle constructions rest on :ref:`Euclid IV.5 <euclid:iv.5>` and :ref:`Euclid IV.4 <euclid:iv.4>`; Feuerbach's coordinate decomposition :math:`\overline{KS}^2 = (Ac - AF)^2 + (SF - Kc)^2` applies :ref:`Euclid I.47 <euclid:i.47>` directly.

2. Why Side-Sign Negation Works Cleanly in § 49
-----------------------------------------------

Under the algebraic substitution :math:`(a, b, c) \mapsto (-a, b, c)` while holding :math:`\Delta = +\sqrt{s(s-a)(s-b)(s-c)}` fixed as positive:

.. math::

   R = \frac{abc}{4\Delta} \longmapsto -R, \qquad
   r = \frac{2\Delta}{a + b + c} \longmapsto \frac{2\Delta}{-a + b + c} = r'.

Because :math:`R^2` is even in :math:`R` while :math:`-2rR` is linear in :math:`R`, the product :math:`-2rR` flips sign to :math:`+2r'R`, producing :math:`\overline{KS'}^2 = R^2 + 2r'R` (and cyclically for :math:`S'', S'''`) without error. Contrast this with § 51 and § 60, where :math:`\rho R` is **even** under :math:`a \mapsto -a` because *both* :math:`\rho` and :math:`R` negate!

3. Exact Heronian (15, 13, 14) Verification (`geometor.feuerbach`)
------------------------------------------------------------------

In :func:`geometor.feuerbach.euler.prove_euler_1765_identities`, all four residuals ``feuerbach_sec49_KS_inc`` through ``feuerbach_sec49_KS_exc`` cancel identically to symbolic ``0`` over :math:`\mathbb{Q}(a, b, c)`. On :math:`A=(0,0), B=(14,0), C=(5,12)` (:math:`R = \frac{65}{8}, r = 4, r' = 14, r'' = \frac{21}{2}, r''' = 12`):

* Projections along :math:`AB`: :math:`Ac = 7`, :math:`AF = 6`, :math:`Ac - AF = 1 = \frac{15 - 13}{2}`; vertical coordinates :math:`SF = 4`, :math:`Kc = \frac{33}{8}`, :math:`SF - Kc = -\frac{1}{8}`.
* Circumcenter–incenter quadrance: :math:`\overline{KS}^2 = 1^2 + \left(-\frac{1}{8}\right)^2 = \frac{65}{64} = \left(\frac{65}{8}\right)^2 - 2(4)\left(\frac{65}{8}\right)`.
* Circumcenter–excenter quadrances (with :math:`S' = (21, 14)`, :math:`S'' = \left(-7, \frac{21}{2}\right)`, :math:`S''' = (8, -12)`):

  .. math::

     \overline{KS'}^2 = \frac{18785}{64}, \qquad
     \overline{KS''}^2 = \frac{15145}{64}, \qquad
     \overline{KS'''}^2 = \frac{16705}{64}.

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0053``–``0054`` (pp. 33–34) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/feuerbach/tree/main/resources/feuerbach/folios>`_ · `Edit this unit <https://github.com/geometor/feuerbach/tree/main/docsrc/feuerbach_1822/abschnitt_4/sec_49>`_.
