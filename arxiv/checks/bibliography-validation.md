# Bibliographic claim checks, 14 October 2026

The referee report located candidate references. The following checks used the
actual articles/preprints or expressly identified metadata/secondary sources.
PDF copies are working evidence, not redistributed in this repository.

| Reference | Actual source inspected | Supported manuscript claim |
| --- | --- | --- |
| Alameda et al. (2018) | [Author-hosted published PDF](https://derekyoungmath.github.io/files/MR3760976.pdf), title page and printed p. 58 (PDF p. 3), Theorem 2.2; DOI 10.1515/spma-2018-0006 | The theorem states Z(P(n,k)) <= 2k+2. Full eight-author byline, Special Matrices 6 (2018), 56–67 verified on the PDF. It precedes the 2020 proof. |
| Rashidi–Shajareh Poursalavati–Tavakkoli (2020) | [Published paper](https://doi.org/10.13069/jacodesmath.729465), printed p. 185, Theorem 2.2 and Remark 2.4; title page | Theorem 2.2 gives another proof of the bound; Remark 2.4 explicitly acknowledges the earlier paper. The construction starts with 2k+2 consecutive outer vertices. No disputed uniform lower bound is imported. |
| Bjorkman et al. (2025) | [arXiv:2508.02564v1 PDF](https://arxiv.org/pdf/2508.02564v1), p. 2 and p. 13, Proposition 4.5/Table 1; title page | The source identifies Z^(0)=Z. For k=3, the ell=0 column at n=7,8,9,10,11 is 6,6,6,8,7. These five entries are the claims used; no larger-n conclusion from this paper is adopted. Six-author byline includes Ryan Moruzzi Jr. |
| Brimkov–Fast–Hicks | [arXiv:1704.02065v3 PDF](https://arxiv.org/pdf/1704.02065v3), p. 4 (Section 2), pp. 16–17 (Theorem 8), p. 21 (Section 4.3) | Section 2 defines forts and explicitly credits Fast and Hicks. Theorem 8 identifies the all-fort covering optimum with Z(G), proving both directions. Section 4.3 requires an initially forcing vertex and all but one of its neighbors in the seed set. These support the general-method attribution, not a claim that our graph-specific certificates appear there. Published metadata: European Journal of Operational Research 273 (2019), 889–903, DOI 10.1016/j.ejor.2018.09.030, checked against the publisher-deposited Crossref record. |
| Fast–Hicks (2018) | [Publisher-deposited bibliographic record](https://api.crossref.org/works/10.1016/j.dam.2018.05.002); historical credit checked in Brimkov–Fast–Hicks, Section 2 | Authors, title, journal, year, volume 250, pages 215–226, and DOI are verified metadata. Direct publisher full text was inaccessible (403/429), and the author-site attempts did not yield the article. The manuscript therefore reports the attribution through the inspected Brimkov–Fast–Hicks source, and does not assert an independently inspected theorem or locator in Fast–Hicks. |
| Krishnan (2026) | [arXiv:2607.19412v1 PDF](https://arxiv.org/pdf/2607.19412v1), Proposition 3, Proposition 4, Table 1, Conjecture 5, Section 5; downloaded TeX also available from the initial manuscript audit | n=12 correction; explicit eight-consecutive-outer-vertex construction for n>=9; equality conjecture for n>=13; computed table through n=20. Section 5 asks about general k>=4 and gives no separate numbered k=4 threshold-eighteen conjecture. |
| Sinz (2005) | [Author-hosted PDF](https://www.carstensinz.de/papers/CP-2005.pdf), Section 2 and Theorem 1 | Sequential-counter CNF cardinality encoding. The manuscript separately proves the optimized-grid argument for the actual package; it does not attribute that exact grid verbatim to Sinz. |
| DRAT-trim and k=4 package | Released v2-full archive, its VERSIONS.json, checker source, all proof inputs, and fresh verification | Package authors/version and DRAT revision/source hash match the actual files. The released archive was freshly verified; see k4-referee-validation.json. |
| Lean development | Revision-pinned source and transitive project imports, pinned manifest/toolchain, and the historical CI current-job record | The theorem's literal stabilization statement, definitions, exact source correspondence, and archived CI result. No final-theorem axiom list is asserted. See lean-provenance.md and lean-source-correspondence.json. |

## Downloaded PDF identities (SHA-256)

- Alameda et al.: `ef02b2e65d92125b2fc3e0806613d3ac932aca37eb147b24c37984fb6107b49e`
- Bjorkman et al.: `ccfeee8ccdb58e7ef4ac9c43c68d39163f2622178c8623fd73cfe00763be3e01`
- Brimkov–Fast–Hicks: `b418bad89778d691196f4a451e430be1b5c9449d7769376053ba98cc55662dda`
- Krishnan: `acf5cbc3b5a42e730e2062cebbdcafb14b2a09ddbefad8794cb750ebd24fa828`
- Rashidi et al.: `401c91b41a7db000f13faa88fb4c2e0cfdafd0b0b23f7a7e61fe0cd6cd87ab4e`
- Sinz: `36895bcb559c7f3d61f50e7294a8c8999c5a79a0ed95422181f45b91bb9d578f`
