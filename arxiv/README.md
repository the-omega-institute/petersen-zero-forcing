# Joint arXiv preprint

**Sharp zero forcing numbers for the generalized Petersen graphs P(n,3) and P(n,4)**
Arnav Krishnan, Haobo Ma, Wenlin Zhang (alphabetical order).

- `main.tex`: self-contained `amsart` source with an inlined `thebibliography`.
- `arxiv-source.tar.gz`: uploadable source archive; contains `main.tex` and six ancillary checker/provenance files.
- `preprint.pdf`: 13-page PDF compiled from a fresh extraction of that archive.
- `SOURCE-MANIFEST.sha256`: SHA-256 digests of all seven archive members.
- `build.py`: deterministic source packaging and isolated three-pass compilation.
- `VERIFICATION.md`: source provenance, mathematical checks, and exact verification scope.
- `checks/`: the two small k=3 checking programs and compact verification records.

The source uses only standard TeX packages: `fontenc`, `lmodern`, `amsmath`,
`amssymb`, `amsthm`, `booktabs`, `microtype`, and `hyperref`. It needs no figures,
external inputs, BibTeX/Biber run, custom class, shell escape, or network access.
The ancillary directory supplies the small C checker, expected output, source
identity, and Lean provenance records. The large k=4 certificates remain in the
existing public release; the paper links that release and the pinned Lean source.
No correspondence is packaged.

## Compile or rebuild

From this directory, ordinary compilation is:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape main.tex
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape main.tex
pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape main.tex
```

To regenerate the exact delivery, from the repository root:

```sh
python3 arxiv/build.py
```

This requires `pdflatex`, `pdftotext`, and a C compiler (`cc`) on PATH. It packages the source, checks
the archive's membership and source hash, extracts into a new temporary directory,
compiles and runs the extracted C checker, compiles TeX three times there, rejects
warnings and bad boxes, and writes the PDF
and `checks/build-validation.json`. Every computation is sequential. The final
PDF must also be rendered and visually inspected after substantive edits.

## Verification programs

From the repository root, build the C checker outside the checkout:

```sh
cc -O2 -std=c99 -Wall -Wextra arxiv/checks/check_k3.c -o /tmp/petersen-check-k3
/tmp/petersen-check-k3
```

It checks the small k=3 values through n=13, every finite gap predicate in the
paper, and all exceptional support/layer cases. No SAT solver or Lean is used.
The fort checker accepts a local checkout of `trureturing`, reads the pinned
revision with `git show`, and checks all 43,890 candidate/fort pairs and exact
anchor coverage without modifying or executing the Lean repository:

```sh
python3 arxiv/checks/check_k3_forts.py /path/to/trureturing
```

For full k=4 verification, use the existing public `v2-full` release as described
in `VERIFICATION.md` and Section 7 of the paper. The repository-root manifest
belongs to the original standalone proof package. Its complete-membership check
is not intended for a Git checkout containing `.git/`, the renamed package README,
and the new manuscript files. Do not regenerate that historical manifest to
include the manuscript; extract the released package for the canonical full check.

## Submission handoff

The intended primary arXiv category is `math.CO`. Use `main.tex` as the main file
and PDFLaTeX as the engine. The date in this draft is 14 October 2026. No journal
format or venue commitment has been imposed; ADAM and DAM remain the discussed
options. See `../SUMMARY.md` for Arnav's remaining editorial and submission choices.
This local branch has not been pushed or submitted.

## Referee revision

See `../CHANGES-referee.md` for the item-by-item disposition and
`checks/bibliography-validation.md` for actual-source checks. A fresh replay of
the released k=4 archive passed all 100 DRAT certificates. The final-theorem
Lean axiom-output record remains unavailable and is explicitly identified as
open; no new Lean build or axiom audit is claimed.
