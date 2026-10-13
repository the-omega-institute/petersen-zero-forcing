# Joint preprint prepared for Arnav

The 13-page preprint **Sharp zero forcing numbers for the generalized Petersen
graphs P(n,3) and P(n,4)** is prepared on the local branch `arxiv-preprint`.
The authors are **Arnav Krishnan, Haobo Ma, Wenlin Zhang**, in alphabetical order.
Nothing has been pushed, emailed, or submitted.

## Deliverables

- `arxiv/main.tex`: standard `amsart`, standard packages, self-contained bibliography.
- `arxiv/arxiv-source.tar.gz`: submission source archive containing `main.tex` and six ancillary checker/provenance files.
- `arxiv/preprint.pdf`: cleanly compiled, visually checked 13-page manuscript.
- `arxiv/README.md`: build instructions and submission handoff.
- `arxiv/VERIFICATION.md`: claim provenance and the precise scope of checks.
- `arxiv/checks/`: two small k=3 verification programs and compact result records.

The source archive compiles from scratch in an empty temporary directory using
three PDFLaTeX passes, with no warnings, unresolved references, missing glyphs,
or overfull/underfull boxes. No custom files or shell escape are needed. Every
final PDF page was rendered and inspected, and all fonts are embedded.

## What the paper contains

1. The sharp equalities Z(P(n,3))=8 for all n>=13 and Z(P(n,4))=10 for all n>=18.
2. All smaller admissible values: k=3 at n=7..12 gives 6,6,6,8,7,7;
   k=4 at n=9..17 gives 6,6,7,6,8,8,9,8,9. The k=3 values are credited to
   Bjorkman et al. for n=7..11 and Krishnan for the n=12 correction, and
   independently rechecked here.
3. A shared first-forcing-sources lemma and a complete cyclic empty-column
   deletion proof, followed by the k=3 boundary identity, slot bounds, gap
   enumeration, exceptional supports, and n=13 fort obstruction.
4. The k=4 reduction to 89 boundary formulas, the 11 fort formulas, their
   encoding justification, and complete small-case forcing sequences.
5. Direct credit to Krishnan's Proposition 4 for the k=3 upper bound and
   Conjecture 5 for the settled question. The general 2k+2 bound is attributed
   to Alameda et al. (2018), with another proof by Rashidi, Shajareh
   Poursalavati, and Tavakkoli (2020). No separate k=4 conjecture
   is attributed to Krishnan.
6. A precise verification statement: k=3 has the existing Lean formalization;
   k=4 has the checked DRAT proof package. The k=4 Lean formalization is still
   to be completed. The referee revision freshly replayed all 100 DRAT proofs. No fresh Lean
   build or final-theorem axiom audit is claimed.
7. A short structural-lower-bound remark, explicitly future work, and data/code
   availability links to the public joint repository, its full certificate
   release, and the revision-pinned Lean source. The AI-use statement covers
   mathematical exploration, code, formalization, and manuscript preparation.

## Author details

Krishnan's arXiv:2607.19412v1 PDF and TeX were both checked: **the paper lists no
institutional affiliation**, only his name and email. The joint manuscript
preserves that exactly rather than inventing an affiliation.

Ma: **ChronoAI Pte Ltd; The Omega Institute**,
ORCID **0009-0008-4944-977X**.

Zhang: **National University of Singapore; The Omega Institute**,
ORCID **0009-0005-2414-7968**.

## Checks completed

Fresh k=3 checks cover 6,716,830 bounded gap words, 22 long-gap base words,
2,972 exceptional layer assignments, all small values through n=13, and
43,890 disjoint-fort certificate rows with exact coverage.
Fresh k=4 checks regenerate and byte-compare all 100 formulas and validate
33,396 forts, 22 forcing witnesses, the uniform construction, and the deletion
identities. The nine printed forcing sequences match the checked data exactly.
The full certificate archive matches the public release digest, and all 100
DRAT certificates were replayed from a fresh extraction. The exact historical
Lean CI current-job record and 45 source/configuration identities across the
proof head, CI merge, and cited revision were also confirmed.

All task computation was serial, with no agents or parallel workers. The largest
measured computational RSS was **175,947,776 bytes (sampled process-tree RSS during certificate replay)**, below 2 GB.
No Lean execution or upstream modification was needed.

## Open items for Arnav before submission

- Review the combined k=3/k=4 scope, proofs, attribution, author details, and
  AI-use statement with the coauthors; approval of this new draft has not been
  assumed. The manuscript currently follows his published absence of affiliation.
- Decide whether to submit this completed computer-assisted version now or wait
  for structural progress. The structural work is not a premise of any theorem
  and need not be completed to submit the present proof.
- Choose the arXiv license and confirm `math.CO` as the primary category, then
  submit using `arxiv-source.tar.gz` with `main.tex` as the main source.
  The PDF is the preview/reference copy. No arXiv identifier has been assigned.
- Arrange sharing/publication of this local branch when authorized so the new
  manuscript and its small C/Python checkers are available at the repository
  cited in the paper. Existing k=4 data/certificates and the pinned k=3 Lean
  sources are already public. This task deliberately stops before a push.
- Choose ADAM or DAM for a later journal submission and adapt to the selected
  venue's current requirements. No journal choice or venue-specific submission
  policy has been represented as settled.

The only remaining research extensions named in the paper are the structural
k=4 lower bound and the k=4 Lean formalization; neither is claimed as completed.

## Referee revision disposition

See `CHANGES-referee.md`. Attribution and artifact-identification changes are
applied and the release replay passed. The requested final-theorem
`#print axioms` output remains unavailable; the paper states that limitation
and the ancillary provenance record gives the exact query to obtain it.
