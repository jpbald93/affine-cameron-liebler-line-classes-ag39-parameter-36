# STATEMENT_SHEET — PaperACL36 (affine CL classes of AG(3,9), parameter 36)

Every printed numbered statement of `paper/PAPER.md` (v0.14): 22 numbered items (Problem 1.1;
Definition 2.1; Lemmas 2.2–2.11; Theorems 3.1, 3.2; Theorem 4.1, Lemma 4.2, Remark 4.3; Lemma 5.1,
Proposition 5.2, Proposition 5.3, Corollary 5.4, Theorem 5.5) plus Tables 1–3. The paper has no Lean
formalisation. The "proof / source" column gives what a statement rests on mathematically; the last
column lists a deposited check that corroborates it, if any — a check is not a premise of a theorem
unless named in the proof column.

| statement | kind | proof / source | corroborating check |
|---|---|---|---|
| Problem 1.1 | open question | Definition 2.1 (parameter 36) | — |
| Definition 2.1 | definition | (S1), (S2); the spread form of [DMSS20, Definition 3.1] describes the same classes (§2 paragraph after Lemma 2.11) | — |
| Lemma 2.2 | uniqueness | prose proof (91-line double count); index form re-derived from [DMSS20] (§8) | — |
| Lemma 2.3 | identity | prose proof; index form of [DMSS20] (§8) | C4 |
| Lemma 2.4 | identity | prose proof (squared line sums) | C4 |
| Lemma 2.5 | identity | prose proof; index form of [DMSS20] (§8) | C4 |
| Lemma 2.6 | identity | prose proof; index form of [DMSS20] (§8) | C4 (flag bounds only) |
| Lemma 2.7 | identity | prose proof | C4; §8 names it not seen elsewhere in this form |
| Lemma 2.8 | identities | prose proof from Lemma 2.5 and (S2) (first moment) and Lemmas 2.4 and 2.7 (second moment) | C4 |
| Lemma 2.9 | identity | prose proof from (S1) | — |
| Lemma 2.10 | closure | prose proof | — |
| Lemma 2.11 | implication (forward): affine class → projective class of the same parameter | prose proof; weight form [AG39B, Lemma 2.1]. The reverse identification is the unnumbered paragraph after the proof, citing [DMSS20, Theorem 3.2 and Lemma 4.4]; it is not part of the lemma | — |
| Table 1 | list | Theorem 3.1 with the status of each parameter (Theorem 3.2, Problem 1.1) | — |
| Theorem 3.1 | classification | Lemma 2.3 (box), Lemma 2.4 (mod 10), Lemma 2.8 (mod 20), Lemma 2.10, Lemma 2.11, Theorem 3.2 (trivial values), cited [AG39B, §9] | C7: separate moment-feasibility observation, not a premise |
| Theorem 3.2 | existence | trivial classes (prose), Lemma 2.10, the known class of parameter 40 in `cubes/x40_full.json.gz` (proved in C4) | C4 |
| Theorem 4.1 | structure | (1) Lemma 2.3 with 0 ≤ u_P ≤ 91; (2) Lemma 2.8; (3) the elementary enumeration in the proof from Lemma 2.8 (d_i = j_i − 4), not a machine count; (4) Lemma 2.9 | C8 agrees with the twelve multisets of Table 2 |
| Lemma 4.2 | two-value case | prose proof from (S2), Lemma 2.4, Lemma 2.5, Lemma 2.7 and Theorem 4.1(1) | — |
| Remark 4.3 | projective reading | Lemma 2.11, Lemma 2.9, [AG39B, Lemma 2.3(c)] (conditional parameter-37 construction L ∪ Line(H∞)) | — |
| Lemma 5.1 | classification (cited) | [AG39B, Appendix A] supplies the twelve conjugacy classes and the listed maps (completeness cited, not re-derived); the implementation is `sym12.py` | C5/C0b re-check order, fixed points and orbit counts |
| Proposition 5.2 | exclusion (point reflection) | prose proof; the argument is Proposition 1 of [step3] | C3 `neg` agrees (not needed) |
| Proposition 5.3 | exclusion (half-turn diag(−1,−1,1)) | prose proof | C3 `homology` agrees (not needed) |
| Corollary 5.4 | exclusion (order-4 elements whose square is a point reflection or a conjugate of diag(−1,−1,1)) | Propositions 5.2 and 5.3 | — |
| Theorem 5.5 | symmetry reduction | Lemma 5.1 (prime-order subgroups; completeness cited), Propositions 5.2 and 5.3; the other ten classes are undecided | C3 corroborates the two decided rows only; C2 two-value regression is not used |
| Table 2 | list | Theorem 4.1(3) enumeration | C8 |
| Table 3 | run table | `RUNS.md`, `verification/results_h1.jsonl`, `verification/results_h2.jsonl` | — |

Named unnumbered displays: (S1) and (S2) in §1 (the defining equations of a class).

Checks the paper invokes: C0a gadget tests; C0b/C5 orbit counts, orders and fixed points (`sym12.py`);
C1 controls (x = 40 fixed line vector and one bit changed); C2 two-value regression (12/12 on each
machine, one checked proof per class); C3 general mode (two certified UNSAT, ten unresolved by SAT);
C4 index model on the x = 40 class; C6 cross-host CNF identity (paired SHA-256 in
`verification/cnf_sha256.txt`); C7 moment-feasibility observation (not used in a proof); C8 profiles;
C9 CP-SAT second model (uncertified, not used).

The numbers used in the paper are entries of the deposited records, except the measurements expressly
quoted from [step3] (marked as such). No numbered statement is stated in Lean or checked by a Lean kernel.
