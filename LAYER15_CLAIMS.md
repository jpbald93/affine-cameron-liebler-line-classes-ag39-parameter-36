# Layer 15 — claim by claim against the literature (from the gate)

The gate (`GATE.md`, at the deposit root) was recorded before the paper text was written: the searches are those of
14 December 2026 (a full-text web search that returned eight results, of which six were inspected and
are named in §8; arXiv listing pages; the bibliographies of [AG39B] and [CL8]); an addendum of
22 December 2026 accounts for the claims added by v0.10–v0.14. The 14 December searches read only the
abstract of [DMSS20]; its full text (arXiv:2002.02700) was read on 22 December 2026 in the layer-14
audit. Verdicts: EXISTS-FULL (the statement is in the literature), EXISTS-PARTIAL (related or partly
overlapping statements), NONE-FOUND (the searches did not find it), with the coverage limits repeated
below. The rows separate previously established results, elementary consequences, the paper's new
arguments, and its limited negative searches.

| statement / claim of the paper | kind | gate verdict | what the paper may say (and says) |
|---|---|---|---|
| Definition 2.1; Lemmas 2.2, 2.3, 2.5, 2.6 (index form) | established, re-derived | EXISTS-FULL ([DMSS20]: Definition 3.1, Theorem 3.2, Theorem 3.8, Theorem 4.1, Lemma 4.4) | cited as a re-derivation of [DMSS20]; §8 claims no priority for them |
| Lemma 2.4 (second moment) | elementary consequence | NONE-FOUND as printed for AG(3,9); an elementary double count of line sums | proved in prose; not named as new |
| Lemma 2.7 (plane second moment) | new argument (short) | NONE-FOUND in this exact form | §8 names it among the five statements not seen elsewhere |
| Lemma 2.8 (profiles) | elementary consequence | NONE-FOUND | proved in prose; not named as new |
| Lemma 2.9 (directions), Lemma 2.10 (complement) | established property + elementary index-form proof | the degree-at-infinity equivalence is [DMSS20, Theorem 3.2]; NONE-FOUND for the x-lines-per-direction and complement forms (elementary from the index form) | proved in prose; not named as new |
| Lemma 2.11 and the paragraph after it (projective completion and reverse identification) | established | EXISTS-FULL ([DMSS20, Theorems 3.2, 3.8]; weight form [AG39B, Lemma 2.1]) | stated as a re-derivation; the converse is quoted as the identification of the two definitions, not claimed |
| Theorem 3.1 (eight-value spectrum) | new argument + cited list | NONE-FOUND for the affine spectrum (addendum); its second step is the cited projective list of [AG39B, §9] | §8/§9 state the list is cited, not re-derived; the paper's own contribution is the elementary residue/moment step (34 → 18 values: Lemmas 2.3, 2.4, 2.8) combined with the cited list (18 → 8); no priority claimed |
| Theorem 3.2 (parameters realised) | trivial classes + earlier search | trivial values elementary; 40 from the earlier cyclic searches (the witness `cubes/x40_full.json.gz`, check C4); 41 by complement | stated from the earlier searches; no priority claimed |
| Theorem 4.1(1), (2), (4) | elementary consequences | NONE-FOUND as a package | proved in prose |
| Theorem 4.1(3), Table 2 (twelve profiles; moment-admissible) | new enumeration | NONE-FOUND | §8 names the twelve profiles among the five statements not seen elsewhere; elementary proof in the text, C8 agrees |
| Lemma 4.2 (two-value case) | elementary consequence | [AG39] for the nonexistence of (3,6) sets invoked in §1; the two-value lemma itself is elementary | proved in prose; not claimed as new |
| Remark 4.3 (projective reading; parameter 37 of L ∪ Line(H∞)) | established | EXISTS-FULL ([DMSS20, Theorem 3.2]; [AG39B, Lemma 2.3(c)]) | cited; conditional construction of parameter 37, nothing more |
| Lemma 5.1 (twelve prime-order classes) | established | EXISTS-FULL ([AG39B, Appendix A]) | cited; completeness not re-derived, the orbit counts, orders and fixed points are re-checked here (C5) |
| Proposition 5.2 (point reflection) | new argument / quoted | NONE-FOUND in the literature; the argument is Proposition 1 of the working note [step3] | stated with its prose proof and the attribution to [step3] |
| Proposition 5.3 (half-turn, diag(−1,−1,1)) | new argument | NONE-FOUND (addendum: original hand argument) | proved in prose; not claimed as first-ness |
| Corollary 5.4 (restricted order-4 corollary) | elementary consequence | none needed | proved from Propositions 5.2 and 5.3; explicitly restricted (there is no unrestricted order-4 claim) |
| Theorem 5.5 (symmetry reduction) | new argument | NONE-FOUND | §8 names Theorem 5.5 among the five statements not seen elsewhere; §5/§7 state the ten undecided classes. Its two-weight regression C2 is a consequence of [AG39] restricted to classes invariant under a prime-order subgroup (equivalently, whose stabiliser contains one); it does not re-derive [AG39]'s theorem, which makes no symmetry assumption and whose classes may have trivial stabiliser |
| Problem 1.1 (existence at 36) | open question | open | stated as open; no claim |
| Campaigns 1 and 2 (0 of 10 decided) | computation | no literature claim | verification record only; no mathematical claim |
| C9 `ord13` INFEASIBLE | uncertified solver answer | not a claim | reported, not used |

The paper's "what is new" sentence (§8) names exactly five statements as not seen elsewhere: the affine
spectrum of Theorem 3.1, the per-plane second moment of Lemma 2.7 in this exact form, the twelve
profiles of Theorem 4.1(3), Proposition 5.3 (the half-turn exclusion), and Theorem 5.5.

Searches actually run (recorded in `GATE.md`): the queries `"affine" "Cameron-Liebler" line
class AG(3,9) parameter 36 two-intersection set` (eight results returned; six inspected and named in §8:
[DMSS20], [DI21], [Ih24], Rodgers, Feng and the CDC 2021 talk of Mannaert), `Cameron–Liebler line
classes AG(3,q)` and `Švob Cameron–Liebler line classes AG(3,q) Finite Fields Applications 2020`;
arXiv listing pages for 2002.02700, 2411.16288, 1406.6526; the bibliographies of [AG39B] and [CL8]
entry by entry. Coverage limits: a snippet search cannot see a result inside a paper on a
different space, a thesis, or an unindexed paper; the Tallini Scafati papers of 1981–82 were not
accessible; no claim of first-ness is made anywhere in the paper. The searches read the abstract of
[DMSS20] only; the full text was read on 22 December 2026 in the layer-14 audit (it confirms Definition
3.1, Theorems 3.2, 3.8, 4.1 and Lemma 4.4 as the source of the index form), which does not change the
14 December verdict.
