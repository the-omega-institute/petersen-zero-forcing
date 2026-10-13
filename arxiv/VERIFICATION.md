# Verification and provenance

Prepared 14 October 2026. These records distinguish fresh finite checks from
fresh revision-stage DRAT replay and archived Lean CI evidence. All task
computations ran sequentially; no Lean or Lake executable was launched.

## Source and attribution checks

The full joint repository at base commit `19f4e3e` was inventoried: 241 regular
payload files, 24,800,761 bytes, excluding `.git`. Manuscript, documentation,
generators, semantic checker, producing scripts, sequential-counter source,
bundled DRAT checker, licenses, data formats, and verification records were
read; all CNFs, forts, and forcing data were parsed by the semantic audit.
The 237 original package-manifest entries all match their recorded hashes when
its `README.md` is mapped to the checkout's `PACKAGE-README.md`. The historical
manifest is preserved unchanged.

The following initial manuscript sources were inspected (the referee revision
adds the earlier sources documented in `checks/bibliography-validation.md`):

- The repository's `notes/k4-note-v2.tex`, the 8 October v2 note and its
  CHANGES/VERIFICATION records, and the 7 October research notes.
- The 6 October k=3 proof note and its verification record, consolidated into
  the preprint rather than cited as an inaccessible private note.
- Krishnan's [arXiv:2607.19412v1](https://arxiv.org/abs/2607.19412v1), both PDF
  and downloaded TeX source. Proposition 4 gives the eight-vertex upper bound
  for n>=9; Conjecture 5 states equality for n>=13; Table 1 reports the small values; the referee revision additionally credits
  Bjorkman et al. for n=7..11. Section 5 asks about k>=4 without a separate k=4 conjecture.
- Rashidi, Shajareh Poursalavati, and Tavakkoli, Theorem 2.2, in the primary
  2020 paper, for the general bound 2k+2. The preprint gives its own complete
  legal forcing sequence for k=4.

Krishnan's downloaded arXiv TeX declares exactly:

```tex
\author{Arnav Krishnan}
\email{arnav.s.krishnan@gmail.com}
```

It has no `\address` or institutional affiliation. The preprint preserves that
absence and his published email; it does not invent an institution or title.
Ma's and Zhang's affiliations and ORCIDs are those specified for this task.

The original k=4 notes contain no dedicated AI-use declaration. The new statement
acknowledges substantive assistance in mathematical exploration, computational
code, Lean development, and manuscript drafting, consistent with the documented
AI-assisted work; it does not name unverified model versions, reduce the work
to proofreading, or assert that coauthor approval has already occurred.

## Fresh finite checks

- `checks/check_k3.c`, compiled with `cc -O2 -std=c99 -Wall -Wextra`, passes all
  6,716,830 bounded gap words, 22 rooted long-gap base words, and 2,972 exceptional
  layer assignments. It verifies the six exceptional roots' dihedral reduction
  to the four displayed supports.
- The same C program exhausts every set of size Z-1 for 7<=n<=13 and checks a
  size-Z witness. The last case checks all 657,800 seven-vertex sets of P(13,3).
  Output (with trailing spaces removed) is `checks/k3-check.log`.
- `checks/check_k3_forts.py` checks all six pinned Lean data files: 7,315 distinct
  candidates per anchor, exactly the expected candidate sets, disjointness,
  nonemptiness, and the fort property of every row. All 43,890 rows pass.
  File hashes and results are in `checks/k3-forts-validation.json`.
- `generate.py` freshly regenerates all 89 boundary and 11 fort CNFs, each of
  which is byte-identical to the archived CNF.
- `semantic_check.py` passes all 100 encodings, 33,396 nonempty forts, and 22
  complete forcing witnesses; also the uniform construction for n=11..108,
  the stated n=19 boundary counterexample, 86,112 deletion-offset checks, and
  21,844 exhaustive layer assignments. Output is `checks/k4-semantic.log`.
- Every arrow in the nine printed Appendix A sequences was parsed and compared
  in order with the corresponding checked JSON trace; all match exactly.

The measured maximum RSS of these computational runs was 62,914,560 bytes
(60 MiB, the k=4 semantic audit), below the requested 2 GB. The C enumeration
used 1,392,640 bytes; the fort-data audit used 26,558,464 bytes. One computation
ran at a time; no agents or parallel workers were used.

## Archived k=4 DRAT evidence

The existing repository and its `v2-full` release were confirmed public.
The release asset is:

<https://github.com/the-omega-institute/petersen-zero-forcing/releases/download/v2-full/krishnan-k4-v2-full.zip>

Its published size is 388,292,625 bytes. The local copy of that exact release
matches the GitHub asset digest:

```text
230209fec1e20eddfc3c69ddd11989eef60ef9454332b6a7394d9999be8ae146
```

The complete archived run took 1,174.499 seconds and ends in `PASS ALL`.
All 100 bundled per-case logs were read and contain the exact `s VERIFIED` line.
The underlying mathematical inputs and code match the package hashes. The initial manuscript reused these records. The referee revision freshly
replayed the complete released archive, as detailed below; no SAT search was
regenerated.

To repeat that complete verification, extract the release into an empty working
directory and run:

```sh
cd krishnan-k4-v2-full/package
./verify_all --log-dir ../verification-logs
```

This checks the actual proofs, not just their historical receipts. It uses the
pinned DRAT-trim source revision `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.
Its source SHA-256 is
`d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`.
Generation used CaDiCaL 1.9.5 via python-sat 1.9.dev15. Full version metadata,
raw proof hashes, source distributions, and licenses are in the released package.

## Archived Lean evidence and formal scope

Entry point:

<https://github.com/the-omega-institute/trureturing/blob/7ee4c64c220445cb8c8a3c304466dc47d39522a3/D5/S3/Combinatorics/GeneralizedPetersen/ZeroForcingThree.lean>

Full theorem namespace:
`D5.S3.Combinatorics.GeneralizedPetersen.ZeroForcingThree.result`.
It proves the literal claim `forall n, 13 <= n -> zeroForcingNumber (gp n 3) = 8`.
The graph uses the two layers on `Bool × Fin n`; `Black` is inductive closure
under the forcing rule. The source includes the general first-forcers theorem,
the n=13 fort argument, and the explicit upper bound, and imports the complete
ten-vertex boundary proof and finite checking modules.

The actual CI record is run 36224198057, job 108355461972 (`push / current`):

<https://github.com/the-omega-institute/trureturing/actions/runs/36224198057/job/108355461972>

It records `make current SEED_EXPORT=deferred`, a Lean-report stage, and completion
with exit zero. The checked merge was `5c70227110e9a197921571e05bca5b4fe2668aa7`,
with originating proof head `d0e27e959c167a5062b840f1ca34846969252065`.
The earlier link to job 108355019287 identified the tooling-build job instead.

`checks/lean-source-correspondence.json` records identical Git blob IDs for all
42 project modules in the final theorem's transitive import closure, plus the
three toolchain/dependency/Lake configuration files, at the proof head, CI merge,
and cited revision. Lean is 4.33.0 and Mathlib is
`db584cd6d46c92f209a44c0f1c829460d327499d` (v4.33.0).
Relevant historical log lines are in `checks/lean-historical-current-excerpt.log`.
This source-identity audit does not substitute for a rebuild or transitive axiom
audit. No archived final-theorem `#print axioms` output was found; that request
remains open and is explicitly disclosed in the paper. `checks/lean-provenance.md`
gives the exact query and command. No Lean or Lake executable was launched.
The paper makes no Lean-verification claim for k=4 or the k=3 table below n=13.

## Fresh released-archive verification for the referee revision

A new temporary extraction of the exact released ZIP (digest above) passed
`./verify_all --log-dir ../verification-logs`, including manifest checking,
all 100 regenerated CNF byte comparisons, semantic/fort/forcing/deletion checks,
checker compilation, proof-file hash checks, and all 100 proof replays. Each raw
checker output has the exact line `s VERIFIED`. The monitored invocation took 484.808 seconds (the driver reports 483.971 seconds).

The driver output is `checks/k4-referee-verify-all.log`; all raw outputs are
concatenated with case names in `checks/k4-referee-drat.log`.
`checks/k4-referee-validation.json` records the ZIP identity, original per-case
log hashes, combined log hash, completion, and resource measurements.
The sampled peak RSS of the verification process tree was 175,947,776 bytes,
with a watchdog threshold of 1,850,000,000 bytes; it was not triggered.
One substantive computation ran at a time, with no agents or parallel workers.

## Exact source archive and PDF

`build.py` first records the source digest and creates `arxiv-source.tar.gz` with
`main.tex` and six ancillary files: the C checker, expected output, checker
provenance, and three Lean provenance records. It then extracts the actual archive into an empty
temporary directory and compiles three times with PDFLaTeX, shell escape disabled.
It checks every archive member against its intended bytes, compiles and runs
the extracted C checker against its exact expected output, rejects final TeX log warnings,
overfull/underfull boxes, missing glyphs, and unresolved references, and checks
that no source input was read from the repository directory.

The final document is 13 pages. All 13 final rendered pages were visually inspected;
tables, boundary formulas, theorem statements, the complete forcing sequences,
bibliography, affiliations, and ORCID links are legible and unclipped. All fonts
are embedded Type 1 fonts. There are no external figures, bibliography files,
custom classes, or nonstandard packages. The final build's measured peak child
RSS was 58,638,336 bytes. `checks/build-validation.json` records exact final
source/archive/PDF hashes, checker-output comparison, and compiler identity; `SOURCE-MANIFEST.sha256` records
all seven archive members' hashes.
