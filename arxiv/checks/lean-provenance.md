# Lean provenance and remaining axiom-record gap

The final theorem is
`D5.S3.Combinatorics.GeneralizedPetersen.ZeroForcingThree.result`.
It states `forall n, 13 <= n -> zeroForcingNumber (gp n 3) = 8`.
It does not cover the k=3 table below n=13 or the k=4 theorem.

Source: https://github.com/the-omega-institute/trureturing/blob/7ee4c64c220445cb8c8a3c304466dc47d39522a3/D5/S3/Combinatorics/GeneralizedPetersen/ZeroForcingThree.lean

- Cited revision: `7ee4c64c220445cb8c8a3c304466dc47d39522a3`.
- Originating proof head: `d0e27e959c167a5062b840f1ca34846969252065`.
- Actual historical CI checkout: merge `5c70227110e9a197921571e05bca5b4fe2668aa7`.
- Lean: `leanprover/lean4:v4.33.0`.
- Mathlib: `db584cd6d46c92f209a44c0f1c829460d327499d` (v4.33.0).
- Relevant CI job: https://github.com/the-omega-institute/trureturing/actions/runs/36224198057/job/108355461972
- Command recorded in that job: `make current SEED_EXPORT=deferred`.
- Recorded result: `CI_RESULT stage=current status=completed exit=0 steps=4`.

`lean-source-correspondence.json` gives the Git blob IDs of the final module
and every transitive project import (42 Lean modules), plus `lean-toolchain`,
`lake-manifest.json`, and `lakefile.toml`. All 45 identities agree at all three
revisions. The traversal stops at the explicitly listed Mathlib imports; the
identical manifest pins Mathlib and its dependencies. This is a source identity
check, not a rebuild or an axiom audit. GitHub's tree API supplied the merge
identities; the other two were read with `git show`/`git rev-parse` from existing
objects, without checking out or executing that repository.

`lean-historical-current-excerpt.log` contains relevant lines from the archived
GitHub run log, including the candidate and head revisions, exact command,
Lean-report stage, and successful completion. The earlier manuscript linked
job 108355019287 (`push / build`), which builds the CI tooling. The corrected
link above identifies `push / current`, which includes the Lean-report stage.
The public job status was rechecked on 14 October 2026. The run's downloadable
artifacts are no longer listed by the GitHub artifacts API.

## Missing final-theorem axiom output

No `#print axioms` output for the final theorem was found in the archived run
log or available manuscript evidence. No list is inferred from source inspection,
from a related theorem's output, or from a green CI status. No Lean or Lake was
launched for this revision. A fresh Lean validation machine has not been selected
in this session, and an unrestricted build would also conflict with the single
computation / below-2-GB task constraint.

To obtain the missing record on an appropriately selected machine with the
pinned dependencies and built imports, save the following as `Audit.lean`:

```lean
import D5.S3.Combinatorics.GeneralizedPetersen.ZeroForcingThree
#print axioms D5.S3.Combinatorics.GeneralizedPetersen.ZeroForcingThree.result
```

Then run, from the pinned project environment:

```sh
lake env lean Audit.lean
```

This is a reproduction instruction, not a command run in this task, and no
expected axiom list is asserted. The missing output remains an artifact-validation
item for publication; it does not change the ordinary computer-assisted proof
presented in the paper.
