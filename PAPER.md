# Affine Cameron–Liebler line classes of AG(3,9) with parameter 36: the index form, the structure, and the symmetry question

*Draft v0.14 — 2026-12-22. v0.14 applies the second external review (the Astra 6.3 pass) of the final text: the layer records (blind restatement, restatement audit, claim table, statement sheet, review triage) are regenerated from this text; the campaign-1 coverage is corrected to the fourteen stopped records (seven class runs on each machine); the instance hashes are located in `verification/cnf_sha256.txt`; the determinism wording is narrowed to 'the second host supplied no additional seed'; Theorem 3.1 is proved from Lemma 2.8 without the CP-SAT moment filter (C7 stays as a separate observation); the elementary enumeration behind the twelve profiles and the reverse identification with the spread definition of [DMSS20] are added; the order-4 corollary is restated after the half-turn proposition (now Proposition 5.3 and Corollary 5.4); the orbit-quotient wording, the MiB units, the abstract's cube-search sentence and the review sequence are corrected; and the paper prints its repository locator. v0.13 applied the first review round (layer 12): the projective-completion lemma and its consequence for the spectrum, the corrected order-4 corollary, the two-value lemma, the second-model (C9) record, the actual coverage of the first campaign, the renumbering of the statements, the corrected profile tuple and the small slips. v0.11 records the second search campaign (new seeds on both machines, 15–22 December 2026, 0 of 10 decided, stopped by the author's decision) and replaces the machine names by h1 and h2; v0.10 folded runbook v2 in (the spectrum narrowed to its eight values, the half-turn proof added, the text retargeted as Section 12 of the journal version of [AG39B]). The index form is proved from the definition, the parameter 36 structure is §4, the symmetry exclusions are §5, and the verification records are §7. No Lean formalisation.*

## Abstract

A Cameron–Liebler line class of the affine space AG(3,9) is a set L of affine lines with an integer function k on the points such that every line carries a k-sum of 0 or 9 and the total of k is 9x; x is the parameter. We develop the index form of these classes — degrees, second moments, plane types, flag identities and the profile condition on each parallel class — and use it to determine the necessary structure of the parameter 36 case: the indices lie between −3 and 5, every affine plane carries between ten and seventy class lines, the plane types lie between 1 and 7 and the nine types of a parallel class form one of twelve admissible multisets, and every direction carries exactly 36 class lines. Conditional on the cited projective parameter list, the parameter is pinned down to eight values, x ∈ {0, 1, 36, 40, 41, 45, 80, 81}. We then reduce the symmetry question to twelve finite instances, one per conjugacy class of subgroups of prime order of AΓL(3,9): the point reflection and the half-turn diag(−1,−1,1) are excluded by hand and each also by a satisfiability proof checked by drat-trim and by the LRAT checker cake_lpr, and the other ten are recorded, with their sizes and hashes, as not decided: two campaigns — one of 20 hours (seven instances on each machine, same seed) and one of seven days with new seeds on both machines — decided none of the ten general-mode instances. Computational counts of this paper are machine records in the deposit; counts quoted from the step-3 note are marked, and the other counts are proved by hand. The existence of a class with parameter 36 is not decided here and is stated as an open problem; the cube-level probes tried at small budgets decided none of the cubes.

## 1. Introduction

Let q = 9 and let AG(3,9) be the affine space of dimension three over GF(9): 729 points, 7371 lines, 819 planes and 91 directions. A *Cameron–Liebler line class* of AG(3,9) with parameter x is a set L of affine lines together with an integer function k on the points such that

```
(S1)  sum over the nine points P of l of k_P = 9 y_l      for every line l, where y_l = 1 if l is in L and 0 otherwise,
(S2)  sum over the 729 points P of k_P = 9 x.
```

The function k is determined by L (Lemma 2.2), and the class property is the assertion that every line carries a k-sum of 0 or 9. The point of the definition is that it makes the affine analogue of the Cameron–Liebler condition exact at the level of integers: a point P then has degree u_P = x + 10 k_P, where the degree is the number of class lines through P (Lemma 2.3), and the index k_P may be negative. The definition is the index form of the affine Cameron–Liebler line classes of [DMSS20]: their Definition 3.1 uses line spreads, Theorem 3.2 puts an affine class in PG(3,q) with the same parameter, and Lemma 4.4 gives the congruences from which the integer index is read.

The interest in the parameter 36 is twofold. It is the parameter of a set of type (3,6) in AG(3,9): if X is a set of 351 points meeting every affine line in 3 or 6 points, then its 3276 heavy lines form a class with parameter 36 and k_P = −1 for P ∉ X, k_P = 2 for P ∈ X. By the theorem of [AG39] no such set exists, so that particular family of classes is empty; but the definition above does not require k to take two values, and the question whether *any* class with parameter 36 exists is open. By Lemma 2.11 a class with parameter 36 in AG(3,9) is a class of PG(3,9) with parameter 36 that contains no line at infinity; the affine question is a special case of the projective question at parameters 36 and 37 and does not settle it.

This paper does three things.

1. It develops the index form (§2): the degree formula, the second-moment identity, the plane type j_σ and its per-plane second moment, the flag identity k_P + j_σ, and the profile condition that the nine plane types of a parallel class satisfy sum j = x and sum j² = x(x+9)/10. These are the lemmas on which the encodings of [step3] rest; here they are proved, because the encodings are only as sound as they are.
2. It describes the parameter 36 case structurally (§4): indices in [−3,5], no plane without class lines, plane types in [1,7], twelve admissible profiles, and exactly 36 class lines in every direction.
3. It reduces the symmetry question to twelve instances (§5): the prime-order subgroups of AΓL(3,9) fall into twelve conjugacy classes (Lemma 5.1, from [AG39B, Appendix A]; the completeness of the list is cited, the orbit counts are re-checked in C5), the point reflection and the half-turn diag(−1,−1,1) are excluded by hand (each also by a checked satisfiability proof), and the remaining ten instances are recorded with their sizes and hashes; they are the undecided cases of §5 and §9. Two campaigns on the ten general-mode instances — the first of 20 hours (seven instances on each machine), the second of seven days with new seeds on both machines — decided none of them, and the second was stopped by the author's decision on 22 December 2026.

This text is written to become Section 12 of the journal version of [AG39B]: §2 here is its Lemma 12.2, §3 its spectrum, and §4 its worked q = 9 case. That §9 of [AG39B], from which the projective parameter list is quoted, does not depend on this section.

What is not claimed is stated in §9: there is no Lean formalisation of this paper, ten of the twelve symmetry instances are not decided, and the existence question is untouched.

### 1.1 The question

**Problem 1.1.** Does AG(3,9) have a Cameron–Liebler line class with parameter 36?

A positive answer would give a Cameron–Liebler class of PG(3,9) with parameter 36 (Lemma 2.11); a negative answer would close the affine route to such a class. Nothing in this paper decides it.

## 2. The index form

Throughout, P is a point, ℓ a line, σ a plane, and d a direction (a parallel class of lines). Recall that a plane has 81 points and 90 lines, nine in each of its ten directions.

**Definition 2.1.** A *class* of integer parameter x is a pair (L, k) with L a set of affine lines and k : points → ℤ satisfying (S1) and (S2) above.

**Lemma 2.2** (the index is determined). If (L,k) and (L,k′) are classes with the same L, then k = k′.

*Proof.* Let h = k − k′; every line sum of h is 0. For a point P, sum over the 91 lines through P of the line sums of h: each line contributes 0, so

```
0 = sum_{l ∋ P} sum_{Q in l} h_Q = 91 h_P + sum_{Q != P} h_Q = 90 h_P + H,     H = sum_Q h_Q.
```

So 90h_P = −H for every P; summing over the 729 points gives 90H = −729H, so H = 0 and h = 0. *q.e.d.*

**Lemma 2.3** (degrees and size). Let (L,k) be a class of parameter x. Then the degree of P is u_P = x + 10k_P and |L| = 91x.

*Proof.* Summing the line sums over the 91 lines through P gives 90k_P + 9x = 9u_P, since a line through P and a point Q ≠ P is unique. Summing the degrees gives 9|L| = 10·9x + 729x = 819x. *q.e.d.*

**Lemma 2.4** (second moment). sum_P k_P² = 9x(91−x)/10.

*Proof.* Every line sum is 9y_ℓ with y_ℓ ∈ {0,1}, so sum_ℓ (sum_{P∈ℓ}k_P)² = 81|L| = 7371x. Expanding, a pair of distinct points lies on exactly one line, so

```
sum_l (sum_{P in l} k_P)^2 = 91 sum_P k_P^2 + (81x^2 - sum_P k_P^2) = 90 sum_P k_P^2 + 81 x^2,
```

and the two expressions agree only for sum k² = 81x(91−x)/90. *q.e.d.*

**Lemma 2.5** (plane type). For a plane σ, the number sum_{P∈σ}k_P is 9j_σ, where j_σ is the number of class lines of σ in each of its ten directions; in particular 0 ≤ j_σ ≤ 9 and σ carries 10j_σ class lines.

*Proof.* Sum over the nine lines of σ in a fixed direction d: each contributes 9y_ℓ, so the total is 9 times the number of class lines of σ in direction d, and it does not depend on d. *q.e.d.*

**Lemma 2.6** (flag identity). For P ∈ σ, the number of class lines of σ through P is k_P + j_σ, and in particular 0 ≤ k_P + j_σ ≤ 10.

*Proof.* Sum y_ℓ over the ten lines of σ through P and use y_ℓ = (sum_{Q∈ℓ}k_Q)/9: the point P appears ten times, every other point of σ exactly once. *q.e.d.*

**Lemma 2.7** (plane second moment). Sum_{P∈σ}k_P² = 9j_σ(10−j_σ).

*Proof.* Square the flag identity and sum over the 81 points of σ. Two distinct class lines of σ meet in one point when their directions differ and are disjoint when the directions agree, so

```
sum_{P in σ}(k_P + j_σ)^2 = 9·10 j_σ + 10 j_σ(10 j_σ - 1) - 10 j_σ(j_σ - 1) = 90 j_σ^2 + 90 j_σ,
```

while the left side is sum_{σ}k_P² + 99j_σ² by Lemma 2.5. *q.e.d.*

**Lemma 2.8** (profiles). The nine plane types j₁,…,j₉ of a parallel class of planes satisfy sum jᵢ = x and sum jᵢ² = x(x+9)/10.

*Proof.* The nine planes partition the points, so 9 sum jᵢ = 9x. For the second moment, sum Lemma 2.7 over the nine planes, using that their point sets partition the 729 points:

```
sum_i 9 j_i (10 - j_i) = sum_P k_P^2 = 9x(91 - x)/10,
```

which after dividing by 9 is 10x − sum jᵢ² = x(91−x)/10, that is sum jᵢ² = x(x+9)/10. *q.e.d.*

**Lemma 2.9** (directions). Every direction carries exactly x class lines; equivalently, every point of the plane at infinity of PG(3,9) has degree x in the projective completion of L.

*Proof.* Sum (S1) over the 81 lines of direction d: they partition the 729 points, so 9x = sum_{P} k_P = 9 · (number of class lines of direction d). Equivalently, in the projective completion every point of H∞ has degree x. *q.e.d.*

**Lemma 2.10** (complement). If (L,k) is a class of parameter x then the complement of L, with index 1 − k, is a class of parameter 81 − x.

*Proof.* Line sums of 1 − k are 9 − 9y_ℓ, and the total of 1 − k is 729 − 9x = 9(81−x). *q.e.d.*

**Lemma 2.11** (projective completion). Give each affine point P the weight k_P/9 and each point of the plane at infinity H∞ the weight 0. Then every projective line ℓ has weight sum 0 or 1, equal to its class indicator; in particular L is a Cameron–Liebler line class of PG(3,9) with parameter x in the weight form of [AG39B, Lemma 2.1].

*Proof.* A projective line is an affine line, which has nine affine points and one point of H∞, or a line of H∞. For an affine line ℓ the weight sum is (1/9) sum_{P∈ℓ} k_P = y_ℓ by (S1); for a line m of H∞ it is 0 and y_m = 0. The total weight is (1/9)·9x = x. *q.e.d.*

The translation is two-way at the level of the definition. Let w be a class of PG(3,9) in the weight form of [AG39B, Lemma 2.1], of total x. The degree of a point P is d_P = x + 90 w_P: summing the line weights over the 91 lines through P counts w_P on every line and every other point once. If L satisfies the spread definition with parameter x of [DMSS20, Definition 3.1], then d_P = x at every point P of H∞ (the degree-at-infinity property of the spread definition; [DMSS20, Theorem 3.2]), so w_P = 0 there; for an affine point the point-degree congruence d_P ≡ x (mod 10) of [DMSS20, Lemma 4.4] gives k_P = 9 w_P ∈ ℤ, and summing w over the nine affine points of a line gives (S1) and over all points (S2). Conversely, summing (S1) over the 81 lines of any affine spread (729/9 lines) gives sum_P k_P = 9x, so every spread meets L in x lines. Thus Definition 2.1 describes the same classes as the spread definition of [DMSS20]. (The forward direction is Lemma 2.11; the converse derivation is this paragraph, not a second lemma.)

These lemmas are what the encodings implement. The SAT encoding E1 has line variables, order-encoded j_σ and k_P, for every plane and direction the rows fixing j_σ (Lemma 2.5), the vertical flag rows k_P + j_σ (Lemma 2.6), the profile rows of Lemma 2.8 and the line rows (S1); as shown in [step3, §1] the plane-direction rows of the encoding (constraint group C1 of [step3]) together with the vertical flag rows imply (S1), and the profile rows (constraint group C3 of [step3]) fix x. Here C1–C3 name constraint groups of the encoding of [step3]; they are different objects from the verification checks C0–C9 of §7, which happen to carry the same labels. The integer model E2 has the line rows (S1), the plane rows of Lemma 2.5, the profile moments of Lemma 2.8 and the two moment rows (S2) and Lemma 2.4. They were checked on a known class of parameter 40: the index computed from the line sums is integral, its degrees are 40 + 10k, the plane types are 3, 4 and 6, and Lemmas 2.4, 2.7 and 2.8 hold with equality (§7, check C4).

## 3. Which parameters can occur

**Theorem 3.1** (the spectrum, using the projective parameter list of [AG39B, §9]). Let L be a class of AG(3,9) with parameter x. Then

```
x ∈ {0, 1, 36, 40, 41, 45, 80, 81}.
```

*Proof.* In two steps. First, the elementary conditions. Lemma 2.3 gives 0 ≤ x ≤ 81 and Lemma 2.4 gives 10 | x(91−x), i.e. x ≡ 0, 1, 5 or 6 (mod 10), 34 values. For a parallel class of planes, Lemma 2.8 gives sum_i j_i(j_i−1) = sum_i j_i² − sum_i j_i = x(x+9)/10 − x = x(x−1)/10; the left side is even term by term, so x(x−1) ≡ 0 (mod 20) (the affine congruence of [DMSS20, Cor. 4.3]). This keeps the 18 of the 34 values with x ≡ 0, 1, 5, 16 (mod 20). Second, the projective list. By Lemma 2.11 the class L, and by Lemma 2.10 its complement, are Cameron–Liebler classes of PG(3,9) with parameters x and 81−x; the values 0, 1, 80 and 81 are the trivial ones (Theorem 3.2). By [AG39B, §9] a non-trivial class of PG(3,9) has parameter y with y or 82−y in {26, 30, 32, 36, 37, 40, 41}. Intersecting the 18 values with this list for x leaves the four trivial values and 36, 40, 41, 45, 56: 5, 16, 20, 21, 25, 60, 61, 65, 76 are off the list. The value 56 passes it (82−56 = 26) but its complement 25 = 81−56 does not, so applying the list to 81−x as well removes 56. This leaves 36, 40, 41 and 45 (45 = 81−36, 41 = 81−40), and with the four trivial values exactly 0, 1, 36, 40, 41, 45, 80 and 81 remain. *q.e.d.*

The CP-SAT moment filter C7 of §7 is a separate observation, not a premise of this proof: for each of the 34 candidate parameters it tests whether 729 integers in the box −x/10 ≤ k ≤ (91−x)/10 have the two moment sums (S2) and Lemma 2.4, finds sixteen values and records the status of every case and a witness for each feasible one.

**Table 1.** The eight parameters of Theorem 3.1, with their status.

| parameter | status |
|---|---|
| 0 | realised: the empty class |
| 1 | realised: the 91 lines through a point |
| 36 | open (Problem 1.1) |
| 40, 41 | realised: 40 by the known class of check C4, 41 by its complement (Lemma 2.10) |
| 45 | open; the complement of 36 (Lemma 2.10) |
| 80 | realised: the complement of the class with parameter 1 |
| 81 | realised: all lines |

At parameter 36 the only two-value index is k ∈ {−1,2} (Lemma 4.2), and 45 is its complement.

**Theorem 3.2.** The parameters 0, 1, 40, 41, 80 and 81 are realised.

*Proof.* The empty class and all lines give 0 and 81. The 91 lines through a point P give x = 1 with k_P = 9 and k = 0 elsewhere: every line through P has k-sum 9, every other line 0, and the total is 9. Its complement gives 80 (Lemma 2.10). The class of parameter 40 is the known class shipped in `cubes/x40_full.json.gz` of the deposit (from the earlier cyclic searches; its index form is re-checked in C4, §7); its complement gives 41 (Lemma 2.10). *q.e.d.*

## 4. Structure at parameter 36

For the rest of the paper x = 36.

**Theorem 4.1.** Let (L,k) be a class with parameter 36. Then

1. k_P ∈ [−3,5] for every point, and the degree of a point is one of 6, 16, 26, 36, 46, 56, 66, 76, 86;
2. the plane type of every plane lies in [1,7]: every affine plane carries between 10 and 70 class lines;
3. the nine plane types of a parallel class form one of the 12 multisets of Table 2;
4. every direction carries exactly 36 class lines, and for every parallel class of planes each of its ten directions carries 36 class lines in its nine planes.

*Proof.* (1) is Lemma 2.3 with x = 36 and 0 ≤ u_P ≤ 91. For (2), Lemma 2.8 forces the nine types of a parallel class to be nine non-negative integers with sum 36 and sum of squares 162. If one of them were 0, the other eight would have sum 36 and sum of squares 162, but eight integers with sum 36 have sum of squares at least 4·16 + 4·25 = 164 (the balanced multiset 4,4,4,4,5,5,5,5). If one entry were j ≥ 8, the other eight would have sum 36 − j and sum of squares 162 − j², less than the minimum over eight integers with that sum: for j = 8 the minimum is 100 (against 98) and for j = 9 it is 93 (against 81). So every entry lies in [1,7]. (3) is the enumeration of the non-increasing nine-tuples (multisets) with sum 36 and sum of squares 162. Put d_i = j_i − 4: then sum d_i = 0, sum d_i² = 18 and |d_i| ≤ 3 by (2). If a, b, c count the entries with |d_i| = 3, 2, 1, then 9a + 4b + c = 18 with a + b + c ≤ 9 leaves the triples (a,b,c) = (2,0,0), (1,1,5), (1,2,1), (0,3,6), (0,4,2); the respective numbers of zero-sum signed multisets are 1, 4, 2, 4, 1, so there are 12 multisets, those of Table 2. The record C8 (`spectrum_check.py` (B)) agrees with the list. (4) is Lemma 2.9. *q.e.d.*

**Lemma 4.2** (the two-value case). Let (L,k) be a class with parameter 36 whose index takes exactly two values. Then the values are −1 and 2, on 378 and 351 points; every line meets X = {P : k_P = 2} in 3 or 6 points; and every plane type is 3 or 6.

*Proof.* Let the two values be a < b. Summing (k−a)(k−b) = 0 over the 729 points and using sum k = 324 (by (S2)) and sum k² = 1782 (Lemma 2.4) gives 1782 − 324(a+b) + 729ab = 0, i.e. 22 − 4(a+b) + 9ab = 0. Theorem 4.1(1) gives a, b ∈ [−3,5] and the mean of k is 4/9, so a ≤ 0 < b; solving (9a−4)b = 4a−22 over the integers a ∈ {−3,−2,−1,0} leaves only a = −1, b = 2. Then sum k = 324 gives 351 points of index 2 and 378 of index −1. On a line with t points of index 2 the k-sum is 2t − (9−t) = 3t−9, which is 0 or 9 exactly for t = 3 or 6. On a plane σ, k² = k+2 pointwise, so Lemma 2.7 and Lemma 2.5 give 9j_σ + 162 = 9j_σ(10−j_σ), i.e. j_σ² − 9j_σ + 18 = 0 and j_σ ∈ {3,6}. *q.e.d.*

**Table 2.** The twelve profiles of a parallel class at parameter 36, as multisets of nine plane types. These are the moment-admissible multisets (sum 36, sum of squares 162, entries in [1,7]); they are not claimed to be realised.

```
7 6 4 4 3 3 3 3 3      7 5 5 4 4 3 3 3 2      7 5 4 4 4 4 4 2 2      7 4 4 4 4 4 4 4 1
6 6 6 3 3 3 3 3 3      6 6 5 5 3 3 3 3 2      6 6 5 4 4 4 3 2 2      6 6 4 4 4 4 4 3 1
6 5 5 5 5 3 3 2 2      6 5 5 5 4 4 3 3 1      5 5 5 5 5 5 2 2 2      5 5 5 5 5 4 4 2 1
```

The two-value case uses only the profile 6 6 6 3 3 3 3 3 3 (three planes of type 6 and six of type 3, Lemma 4.2). No profile is uniform: a uniform distribution of 36 over nine planes would have sum of squares 144, while Lemma 2.8 forces 162.

*Remark 4.3* (the projective reading). By Lemma 2.11 the weights k_P/9 on the affine points and 0 on H∞ make L a Cameron–Liebler line class of PG(3,9) with parameter 36; equivalently, by Lemma 2.9, every point of H∞ has degree exactly 36 and every affine point has degree 36 + 10k_P. By [AG39B, Lemma 2.3(c)] the union L ∪ Line(H∞) with the 91 lines of the plane at infinity is a class of PG(3,9) of parameter 37. Nothing here decides whether a class of parameter 36 or 37 exists in PG(3,9).

## 5. Symmetry: the reduction and what is decided

The collineation group of AG(3,9) is AΓL(3,9), of order 2·9³·|GL(3,9)|. A class with a non-trivial stabiliser has a stabiliser that contains a subgroup of prime order (Cauchy's theorem), so it suffices to exclude invariance under the twelve prime-order subgroups of Lemma 5.1.

**Lemma 5.1** ([AG39B, Appendix A]). Every subgroup of prime order of AΓL(3,9) is conjugate to one of twelve, generated by

```
v ↦ −v,   diag(−1,−1,1),   diag(−1,1,1),   v ↦ v^3,   v ↦ v + e1,   v ↦ v + v3 e1,
v ↦ v + v3 e1 + e2,   v ↦ v + v3 e1 + e3,   v ↦ J3 v,   B ⊕ 1,   v ↦ ω^104 v,   v ↦ ω^56 v,
```

where J₃ is the regular unipotent matrix, B ∈ GL(2,9) has order 5, ω is a Singer element of GL(3,9), v₃ is the third coordinate of v, and v ↦ v^3 is the componentwise Frobenius map of GF(9). The orbit counts of the twelve on points, lines and planes are 365/3731/455, 369/3731/419, 405/3771/455, 378/3744/429, 243/2511/333, 297/2565/333, 243/2511/279, 243/2457/279, 249/2463/279, 153/1475/171, 105/1053/117 and 57/567/63.

The maps and the counts above were recomputed in C5 (`sym12.py`); they agree with [AG39B, Appendix A]. The completeness of the list of twelve is cited from [AG39B, Appendix A] and not re-derived. Note that the working note [runbook] prints 405/3771/455 on the row labelled "homology" and 369/3731/419 on the row labelled "line2"; the counts of the two rows are exchanged there. The maps and the counts above are the ones we use, and the record names `homology` and `line2` of Table 3 keep the working note's maps, not the geometric names: `homology` is diag(−1,−1,1), the half-turn of Proposition 5.3, and `line2` is diag(−1,1,1), the homology.

**Proposition 5.2** (point reflection; the argument is Proposition 1 of [step3]). No class with parameter 36 is invariant under v ↦ 2c − v.

*Proof.* Take the centre as origin. An invariant class has k_{−v} = k_v, so on each of the 91 lines through 0 the nine points contribute k₀ plus four pairs of equal index, and the line sum is k₀ + 2a. Its parity is that of k₀, and the two admissible values 0 and 9 have different parities, so all 91 lines through 0 have line sum 0 or all have line sum 9. The degree of 0 is then 0 or 91, but by Lemma 2.3 it is 36 + 10k₀, which is never 0 or 91. *q.e.d.*

**Proposition 5.3** (the half-turn). No class with parameter 36 is invariant under an involution that fixes an affine line A pointwise and acts as −1 on a complementary direction plane: in coordinates, diag(−1,−1,1).

*Proof.* Let g be such an involution, P ∈ A, and σ_P the plane through P on which g is the point reflection in P. The ten lines of σ_P through P are fixed by g and their points other than P come in pairs of equal index, so each has k-sum k_P + 2a ∈ {0,9} and is a class line exactly when k_P is odd. Of the eighty-one lines through P outside σ_P, one is A and the other eighty come in pairs with equal line sums. Hence u_P ≡ y_A + 10[k_P odd] ≡ y_A (mod 2), where y_A ∈ {0,1} is 1 exactly when A is a class line; but u_P = 10k_P + 36 is even, so y_A = 0 and Σ_{P∈A} k_P = 0. By Lemma 2.6 the number of class lines through P in σ_P is k_P + j_{σ_P}, which is 0 or 10. If k_P is even then k_P = −j_{σ_P} lies in [−7,−1] ∩ [−3,5], so k_P = −2; if k_P is odd then j_{σ_P} = 10 − k_P ≤ 7, so k_P ∈ {3,5}. Nine numbers from {−2,3,5} with sum 0 would need 5b + 7c = 18 with a + b + c = 9, which has no solution in non-negative integers. *q.e.d.*

**Corollary 5.4.** No class with parameter 36 is invariant under an element of order 4 whose square is a point reflection or a conjugate of diag(−1,−1,1) (for example v ↦ ω¹⁸²v squares to −1): an invariant class would be invariant under its square (Propositions 5.2, 5.3).

**Theorem 5.5.** A class with parameter 36 is invariant under no point reflection and under no conjugate of diag(−1,−1,1). If its stabiliser in AΓL(3,9) is non-trivial, it contains a conjugate of one of the ten subgroups of Table 3 that are marked not decided there.

*Proof.* By Lemma 5.1 a non-trivial stabiliser contains a prime-order subgroup, conjugate to one of the twelve listed subgroups; Cauchy's theorem supplies such a subgroup, and we choose its corresponding listed generator. The point reflection −v is Proposition 5.2, and it is also excluded by satisfiability (Table 3, row `neg`). The half-turn diag(−1,−1,1) is Proposition 5.3, and it is also excluded by satisfiability: the encoding E1 of [step3] restricted to classes invariant under the group — one Boolean variable per group orbit of line indicators, still with order-encoded variables for the orbit-invariant values, and the line rows, plane rows and profile rows quotiented by the group, where an orbit-constant assignment solves the quotiented rows exactly when it solves the original rows (every required flag is represented by a retained equivalent flag and repeated orbit literals keep their multiplicity; §7) — is unsatisfiable for diag(−1,−1,1), and the unsatisfiability is certified by a DRAT proof checked by drat-trim and its LRAT by the verified checker cake_lpr (Table 3, row `homology`; §7, C3). For diag(−1,1,1) no certificate was obtained: its general-mode instance is one of the ten undecided classes. The same encoding is unsatisfiable for the twelve symmetry-restricted instances in the two-value case, where a class would be a set of type (3,6) and [AG39] says there is none; that regression, 12/12 on each machine, is §7, C2. *q.e.d.*

The ten undecided instances are the honest limit of this text. Their sizes are those of the general encoding with the point line sums, 3.6 to 16.0 million clauses; each was built on both machines from the same code, and the instances are byte-identical (§7, C6; the paired SHA-256 values are in `verification/cnf_sha256.txt`). In a first campaign, stopped after 20 hours 27 minutes (15 December 2026, 11:38Z), seven instances ran on each machine: the fourteen stopped records are baer, j3, line2 and trans on both machines, tv, tvb2 and tvb3 on h1 only, and ord5, ord7 and ord13 on h2 only, all with the default seed 0, so the second host supplied no additional seed; the stops came at different moments, so the proof files of the two machines differ in length. A second campaign used new seeds (11 on h1, 13 on h2) and ran each of the ten on each machine; it was stopped by the author's decision after 6 days 23 h 46 m on h1 and 6 days 23 h 44 m on h2 (15–22 December 2026, 13:32Z), with proofs reaching 18.3 GiB on h1 and 29.0 GiB on h2. Every one of the fourteen campaign-1 stopped logs and of the twenty campaign-2 logs ends without an s-line, so the state of each is *not decided*, which is not the same as satisfiable. They are recorded, not claimed: Table 3 marks each row with its state, `RUNS.md` in the deposit carries the sizes and both campaigns, `verification/cnf_sha256.txt` the instance hashes, and §9 says what is missing.

## 6. The open question

The question of Problem 1.1 is still open.

What a class with parameter 36 must look like is now fixed quite tightly: 3276 lines, 36 in every direction, indices in [−3,5] with moments sum k = 324 and sum k² = 1782, no plane free of class lines, plane types in [1,7] and the profile condition of Table 2 at every parallel class. The two-value case, in which k takes only the values −1 and 2, is the set of type (3,6) and is excluded by [AG39]; the class, if it exists, therefore has at least three index values and at least one point whose index is not −1 or 2.

The search that would decide the question was not reached at the budgets tried with the encodings we have. The two general-mode campaigns of §5 point the same way: neither 20 hours on the seeds tried nor about seven days on another decided any of the ten instances. The step-3 report [step3] measured the cost of a cube-level normal-form search: the general encoding with line sums is reported there as more than four times slower than the AG39-style encoding on AG39's own cube, and none of the five cube levels tried — the AG39 cube with general domains, a sampled B-set cube, a plane of type 1, a point of index 5 and a fixed profile — was decided in ten to twenty minutes, nor was the positive control (the vertical quotient of a known class with parameter 40) refound in ten minutes. The runbook's stop rule [runbook] is that if no cube is decided within 24 hours of CP-SAT with 32 workers and the B-set cube is not decided within 72 hours of kissat, the full question is out of reach with these encodings; we ran the five cubes at a much smaller budget (600 s of CP-SAT with 32 workers and 1200 s of kissat per cube, §7) and only recorded that no cube was decided at that budget, so no normal-form search is sized by these runs.

Two routes remain. A mathematical one: prove that some extreme index must occur — k = 5, k = −3, a plane of type 1 or of type 7 — which would restrict the search to a small normal form (whether that search is then feasible is not shown here). A computational one: improve the encoding, for instance by adding the residue information that k mod 3 lies in the dual of the ternary line code, of dimension 176 (reported in [step3]), which is too large to enumerate directly but might be usable through a few strong linear functionals.

## 7. Verification

The deposit is the public repository github.com/jpbald93/affine-cameron-liebler-line-classes-ag39-parameter-36; `SHA256SUMS` at its root lists the SHA-256 of every file. All records are under `verification/` (and the layer records REVIEW_TRIAGE.md, LAYER13_BLIND.md, LAYER14.md, LAYER15_CLAIMS.md, STATEMENT_SHEET.md at its root). The table below says, for each check, which record it reads: the values in its tables are entries of `verification/results_h1.jsonl` or `verification/results_h2.jsonl`, of `RUNS.md`, or of the check record named in the table; the prose of `VERIFICATION.md` is a pointer to those records and not an independent source (numbers quoted from [step3] are marked as such). The code is in `code/` (`campaign.py`, `sym12.py`, `spectrum_check.py`, `index_check.py`, `orbit_ip.py`, `acl_cnf.py`, `sym.py` and the step-3 scripts), the known class of parameter 40 is the witness `cubes/x40_full.json.gz`, and `verification/cnf_sha256.txt` carries the paired instance hashes of both machines. The certified DRAT and LRAT files themselves (up to a few GB) and the partial campaign files are not shipped; their SHA-256 values are recorded in the results files and in `verification/cert_provenance.txt`, and the certificates are regenerated by `campaign.py sat` and `campaign.py check` from the CNFs, which `campaign.py gen` rebuilds (README.md gives the commands). The paper was reviewed independently (layer 12): three full reports on the frozen v0.12 text, two delta reports on v0.13 and a final check of the last edits; its statements were blind-restated (layer 13) on the final text, restatement-audited (layer 14) and checked against the prior-art gate (layer 15); there is no Lean object for layers 10 and 11.

Machines: the computations were run on two independent machines, called h1 and h2 in the records — h1 with 32 x86-64 cores and 30 GB of memory, h2 with 18 arm64 cores and 48 GB. Solvers and checkers, the same on both machines: kissat 4.0.4 (commit `8af8e56f`), drat-trim (commit `2e3b2dc0`), cake_lpr (release of 1 November 2026; HOL4 `9783a499`, CakeML `665f9b21`) and CP-SAT 9.15.6755 (second model, check C9). cake_lpr is invoked with `--CML_HEAP_SIZE=8000` (MiB) on these sixteen-million-clause instances, because its default heap runs out at this size; the 41-million-clause control of C1 needs `--CML_HEAP_SIZE=20000`. The check records written with the option set carry the value in a `heap` field.

| check | what it establishes | result |
|---|---|---|
| C0 smoke | the gadget tests of the encoding (C0a) and the twelve group actions (C0b) | 9 gadget families, 0 failures; 12/12 orbit counts agree |
| C1 controls | the encoding fixes all 7371 line variables to the known class of parameter 40 | x = 40 accepted (SAT, 5.5 s); one of those fixed bits changed from 1 to 0: UNSAT, DRAT verified by drat-trim and its LRAT by cake_lpr (heap 20000) |
| C2 regression | the two-value case, the twelve symmetry-restricted instances (a regression against a consequence of [AG39], not a re-derivation of its theorem) | 12/12 UNSAT on each machine; each proof checked by drat-trim and cake_lpr on one machine (three classes on h1, nine on h2) |
| C3 general | the general case, one instance per class (Theorem 5.5) | two certified UNSAT, ten unresolved by SAT: `neg` and `homology` = diag(−1,−1,1), the half-turn, both UNSAT with drat-trim and cake_lpr VERIFIED; the half-turn is also Proposition 5.3; 10 recorded as not decided after a 20-hour campaign (fourteen host runs) and a second, seeded campaign of seven days (twenty host runs) |
| C4 index model | the lemmas of §2 re-checked on the known class of parameter 40 | totals asserted by the script: degree formula and moments exact; plane types 3, 4, 6; Lemmas 2.4, 2.7, 2.8 with equality; flag bounds hold on every flag (the full flag identity is not re-counted) |
| C5 groups | the twelve orbit counts of Lemma 5.1 | exact match on points, lines and planes, and fixed-point counts compared with the expected table (same run as C0b) |
| C6 cross-host | the two machines generate the same instance | CNF byte-identical for all twelve classes (paired SHA-256 in `verification/cnf_sha256.txt`); no second CNF encoding |
| C7 moment observation | the moment-feasibility test at x = 36, not used in the proof of Theorem 3.1 | 34 candidates: status recorded for every parameter, witness saved for each feasible one, 16 pass the box and moment conditions (no UNKNOWN); the proof of Theorem 3.1 uses Lemma 2.8 and the cited list instead |
| C8 profiles | the twelve profiles of Theorem 4.1(3) | 12 moment-admissible multisets, entries in [1,7] |
| C9 second model | the index model in CP-SAT, one instance per class (900 s cap; repeated runs listed in `RUNS.md`) | INFEASIBLE for `neg` (1 s), `homology` (132 s) and `ord13` (90 s and 62 s in its two runs); UNKNOWN for the others; no certificate, and no result of C9 is used in any proof |

The instances were generated on each machine from the same code, and the CNF files are byte-identical for all twelve classes (C6), which fixes the encoding; the variable and clause counts of all twelve classes agree with Table 1 of [runbook]. The SHA-256 prefixes of that table could not be reproduced for our files (the DIMACS comment line is part of the hashed bytes and the note does not record the comment it used), so we do not claim the bytes are the old ones; our hashes are in `verification/cnf_sha256.txt`.


**Table 3.** The twelve general-mode instances of Theorem 5.5 (x = 36, vertical flags, point line
sums, orbit quotient by the group of Lemma 5.1).

| class | generator | order | vars | clauses | SAT-solver status | s | proof MiB | drat-trim | cake_lpr | machine |
|---|---|---|---|---|---|---|---|---|---|---|
| neg | −v | 2 | 1,014,543 | 15,917,899 | UNSAT | 308 | 144 | VERIFIED | VERIFIED | h1 |
| homology | diag(−1,−1,1) | 2 | 994,159 | 15,825,307 | UNSAT | 646 | 87 | VERIFIED | VERIFIED | h1 |
| line2 | diag(−1,1,1) | 2 | 1,014,127 | 16,039,371 | not decided |  |  | — | — |  |
| baer | v ↦ v³ | 2 | 1,000,310 | 15,892,929 | not decided |  |  | — | — |  |
| trans | v ↦ v+e₁ | 3 | 698,075 | 10,782,675 | not decided |  |  | — | — |  |
| tv | v ↦ v+v₃e₁ | 3 | 844,577 | 12,123,171 | not decided |  |  | — | — |  |
| tvb2 | v ↦ v+v₃e₁+e₂ | 3 | 815,795 | 11,824,821 | not decided |  |  | — | — |  |
| tvb3 | v ↦ v+v₃e₁+e₃ | 3 | 805,265 | 11,620,107 | not decided |  |  | — | — |  |
| j3 | J₃v | 3 | 796,553 | 11,569,131 | not decided |  |  | — | — |  |
| ord5 | B ⊕ 1 | 5 | 394,319 | 6,262,459 | not decided |  |  | — | — |  |
| ord7 | ω¹⁰⁴v | 7 | 417,923 | 5,567,523 | not decided |  |  | — | — |  |
| ord13 | ω⁵⁶v | 13 | 305,117 | 3,638,523 | not decided |  |  | — | — |  |

The row `homology` (diag(−1,−1,1), the half-turn) is settled both by its satisfiability run and by Proposition 5.3; the row `line2` (diag(−1,1,1)) is one of the ten undecided classes.

Table 3 gives the runs. The largest instance has 16.0 million clauses; the `s` column is the driver's elapsed time to reaping (the wall-clock time on one core per class, an upper bound for a queued run), and the proof checks are those of the machine named. The comments of the campaign-1 `stopped` records were written by the stopping script and are not reproduced by the deposited driver.

The ten general-mode instances that SAT did not decide were searched in two campaigns. In the first campaign (started 14 December, stopped after 20 hours 27 minutes on 15 December 2026 at 11:38Z) seven instances ran on each machine: fourteen stopped records — baer, j3, line2 and trans on both machines, tv, tvb2 and tvb3 on h1 only, ord5, ord7 and ord13 on h2 only — both machines with the default seed 0. So the second host supplied no additional seed; the stops came at different moments, so the proof files differ in length. The fourteen stopped proof files were 1.5–3.7 GiB on h1 and 3.2–7.7 GiB on h2. `verification/cnf_sha256.txt` also lists three small unseeded h2 proof files (tv, tvb2, tvb3: 45, 42, 43 MiB, dated 15 December); they are not among the fourteen stopped records and no claim is based on them. Because kissat is deterministic, the second campaign was launched with new seeds — seed 11 on h1 and seed 13 on h2, ten instances on each machine — and ran from 15 December 2026, 13:46Z (h2: 13:48Z), to 22 December 2026, 13:32Z, 6 days 23 h 46 m on h1 and 6 days 23 h 44 m on h2, with no time limit; it was stopped by the author's decision. No log of the fourteen campaign-1 stopped runs or of the twenty campaign-2 runs has an s-line — 0 of 10 decided in either campaign. At the stop the partial DRAT files of the second campaign had reached 7.1–18.3 GiB on h1 and 13.1–29.0 GiB on h2 (120.3 and 196.5 GiB in all); they are partial search output, not certificates, and nothing is claimed about the ten instances. `RUNS.md` lists the final sizes and the process ids, `verification/cnf_sha256.txt` carries the paired instance hashes, and `verification/campaign2_stop.json` holds the stop record.

Run D (the five cubes, §6) was run at 600 s of CP-SAT with 32 workers and 1200 s of kissat per cube, far below the runbook's stop budget; no cube was decided, and we report it as a measurement of the encodings, not as a step towards the theorem; no separate outcome record of Run D is deposited and its numbers are those of [step3]. The nine cubes of the split of the `tvb3` instance (the index of one point orbit fixed to each of its nine values) were also run, and `RUNS.md` records 6018–6078 s of kissat per cube with no answer in any of the nine, so none was decided within about 100 minutes.

What was not done: there is no Lean formalisation of any statement in this paper; layers 10 and 11 have no object. The proofs of §2, §4 and §5 are prose; Theorem 3.1 has the prose proof above (C7 is a separate moment-feasibility observation and not a premise), Theorem 4.1(3) has the prose enumeration above with C8 as its agreeing record, and Theorem 5.5 rests on Propositions 5.2, 5.3 and Lemma 5.1 (the two SAT certificates agree with two of its cases). The certificate checks use exact success lines (`s VERIFIED` from drat-trim, `s VERIFIED UNSAT` from cake_lpr), a fresh LRAT written in the same run, the recorded CNF, DRAT and LRAT SHA-256 values and the complete expected set of checks (`campaign.py check` and `audit`); the two general-mode certificates were additionally re-checked from scratch on 22 December 2026 (`verification/cert_provenance.txt`). The checker records written before v0.14 (the twelve C2 rows and the two C3 rows) carry only the old substring flags, not the return-code and hash fields of the revised `check`; they are recorded as made, and the two general-mode certificates are the ones re-checked freshly. C1 fixes the entire line vector of the known class of parameter 40 and changes one bit; it is not a search test, and no satisfiable control exercises the orbit-quotient path (the two SAT-certified general exclusions, `neg` and `homology`, also have the hand proofs of Propositions 5.2 and 5.3, so Theorem 5.5 does not rest on them). The twelve general runs use the encoding of [step3] unchanged except for the twelve group actions, which are those of [AG39B, Appendix A] as implemented in our `sym12.py`; C9 reports INFEASIBLE for `ord13` twice as an uncertified solver answer. No HiGHS run is reported. For the quotient: a class invariant under a group has k, the line indicators and the plane types constant on its orbits. The generator of [step3] keeps one representative plane with all ten of its directions (constraint group C1 of [step3]) and deduplicates the vertical flags by their full group-orbit key (constraint group C2 of [step3]), even where the group does not preserve the set of vertical planes; every required flag has an equivalent retained flag, and a literal repeated along an orbit enters each row with its incidence multiplicity. Summing the flag equations along a line ℓ of a vertical plane σ gives sum_{P∈ℓ} k_P + 9 j_σ on one side and 9 y_ℓ + 9 j_σ on the other, hence (S1) with y_ℓ ∈ {0,1}; the profile rows fix x (as in [step3, §1]). So an orbit-constant solution of the quotient rows is an invariant class, and no unsound quotient reduction was found in the generator. The gadget tests and the symmetry reduction are those of [step3] and `sym12.py`.

## 8. Prior art

Cameron–Liebler line classes of projective spaces are Cameron and Liebler's (1982). The affine case is not new: D'haeseleer, Mannaert, Storme and Švob [DMSS20] define Cameron–Liebler line classes in AG(3,q) by a constant intersection property with line spreads (Definition 3.1), prove that an affine class is a class of PG(3,q) with the same parameter (Theorem 3.2), give equivalent descriptions (Theorem 4.1), and prove the congruences |line(π) ∩ L| ≡ 0 (mod q+1) and |star(p) ∩ L| ≡ x (mod q+1) (Lemma 4.4) from which the integer index k_P and the plane type j_σ of §2 are read; they also give classification results and construct an example from projective classes. D'haeseleer and Ihringer [DI21] study Cameron–Liebler k-sets in AG(n,q) in the same spirit, and the survey [Ih24] collects the state of the art. Definition 2.1 and Lemmas 2.2, 2.3, 2.5 and 2.6 are therefore a re-derivation of the index form of [DMSS20]; we claim no priority for them.

What is *not* settled by that literature, as far as the searches below reach, is the parameter 36 case of AG(3,9). The gate record of [AG39] checked the congruence result [DMSS20, Corollary 4.3], x(x−1) ≡ 0 (mod 20), and found that 36 is not excluded by it.

Searches run for this paper, 14 December 2026 (the queries and the inspection record are in `GATE.md`): `"affine" "Cameron-Liebler" line class AG(3,9) parameter 36 two-intersection set` (eight results returned, six inspected and named here: [DMSS20], [DI21], [Ih24], Rodgers, Feng and the CDC 2021 talk of Mannaert), `Cameron–Liebler line classes AG(3,q)` and `Švob Cameron–Liebler line classes AG(3,q) Finite Fields Applications 2020`; arXiv listings for 2002.02700, 2411.16288 and 1406.6526; and the bibliographies of [AG39B] and [CL8] entry by entry. The searches read the abstract of [DMSS20] only; its full text (arXiv:2002.02700) was read on 22 December 2026, in the restatement audit of §7. Coverage limits: a search cannot see a result stated inside a paper on a different space, and no result of this paper should be read as a claim of first-ness. The statements we have not seen elsewhere are five: the affine spectrum of Theorem 3.1, the per-plane second moment of Lemma 2.7 in this exact form, the twelve profiles of Theorem 4.1(3), Proposition 5.3 (the half-turn exclusion), and Theorem 5.5.

## 9. What is not claimed

No Lean formalisation. Ten of the twelve instances of Theorem 5.5 are not decided: their general-mode SAT runs were stopped after twenty hours and seven days in two campaigns (the first with fourteen class/host runs, the second with ten on each machine; proofs of 1.5–3.7 GiB on h1 and 3.2–7.7 GiB on h2 for the first, 7.1–18.3 GiB on h1 and 13.1–29.0 GiB on h2 for the second), and no claim is made about them; the partial DRAT files are not certificates. The second model (C9) reports INFEASIBLE for `ord13` twice; it is an uncertified solver answer and is not used. The spectrum of Theorem 3.1 uses the moment identity of Lemma 2.8 and the projective parameter list of [AG39B, §9], cited and not re-derived, through the projective-completion lemma (Lemma 2.11); the completeness of the list of prime-order classes in Lemma 5.1 is cited from [AG39B, Appendix A] and not re-derived (only its orbit counts are re-checked, C5). The existence question is untouched, and Remark 4.3 states only the transfer to PG(3,9) and the parameter 37 of L ∪ Line(H∞), nothing about the general classes of PG(3,9). The step-3 encoding and its measurements are used as they stand; we did not rebuild the AG39-style encoding, and the timing comparisons of §6 are those of [step3]. No HiGHS run is reported. No satisfiable control exercises the orbit-quotient path, and C1 fixes the whole line vector instead of imposing a single absent line.

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The Lean proofs mentioned in the preceding sentence belong to the wider project: no numbered result of this paper has a Lean formalisation. The research idea, the choice of problem and the direction of the work were the author's, and the assistant worked under the author's direction throughout. The author reviewed the paper, checked each numbered statement against its informal counterpart by hand, and takes responsibility for all content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the paper says so in its verification section. No numbered result of this paper is stated in Lean or checked by the Lean kernel: none has a Lean formalisation, and each rests on its prose proof, on a checked machine computation recorded in the deposit, or on both; §7 says which, and there is no Lean counterpart against which they could be checked.

## References

* P. J. Cameron and R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear Algebra Appl. 46 (1982) 91–102.
* J. Bald, *There is no set of type (3,6) in AG(3,9)*, preprint, 2026; deposit and proofs at github.com/jpbald93/ag39-type36-lean. [AG39]
* J. Bald, *Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4: a machine-checked reduction*, preprint, 2026 (v1.0.2); github.com/jpbald93/affine-two-intersection-q9-cl. [AG39B]
* J. Bald, *Cameron–Liebler line classes of PG(n,7) and PG(n,8)*, preprint, 2026 (v1.2.4). [CL8]
* J. Bald, *Affine Cameron–Liebler classes of AG(3,9) with parameter 36: encodings, regression against AG39, first probes* (step 3), working note, 14 December 2026; report `affine-CL36-step3-report.pdf` and code package `acl36-step3.zip`. [step3]
* J. Bald, *Runbook: machine runs for the AG(3,9) paper*, working note, version 2, 15 December 2026 (`AG39-param36-runbook_2.docx`). [runbook]
* A. Biere, K. Fazekas, M. Fleury and M. Heisinger, *CaDiCaL, kissat, paracooba, plingeling and treengeling entering the SAT Competition 2020*, SAT Competition 2020.
* J. D'haeseleer, J. Mannaert, L. Storme and A. Švob, *Cameron–Liebler line classes in AG(3,q)*, Finite Fields Appl. 67 (2020) 101706; arXiv:2002.02700. [DMSS20]
* J. D'haeseleer and F. Ihringer, *Cameron–Liebler k-sets in AG(n,q)*, Electron. J. Combin. 28(4) (2021) P4.11. [DI21]
* F. Ihringer, *A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs*, arXiv:2411.16288. [Ih24]
* M. J. H. Heule, *The DRAT format and DRAT-trim checker*, arXiv:1610.06229.
* Y. K. Tan, M. J. H. Heule and M. O. Myreen, *cake_lpr: verified propagation redundancy checking in CakeML*, in Tools and Algorithms for the Construction and Analysis of Systems (TACAS 2021), LNCS 12652.
* M. Rodgers, *Cameron–Liebler line classes*, arXiv:2006.16352.
* T. Feng, K. Momihara and Q. Xiang, *Cameron–Liebler line classes with parameter x = (q²−1)/2*, arXiv:1406.6526.
* Google OR-Tools, CP-SAT solver, version 9.15.6755.
