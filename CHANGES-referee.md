# Referee report: disposition

14 October 2026. Report: `../oracle/answer.txt` (Oracle GPT Pro), recommendation
**minor revision**, with no mathematical error reported. This revision changes
attribution and verification documentation, not theorem statements or proofs.
The referee's independent checks are not represented as checks run by us.

| Item | Action / rejected with reason |
| --- | --- |
| 1. Earlier general upper bound | **Applied.** Introduction and bibliography credit Alameda et al. (2018), Theorem 2.2. The 2020 paper is described as another proof, citing its Theorem 2.2 and explicit acknowledgment in Remark 2.4. Both actual papers were read. Section 3 also identifies the 2020 construction used for k=4. |
| 2. Earlier small k=3 values | **Applied.** Introduction, discussion after Theorem 1.1, Section 6, and bibliography credit Bjorkman et al., arXiv:2508.02564v1, Proposition 4.5/Table 1, for n=7..11. The ell=0 column is exactly 6,6,6,8,7, and the source defines Z^(0)=Z. Krishnan retains credit for n=12, Proposition 4, and Conjecture 5. |
| 3. Fort and fort-cover attribution | **Applied with source-qualified historical credit.** Sections 2 and 5.2 cite Brimkov–Fast–Hicks, Theorem 8 and Section 4.3, whose actual preprint was read. Their Section 2 explicitly credits Fast–Hicks with the fort definition; the manuscript says this is the credit given by that source. Fast–Hicks bibliographic metadata was verified against the publisher-deposited Crossref record. Direct full-text access to Fast–Hicks failed, so no theorem or exact locator in that paper is asserted on the referee's authority. The self-contained fort proof is retained and the graph-specific specialization is identified. |
| 4. Exact standalone k=3 checker | **Applied.** Section 7.1 identifies `arxiv/checks/check_k3.c` at `1185c86e22634f0b427cb6db40cc93b39ae26680`, its source-archive path, compile/run command, expected counts, and final success line. Because the manuscript branch is local and this task forbids pushing, no unresolvable public link is offered as an available artifact. Instead the actual checker, expected output, full revision, and digest are included in `anc/` in the source archive. The checker extracted from the delivered archive was compiled and run, with output matching the archived log. Section 7.3 identifies this access route. |
| 5a. Exact Lean build record and command | **Applied and corrected.** The old job link was to `push / build`, the tooling-build job. Section 7.2 now links run 36224198057, job 108355461972 (`push / current`), recording `make current SEED_EXPORT=deferred`, its Lean-report stage, and exit zero. The actual CI checkout was merge `5c70227110e9a197921571e05bca5b4fe2668aa7`, with proof head `d0e27e959c167a5062b840f1ca34846969252065`; the text no longer presents the proof head as the exact checkout. Relevant archived log lines accompany the source archive. |
| 5b. Dependency and exact source correspondence | **Applied.** Lean 4.33.0 and Mathlib `db584cd6d46c92f209a44c0f1c829460d327499d` are identified. Recursive inspection of imports found 42 project Lean modules. All their Git blob IDs, plus those for `lean-toolchain`, `lake-manifest.json`, and `lakefile.toml`, agree at the proof head, actual CI merge, and cited `7ee4c64c220445cb8c8a3c304466dc47d39522a3`. `lean-source-correspondence.json` records all 45 file identities and external imports. No upstream files were changed. |
| 5c. Output of `#print axioms` for the final theorem | **Not supplied; remains open. Rejected: substituting an inferred axiom list or a CI success status for actual output.** No final-theorem output was found in the archived run log or available manuscript records; the run's downloadable artifacts are no longer listed. No Lean machine has been selected in this session, and no new Lean execution was undertaken under the requested sequential, below-2-GB constraints. Section 7.2 explicitly states that no transitive axiom audit is claimed. `anc/lean-provenance.md` gives the fully qualified final theorem and exact query/command to obtain the missing record. This referee request is not marked satisfied. |
| 5d. Formal scope | **Applied.** Abstract and Section 7.2 specify the k=3 stabilization statement for n>=13. The table for n<13 is covered by separate finite computations. The k=4 theorem uses the mathematical reduction and DRAT checks, with Lean formalization remaining future work. |
| 6. Routine released-archive `verify_all` validation | **Applied.** A fresh extraction of the released `v2-full` ZIP, SHA-256 `230209fec1e20eddfc3c69ddd11989eef60ef9454332b6a7394d9999be8ae146`, passed manifest checking, regeneration and byte comparison of all 100 CNFs, semantic/fort/forcing/deletion checks, checker compilation, raw proof identity checks, and all 100 DRAT checks with exact `s VERIFIED` lines. No SAT search was regenerated. Section 7.1 now distinguishes this fresh revision-stage replay from the original manuscript's reuse of archived evidence. |
| 7. Rebuild and delivery | **Applied.** Rebuilt `preprint.pdf` (13 pages) and `arxiv-source.tar.gz`. The archive was extracted into an empty temporary directory, all seven member identities checked, the extracted C checker run, and the TeX compiled three times with shell escape disabled. No warnings, bad boxes, missing glyphs, or unresolved references. All 13 pages were rendered and visually inspected; fonts are embedded. |
| 8. Computer-free k=4 proof or Lean formalization | **No change required.** The referee explicitly does not require either for acceptance. No new theorem proof, SAT search, formal build, or upstream modification was introduced. |

## Source verification

Exact source locations, claims, and downloaded-source hashes are recorded in
`arxiv/checks/bibliography-validation.md`. In particular, no priority statement
was adopted solely from the referee report. The Fast–Hicks historical credit is
explicitly reported through the source that was actually inspected.

## Verification receipts and resources

- `arxiv/checks/k4-referee-verify-all.log`: fresh complete driver output.
- `arxiv/checks/k4-referee-drat.log`: all 100 raw checker outputs, with case names.
- `arxiv/checks/k4-referee-validation.json`: release identity, log hashes,
  100 exact successes, 484.808-second elapsed time, and resource measurements.
- `arxiv/checks/build-validation.json`: final source/archive/PDF hashes,
  isolated compile result, and extracted-checker output comparison.
- `arxiv/SOURCE-MANIFEST.sha256`: all seven source-archive member hashes.

One substantive computation ran at a time. No agents or parallel workers were
used. The DRAT replay's sampled maximum process-tree RSS was **175,947,776 bytes**;
a watchdog would terminate it at 1,850,000,000 bytes. The final package build's
peak child RSS was **58,638,336 bytes**; rendering used **22,577,152 bytes**.
All were below 2 GB. No Lean or Lake executable was launched.

The final revision is committed locally on `arxiv-preprint` using the global Git
identity. Nothing is pushed, submitted, emailed, or placed in Mail by this task.
The outstanding final-theorem axiom record must not be described as completed.
