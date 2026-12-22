# Layer 14 — restatement audit (statement by statement, paper against its sources)

The audit asks, for every numbered statement: does the paper state what the source (or the prose
proof, or the deposited check) establishes, with the same hypotheses and the same conclusion? This
paper has no Lean file; its sources are [DMSS20] (full text read on 22 December 2026: Definition
3.1, Theorems 3.2, 3.8, 4.1, Lemma 4.4), [AG39B] (Appendix A, §9, Lemma 2.1, Lemma 2.3(c)), the
step-3 working note [step3] (Proposition 1), and the prose proofs and records of the paper itself.
Rows marked **S** are the source statement; rows marked **C** are the comparison with the paper's
printed sentence. Only substantive differences or checks are listed.

| statement | audit |
|---|---|
| Definition 2.1, (S1), (S2) | S (definition): a class is a line set L with a function k on points with line sums 9y and total 9x. C: same; the paper prints (S1), (S2) and says k is integer-valued on the 729 points. No hypothesis dropped. |
| Lemma 2.2 | S: index determined by L (index form, [DMSS20]). C: same; proof by the 91-line double count and 90U = −729U; no hidden hypothesis on x. |
| Lemma 2.3 | S: degree u_P = x + 10k_P and |L| = 91x ([DMSS20]). C: same; proof printed. |
| Lemma 2.4 | S (proved in the paper): sum k² = 9x(91−x)/10 by counting squared line sums. C: same. |
| Lemma 2.5 | S: for a plane σ, sum_{P∈σ} k_P = 9j_σ with j_σ class lines per direction, 0 ≤ j_σ ≤ 9, 10j_σ class lines ([DMSS20]). C: same. |
| Lemma 2.6 | S: flag identity, k_P + j_σ class lines of σ through P, 0 ≤ k_P + j_σ ≤ 10 ([DMSS20]). C: same. |
| Lemma 2.7 | S (proved in the paper): plane second moment 9j_σ(10−j_σ). C: same; §8 names it as not seen elsewhere in this exact form. |
| Lemma 2.8 | S (proved in the paper): sum j_i = x, sum j_i² = x(x+9)/10 for a parallel class. C: same; proof from Lemmas 2.5, 2.6. |
| Lemma 2.9 | S (proved in the paper): every direction carries x class lines; equivalently degree x on the plane at infinity. C: same; the equivalence is asserted as the projective completion reading, no hypothesis dropped. |
| Lemma 2.10 | S (proved in the paper): complement (1−k, complement of L) has parameter 81−x. C: same; note x is the parameter and the total of k is 9x. |
| Lemma 2.11 | S ([DMSS20, Theorem 3.2, Theorem 3.8; AG39B, Lemma 2.1]): an affine class is a class of PG(3,q) of the same parameter, disjoint from the lines at infinity, and conversely. C: the paper gives the weights k_P/9 on affine points and 0 on H∞ and the line-sum check in one paragraph; same hypotheses. |
| Lemma 4.2 | S (proved in the paper): two-value case at x = 36 gives k ∈ {−1,2}, 351/378 points, line intersections 3 or 6, plane types 3 or 6. C: same; the moment equation 22 − 4(a+b) + 9ab = 0 and the box leave only (−1,2), checked. |
| Theorem 3.1 | S: the spectrum {0,1,36,40,41,45,80,81}. C: the second step quotes the projective list of [AG39B, §9] (`y` or `82−y` in {26,30,32,36,37,40,41}) and applies [DMSS20, Cor. 4.3] and [DMSS20, Lemma 3.7]; the residue/moment filter 34 → 16 is the paper's own computation C7; 56 fails because 81−56 = 25 is not in the list. Checked: the list as printed in §9 of [AG39B] is the list used; no extra element is claimed. |
| Theorem 3.2 | S: the trivial classes give 0, 1, 80, 81; 40 and 41 are the affine two-intersection classes of the earlier searches. C: same; the proof is prose and cites [AG39] only through the two-weight exclusion, not here. |
| Theorem 4.1(1) | S: from Lemma 2.3 with x = 36 and 0 ≤ u_P ≤ 91. C: same. |
| Theorem 4.1(2) | S: from Lemma 2.8, no j_i = 0 or ≥ 8. C: same; the checked cases j = 0, 8, 9, 10 are the only possibilities since sum j_i = 36. |
| Theorem 4.1(3) | S: enumeration of nine-tuples with sum 36 and sum of squares 162. C: C8 (`spectrum_check.json`, 12 multisets; the recorded output agrees with Table 2). |
| Theorem 4.1(4) | S: Lemma 2.9. C: same, reading the nine planes of a parallel class. |
| Remark 4.3 | S: projective reading of Lemma 2.9. C: same; explicitly not the weight form of [AG39B, Lemma 2.2]; no claim on parameter 37. |
| Lemma 5.1 | S ([AG39B, Appendix A]): twelve conjugacy classes of prime-order subgroups of AΓL(3,9), with orbit counts. C: maps and counts agree with the Appendix A list; recomputed by C5 (`sym12.py`, 12/12). One discrepancy of labels is recorded in §5 and in `RUNS.md` (the runbook's two involution rows carry the other's counts; the paper uses the maps of `sym12.py`). |
| Proposition 5.2 | S (step-3 report, Proposition 1): no class of parameter 36 is invariant under a point reflection, nor under a collineation with a point reflection among its powers. C: the paper states the point reflection; the order-4 consequence is Corollary 5.3 (same as the step-3 sentence). Proof identical. |
| Corollary 5.3 | S: an order-4 element has a point reflection as its square. C: same, with the example v ↦ ω¹⁸²v (squares to −1). |
| Proposition 5.4 | S (paper's own): no class invariant under diag(−1,−1,1) (axis a line, −1 on a complementary direction plane). C: same. The bound j_σ ∈ [1,7] is Theorem 4.1(2); the index range Theorem 4.1(1); the parity argument is the paper's. |
| Theorem 5.5 | S: the twelve conjugacy classes of Lemma 5.1 are reduced to the decided ones; the SAT-certified class is `homology` = diag(−1,−1,1) (the half-turn), by the row `homology` of Table 3 and C3; the ten other maps remain open. C: the paper states exactly this and no more; the two-weight regression is C2 (12/12) and [AG39]'s theorem. |
| Problem 1.1 / Problem 6.1 | open question; the two printings are deliberately identical in content. |
| Table 2 | S: C8 output; agreement checked row by row (12 multisets). |
| Table 3 | S: `RUNS.md` and `verification/results_h1.jsonl` / `results_h2.jsonl`; the table was checked against the records (vars, clauses, solve times, proof MB, VERIFIED flags, state, generator). |

Two statements were recomputed here rather than taken on trust: the 34 → 16 residue/moment filter of
Theorem 3.1 (C7 output and the `spectrum_check.json` list of 16 values) and the two-value claim in §3
(the moment sums at x = 36 give k ∈ {−1,2} as the only two-value solution). The q = 9 enumeration of
Theorem 4.1(3) is the C8 output.

What the audit does not cover: the published inputs [DMSS20], [AG39], [AG39B] themselves are taken as
printed (each carries its own verification record); their full texts were not re-read here beyond the
sentences recorded in `GATE.md` and the Appendix A list. The step-3 report is a working note, not a
published paper; its Proposition 1 is the only statement of it that the paper reprints.
