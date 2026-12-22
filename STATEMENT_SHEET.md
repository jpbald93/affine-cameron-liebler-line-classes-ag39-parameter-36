# STATEMENT_SHEET — PaperACL36 (affine CL classes of AG(3,9), parameter 36)

Every printed numbered statement of `paper/PAPER.md` (v0.12) and what it rests on. The paper has no
Lean formalisation: "prose" means a proof in the paper; "computation" means a checked record in the
deposit (`VERIFICATION.md`, `RUNS.md`); "cited" means a statement taken from a named source.

| statement | form | rests on |
|---|---|---|
| Problem 1.1 | open question | the definition of a class of parameter 36 (Definition 2.1) |
| Definition 2.1 | definition | conditions (S1), (S2) |
| Lemma 2.2 | iff / uniqueness | prose proof; [DMSS20] index form (re-derivation, §8) |
| Lemma 2.3 | identity | prose proof; [DMSS20] index form (re-derivation, §8) |
| Lemma 2.4 | identity | prose proof (double counting line sums) |
| Lemma 2.5 | identity | prose proof; [DMSS20] index form (re-derivation, §8) |
| Lemma 2.6 | identity | prose proof; [DMSS20] index form (re-derivation, §8) |
| Lemma 2.7 | identity | prose proof; §8 names it as not seen elsewhere in this exact form |
| Lemma 2.8 | identities | prose proof |
| Lemma 2.9 | identity | prose proof |
| Lemma 2.10 | existence / closure | prose proof |
| Lemma 2.11 | equivalence | prose proof; cited [DMSS20, Theorems 3.2, 3.8] |
| Table 1 | list | the eight parameters of Theorem 3.1 with status |
| Theorem 3.1 | classification | prose proof; computation C7 (`spectrum_check.py`; 34 → 16 values); cited list [AG39B, §9]; trivial cases Theorem 3.2 |
| Theorem 3.2 | existence | prose (trivial classes); [AG39] for the two-weight (3,6) exclusion invoked in §1; §8 |
| Theorem 4.1 | structure | (1) Lemma 2.3; (2) Lemma 2.8; (3) computation C8 (`spectrum_check.py`, Table 2); (4) Lemma 2.9 |
| Lemma 4.2 | two-value case | prose proof from the moments; plane types 3, 6 |
| Remark 4.3 | reading | Lemma 2.11, Lemma 2.9, [AG39B, Lemma 2.3(c)] (parameter 37 of L ∪ Line(H∞)) |
| Lemma 5.1 | classification | cited [AG39B, Appendix A]; orbit counts re-checked C5 (`sym12.py`) |
| Proposition 5.2 | exclusion | prose proof (point reflection) |
| Corollary 5.3 | exclusion | prose (an order-4 square is a point reflection) |
| Proposition 5.4 | exclusion | prose proof (the half-turn diag(−1,−1,1)) |
| Theorem 5.5 | exclusion | Proposition 5.2, Corollary 5.3, Proposition 5.4; computation C3 for the SAT-certified half-turn (`homology`, row of Table 3); [AG39] for the two-weight regression C2; 10 classes open |
| Table 2 | list | computation C8 (`spectrum_check.py`, 12 moment-admissible multisets) |
| Table 3 | run table | records `RUNS.md`, `verification/results_h1.jsonl` / `results_h2.jsonl` |

Named unnumbered displays: (S1), (S2) in §1 (the defining equations of a class); the eight-parameter
table of §3 (Table 3.1 is unnumbered); the twelve profiles (Table 2); the twelve instances (Table 3).

Checks the sheet invokes: C0a gadget tests, C0b/C5 orbit counts (`sym12.py`), C1 controls (x = 40),
C2 two-weight regression 12/12, C3 general mode (2 decided, 10 not decided), C4 index model on the
x = 40 class, C6 cross-machine CNF identity, C7 spectrum, C8 profiles, C9 CP-SAT second model.
