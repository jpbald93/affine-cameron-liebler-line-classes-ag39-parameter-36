# Affine Cameron–Liebler line classes of AG(3,9) with parameter 36: the index form, the structure, and the symmetry question

*Draft v0.13 — 2026-12-22. v0.11 recorded the second search campaign; v0.12 corrected the class names of the two involutions; v0.13 applies the first external review round (layer 12): the projective-completion lemma and its consequence for the spectrum, the corrected order-4 corollary, the two-value lemma, the second-model (C9) record, the actual coverage of the first campaign, the renumbering of the statements, the corrected profile tuple and the small slips; §7 and the header name the verification records of the deposit (layers 12–15). v0.10 folded runbook v2 in (the spectrum narrowed to its eight values, the half-turn hand proof of §5 added, the text retargeted as Section 12 of the journal version of [AG39B]); v0.11 records the second search campaign of the general-mode instances (new seeds on both machines, 15–22 December 2026, 0 of 10 decided, stopped by the author's decision), reports both campaigns in §5, §7 and §9, replaces the machine names by the labels h1 and h2, and uses the canonical AI-usage statement with the scope sentence for a paper with no Lean formalisation. The index form is proved from the definition, the parameter 36 structure is §4, the symmetry exclusions are §5, and the verification records of both machines are §7. No Lean formalisation.*

## Abstract

A Cameron–Liebler line class of the affine space AG(3,9) is a set L of affine lines with a function k on the points such that every line carries a k-sum of 0 or 9 and the total of k is 9x; x is the parameter. We develop the index form of these classes — degrees, second moments, plane types, flag identities and the profile condition on each parallel class — and use it to determine the necessary structure of the parameter 36 case: the indices lie between −3 and 5, every affine plane carries between ten and seventy class lines, the plane types lie between 1 and 7 and the nine types of a parallel class form one of twelve admissible multisets, and every direction carries exactly 36 class lines. Conditional on the cited projective parameter list, the parameter is pinned down to eight values, x ∈ {0, 1, 36, 40, 41, 45, 80, 81}. We then reduce the symmetry question to twelve finite instances, one per conjugacy class of subgroups of prime order of AΓL(3,9): the point reflection and the half-turn diag(−1,−1,1) are excluded by hand and each also by a satisfiability proof checked by drat-trim and by the LRAT checker cake_lpr, and the other ten are recorded, with their sizes and hashes, as not decided: two campaigns on two independent machines, one of 20 hours and one of seven days with new seeds, decided none of the ten general-mode instances. Computational counts of this paper are machine records in the deposit; counts quoted from the step-3 note are marked, and the other counts are proved by hand. The existence of a class with parameter 36 is not decided here and is stated as an open problem, with the reasons a cube-level search is out of reach for these encodings.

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
3. It reduces the symmetry question to twelve instances (§5): the prime-order subgroups of AΓL(3,9) fall into twelve conjugacy classes (Lemma 5.1, from [AG39B, Appendix A]; the completeness of the list is cited, the orbit counts are re-checked in C5), the point reflection and the half-turn diag(−1,−1,1) are excluded by hand (each also by a checked satisfiability proof), and the remaining ten instances are recorded with their sizes and hashes; they are the undecided cases of §5 and §9. Two campaigns on the ten general-mode instances — the first of 20 hours on one machine and 7 of the 10 on the other, the second of seven days with new seeds on both machines — decided none of them, and the second was stopped by the author's decision on 22 December 2026.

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

These lemmas are what the encodings implement. The SAT encoding E1 has line variables, order-encoded j_σ and k_P, for every plane and direction the rows fixing j_σ (Lemma 2.5), the vertical flag rows k_P + j_σ (Lemma 2.6), the profile rows of Lemma 2.8 and the line rows (S1); as shown in [step3, §1] the C1 plane-direction rows together with the vertical flag rows imply (S1), and the profile rows fix x. The integer model E2 has the line rows (S1), the plane rows of Lemma 2.5, the profile moments of Lemma 2.8 and the two moment rows (S2) and Lemma 2.4. They were checked on a known class of parameter 40: the index computed from the line sums is integral, its degrees are 40 + 10k, the plane types are 3, 4 and 6, and Lemmas 2.4, 2.7 and 2.8 hold with equality (§7, check C4).

## 3. Which parameters can occur

**Theorem 3.1** (the spectrum, using the projective parameter list of [AG39B, §9]). Let L be a class of AG(3,9) with parameter x. Then

```
x ∈ {0, 1, 36, 40, 41, 45, 80, 81}.
```

*Proof.* In two steps. First, the elementary conditions. Lemma 2.3 gives 0 ≤ x ≤ 81 and Lemma 2.4 gives 10 | x(91−x), i.e. x ≡ 0, 1, 5 or 6 (mod 10), 34 values; the affine condition x(x−1) ≡ 0 (mod 20) of [DMSS20, Cor. 4.3], which every affine class satisfies, keeps the 18 of them with x ≡ 0, 1, 5, 16 (mod 20). For each of the 34 values, the existence of 729 integers k in the box −x/10 ≤ k ≤ (91−x)/10 with the two moment sums (S2) and Lemma 2.4 was tested by a CP-SAT model over the multiplicities of the at most ten admissible values (`spectrum_check.py`, A1; the solver status is recorded and no case was unknown); sixteen values survive, and all sixteen satisfy the congruence. Second, the projective list. By Lemma 2.11 the class L, and by Lemma 2.10 its complement, are Cameron–Liebler classes of PG(3,9) with parameters x and 81−x; the values 0, 1, 80 and 81 are the trivial ones (Theorem 3.2). By [AG39B, §9] a non-trivial class of PG(3,9) has parameter y with y or 82−y in {26, 30, 32, 36, 37, 40, 41}. Of the twelve other values of the list, 16, 20, 21, 25, 60, 61 and 65 are not on that list; 56 passes it (82−56 = 26) but its complement 25 = 81−56 does not. This leaves 36, 40, 41 and 45 (45 = 81−36, 41 = 81−40), and with the four trivial values exactly 0, 1, 36, 40, 41, 45, 80 and 81 remain. *q.e.d.*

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

*Proof.* (1) is Lemma 2.3 with x = 36 and 0 ≤ u_P ≤ 91. For (2), Lemma 2.8 forces the nine types of a parallel class to be nine non-negative integers with sum 36 and sum of squares 162. If one of them were 0, the other eight would have sum 36 and sum of squares 162, but eight integers with sum 36 have sum of squares at least 4·16 + 4·25 = 164 (the balanced multiset 4,4,4,4,5,5,5,5). If one entry were j ≥ 8, the other eight would have sum 36 − j and sum of squares 162 − j², less than the minimum over eight integers with that sum: for j = 8 the minimum is 100 (against 98) and for j = 9 it is 93 (against 81). So every entry lies in [1,7]. (3) is the enumeration of the nine-tuples with sum 36 and sum of squares 162, all of whose entries then lie in [1,7] by (2); there are 12 of them (`spectrum_check.py` (B), Table 2). (4) is Lemma 2.9. *q.e.d.*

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

The collineation group of AG(3,9) is AΓL(3,9), of order 2·9³·|GL(3,9)|. A class with a non-trivial stabiliser has one of prime order, so it suffices to exclude invariance under an element of prime order.

**Lemma 5.1** ([AG39B, Appendix A]). Every subgroup of prime order of AΓL(3,9) is conjugate to one of twelve, generated by

```
v ↦ −v,   diag(−1,−1,1),   diag(−1,1,1),   v ↦ v^3,   v ↦ v + e1,   v ↦ v + v3 e1,
v ↦ v + v3 e1 + e2,   v ↦ v + v3 e1 + e3,   v ↦ J3 v,   B ⊕ 1,   v ↦ ω^104 v,   v ↦ ω^56 v,
```

where J₃ is the regular unipotent matrix, B ∈ GL(2,9) has order 5, ω is a Singer element of GL(3,9), v₃ is the third coordinate of v, and v ↦ v^3 is the componentwise Frobenius map of GF(9). The orbit counts of the twelve on points, lines and planes are 365/3731/455, 369/3731/419, 405/3771/455, 378/3744/429, 243/2511/333, 297/2565/333, 243/2511/279, 243/2457/279, 249/2463/279, 153/1475/171, 105/1053/117 and 57/567/63.

The maps and the counts above were recomputed in C5 (`sym12.py`); they agree with [AG39B, Appendix A]. The completeness of the list of twelve is cited from [AG39B, Appendix A] and not re-derived. Note that the working note [runbook] prints 405/3771/455 on the row labelled "homology" and 369/3731/419 on the row labelled "line2"; the counts of the two rows are exchanged there. The maps and the counts above are the ones we use, and the record names `homology` and `line2` of Table 3 keep the working note's maps, not the geometric names: `homology` is diag(−1,−1,1), the half-turn of Proposition 5.4, and `line2` is diag(−1,1,1), the homology.

**Proposition 5.2** (point reflection). No class with parameter 36 is invariant under v ↦ 2c − v.

*Proof.* Take the centre as origin. An invariant class has k_{−v} = k_v, so on each of the 91 lines through 0 the nine points contribute k₀ plus four pairs of equal index, and the line sum is k₀ + 2a. Its parity is that of k₀, and the two admissible values 0 and 9 have different parities, so all 91 lines through 0 have line sum 0 or all have line sum 9. The degree of 0 is then 0 or 91, but by Lemma 2.3 it is 36 + 10k₀, which is never 0 or 91. *q.e.d.*

**Proposition 5.4** (the half-turn). No class with parameter 36 is invariant under an involution that fixes an affine line A pointwise and acts as −1 on a complementary direction plane: in coordinates, diag(−1,−1,1).

*Proof.* Let g be such an involution, P ∈ A, and σ_P the plane through P on which g is the point reflection in P. The ten lines of σ_P through P are fixed by g and their points other than P come in pairs of equal index, so each has k-sum k_P + 2a ∈ {0,9} and is a class line exactly when k_P is odd. Of the eighty-one lines through P outside σ_P, one is A and the other eighty come in pairs with equal line sums. Hence u_P ≡ y_A + 10[k_P odd] ≡ y_A (mod 2), where y_A ∈ {0,1} is 1 exactly when A is a class line; but u_P = 10k_P + 36 is even, so y_A = 0 and Σ_{P∈A} k_P = 0. By Lemma 2.6 the number of class lines through P in σ_P is k_P + j_{σ_P}, which is 0 or 10. If k_P is even then k_P = −j_{σ_P} lies in [−7,−1] ∩ [−3,5], so k_P = −2; if k_P is odd then j_{σ_P} = 10 − k_P ≤ 7, so k_P ∈ {3,5}. Nine numbers from {−2,3,5} with sum 0 would need 5b + 7c = 18 with a + b + c = 9, which has no solution in non-negative integers. *q.e.d.*

**Corollary 5.3.** No class with parameter 36 is invariant under an element of order 4 whose square is a point reflection or a conjugate of diag(−1,−1,1) (for example v ↦ ω¹⁸²v squares to −1): an invariant class would be invariant under its square (Propositions 5.2, 5.4).

**Theorem 5.5.** A class with parameter 36 is invariant under no point reflection and under no conjugate of diag(−1,−1,1). If its stabiliser in AΓL(3,9) is non-trivial, it contains a conjugate of one of the ten subgroups of Table 3 that are marked not decided there.

*Proof.* By Lemma 5.1 a non-trivial stabiliser contains an element of prime order, conjugate to one of the twelve maps. The point reflection −v is Proposition 5.2, and it is also excluded by satisfiability (Table 3, row `neg`). The half-turn diag(−1,−1,1) is Proposition 5.4, and it is also excluded by satisfiability: the encoding E1 of [step3] restricted to classes invariant under the group — one variable per orbit of points, lines and planes, the line rows, the plane rows and the profile rows generated once per orbit — is unsatisfiable for diag(−1,−1,1), and the unsatisfiability is certified by a DRAT proof checked by drat-trim and its LRAT by the verified checker cake_lpr (Table 3, row `homology`; §7, C3). For diag(−1,1,1) no certificate was obtained: its general-mode instance is one of the ten undecided classes. The same encoding is unsatisfiable for the twelve symmetry-restricted instances in the two-value case, where a class would be a set of type (3,6) and [AG39] says there is none; that regression, 12/12 on each machine, is §7, C2. *q.e.d.*

The ten undecided instances are the honest limit of this text. Their sizes are those of the general encoding with the point line sums, 3.6 to 16.0 million clauses; each was built on both machines from the same code, and the instances are byte-identical (§7, C6). In a first campaign, stopped after 20 hours 27 minutes (15 December 2026, 11:38Z), the ten instances ran on h2 and seven of them (all but ord5, ord7 and ord13) ran on h1 with the same default seed 0; so the second host supplied no additional seed; the stops came at different moments, so the proof files differ in length. A second campaign used new seeds (11 on h1, 13 on h2) and ran each of the ten on each machine; it was stopped by the author's decision after 6 days 23 h 46 m on h1 and 6 days 23 h 44 m on h2 (15–22 December 2026, 13:32Z), with proofs reaching 18.3 GiB on h1 and 29.0 GiB on h2. Every one of the twenty logs of the second campaign ends without an s-line, so the state of each is *not decided*, which is not the same as satisfiable. They are recorded, not claimed: Table 3 marks each row with its state, `RUNS.md` in the deposit carries the sizes, the instance hashes and both campaigns, and §9 says what is missing.

## 6. The open question

The question of Problem 1.1 is still open.

What a class with parameter 36 must look like is now fixed quite tightly: 3276 lines, 36 in every direction, indices in [−3,5] with moments sum k = 324 and sum k² = 1782, no plane free of class lines, plane types in [1,7] and the profile condition of Table 2 at every parallel class. The two-value case, in which k takes only the values −1 and 2, is the set of type (3,6) and is excluded by [AG39]; the class, if it exists, therefore has at least three index values and at least one point whose index is not −1 or 2.

The search that would decide the question is out of reach at the budgets tried with the encodings we have. The two general-mode campaigns of §5 point the same way: neither 20 hours on the seeds tried nor about seven days on another decided any of the ten instances. The step-3 report [step3] measured the cost of a cube-level normal-form search: the general encoding with line sums is reported there as more than four times slower than the AG39-style encoding on AG39's own cube, and none of the five cube levels tried — the AG39 cube with general domains, a sampled B-set cube, a plane of type 1, a point of index 5 and a fixed profile — was decided in ten to twenty minutes, nor was the positive control (the vertical quotient of a known class with parameter 40) refound in ten minutes. The runbook's stop rule [runbook] is that if no cube is decided within 24 hours of CP-SAT with 32 workers and the B-set cube is not decided within 72 hours of kissat, the full question is out of reach with these encodings; we ran the five cubes at a much smaller budget (600 s of CP-SAT with 32 workers and 1200 s of kissat per cube, §7) and only recorded that no cube was decided at that budget, so no normal-form search is sized by these runs.

Two routes remain. A mathematical one: prove that some extreme index must occur — k = 5, k = −3, a plane of type 1 or of type 7 — which would restrict the search to a small normal form (whether that search is then feasible is not shown here). A computational one: improve the encoding, for instance by adding the residue information that k mod 3 lies in the dual of the ternary line code, of dimension 176 (reported in [step3]), which is too large to enumerate directly but might be usable through a few strong linear functionals.

## 7. Verification

All records are in the deposit under `verification/` (and the layer records REVIEW_TRIAGE.md, LAYER13_BLIND.md, LAYER14.md, LAYER15_CLAIMS.md, STATEMENT_SHEET.md at its root); every number below is a line of `verification/results_h1.jsonl` or `verification/results_h2.jsonl`, of `RUNS.md`, or of the check record named in the table (numbers quoted from [step3] are marked as such). The paper was reviewed independently (layer 12: three full reports on one frozen text), its statements were blind-restated (layer 13) and restatement-audited (layer 14) and its claims checked against the prior-art gate (layer 15); there is no Lean object for layers 10 and 11.

Machines: the computations were run on two independent machines, called h1 and h2 in the records — h1 with 32 x86-64 cores and 30 GB of memory, h2 with 18 arm64 cores and 48 GB. Solvers and checkers, the same on both machines: kissat 4.0.4 (commit `8af8e56f`), drat-trim (commit `2e3b2dc0`), cake_lpr (release of 1 November 2026; HOL4 `9783a499`, CakeML `665f9b21`) and CP-SAT 9.15.6755 (second model, check C9). cake_lpr is invoked with `--CML_HEAP_SIZE=8000` (MiB) on these sixteen-million-clause instances, because its default heap runs out at this size; the 41-million-clause control of C1 needs `--CML_HEAP_SIZE=20000`. The check records written with the option set carry the value in a `heap` field.

| check | what it establishes | result |
|---|---|---|
| C0 smoke | the gadget tests of the encoding (C0a) and the twelve group actions (C0b) | 9 gadget families, 0 failures; 12/12 orbit counts agree |
| C1 controls | the encoding fixes all 7371 line variables to the known class of parameter 40 | x = 40 accepted (SAT, 5.5 s); one of those fixed bits changed from 1 to 0: UNSAT, DRAT verified by drat-trim and its LRAT by cake_lpr (heap 20000) |
| C2 regression | the two-value case, the twelve symmetry-restricted instances (a regression against a consequence of [AG39], not a re-derivation of its theorem) | 12/12 unsatisfiable, drat-trim VERIFIED, cake_lpr VERIFIED |
| C3 general | the general case, one instance per class (Theorem 5.5) | 2/12 SAT-decided: `neg` and `homology` = diag(−1,−1,1), the half-turn, both UNSAT with drat-trim and cake_lpr VERIFIED; the half-turn is also Proposition 5.4; 10 recorded as not decided after a 20-hour campaign and a second, seeded campaign of seven days |
| C4 index model | the lemmas of §2 re-checked on the known class of parameter 40 | degrees and moments exact; plane types 3, 4, 6; Lemmas 2.4, 2.7, 2.8 with equality; flag bounds hold on every flag |
| C5 groups | the twelve orbit counts of Lemma 5.1 | exact match on points, lines and planes (same run as C0b) |
| C6 cross-host | the two machines generate the same instance | CNF byte-identical for all twelve classes; no second CNF encoding |
| C7 spectrum | the moment filter of Theorem 3.1 | 34 candidates, 16 survive (the CP-SAT status of each is recorded; no UNKNOWN); the step from 16 to 8 is the cited list through Lemma 2.11 |
| C8 profiles | the twelve profiles of Theorem 4.1(3) | 12 moment-admissible multisets, entries in [1,7] |
| C9 second model | the index model in CP-SAT, one instance per class (900 s cap; repeated runs listed in `RUNS.md`) | INFEASIBLE for `neg` (1 s), `homology` (132 s) and `ord13` (90 s and 62 s in its two runs); UNKNOWN for the others; no certificate, and no result of C9 is used in any proof |

The instances were generated on each machine from the same code, and the CNF files are byte-identical for all twelve classes (C6), which fixes the encoding; the variable and clause counts of all twelve classes agree with Table 1 of [runbook]. The SHA-256 prefixes of that table could not be reproduced for our files (the DIMACS comment line is part of the hashed bytes and the note does not record the comment it used), so we do not claim the bytes are the old ones; our hashes are in `verification/cnf_sha256.txt`.


**Table 3.** The twelve general-mode instances of Theorem 5.5 (x = 36, vertical flags, point line
sums, orbit quotient by the group of Lemma 5.1).

| class | generator | order | vars | clauses | SAT | s | proof MB | drat-trim | cake_lpr | machine |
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

The row `homology` (diag(−1,−1,1), the half-turn) is settled both by its satisfiability run and by Proposition 5.4; the row `line2` (diag(−1,1,1)) is one of the ten undecided classes.

Table 3 gives the runs. The largest instance has 16.0 million clauses; the `s` column is the driver's elapsed time to reaping (the wall-clock time on one core per class, an upper bound for a queued run), and the proof checks are those of the machine named. The comments of the campaign-1 `stopped` records were written by the stopping script and are not reproduced by the deposited driver.

The ten general-mode instances that SAT did not decide were searched in two campaigns. In the first campaign (started 14 December, stopped after 20 hours 27 minutes on 15 December 2026 at 11:38Z; proofs 1.5–3.7 GiB on h1 and 3.2–7.6 GiB on h2) the ten instances ran on h2 and seven of them (all but ord5, ord7 and ord13) ran on h1, both machines with the default seed 0; so the second host supplied no additional seed; the stops came at different moments, so the proof files differ in length. Because of that determinism the second campaign was launched with new seeds — seed 11 on h1 and seed 13 on h2, ten instances on each machine — and ran from 15 December 2026, 13:46Z (h2: 13:48Z), to 22 December 2026, 13:32Z, 6 days 23 h 46 m on h1 and 6 days 23 h 44 m on h2, with no time limit; it was stopped by the author's decision. No log of either campaign has an s-line — 0 of 10 decided in either campaign. At the stop the partial DRAT files of the second campaign had reached 7.1–18.3 GiB on h1 and 13.1–29.0 GiB on h2 (120.3 and 196.5 GiB in all); they are partial search output, not certificates, and nothing is claimed about the ten instances. `RUNS.md` lists the final sizes, the instance hashes and the process ids, and `verification/campaign2_stop.json` holds the stop record.

Run D (the five cubes, §6) was run at 600 s of CP-SAT with 32 workers and 1200 s of kissat per cube, far below the runbook's stop budget; no cube was decided, and we report it as a measurement of the encodings, not as a step towards the theorem; no separate outcome record of Run D is deposited and its numbers are those of [step3]. The nine cubes of the split of the `tvb3` instance (the index of one point orbit fixed to each of its nine values) were also run, and `RUNS.md` records 6018–6078 s of kissat per cube with no answer in any of the nine, so none was decided within about 100 minutes.

What was not done: there is no Lean formalisation of any statement in this paper; layers 10 and 11 have no object. The proofs of §2, §4 and §5 are prose; Theorems 3.1 (moment filter C7) and 4.1(3) (C8) rest in part on machine records, each a program in the deposit with its output, and Theorem 5.5 rests on Propositions 5.2, 5.4 and Lemma 5.1 (the two SAT certificates agree with two of its cases). C1 fixes the entire line vector of the known class of parameter 40 and changes one bit; it is not a search test, and no satisfiable control exercises the orbit-quotient path (the two SAT-certified general exclusions, `neg` and `homology`, also have the hand proofs of Propositions 5.2 and 5.4, so Theorem 5.5 does not rest on them). The twelve general runs use the encoding of [step3] unchanged except for the twelve group actions, which are ours; C9 reports INFEASIBLE for `ord13` twice as an uncertified solver answer. No HiGHS run is reported. A class invariant under the quotient group has k and the line indicators constant on the orbits, and then every row of the quotient encoding is the corresponding row of E1 on the orbit values with multiplicities; conversely, as in [step3, §1], the C1 rows, the vertical flag rows and the C3 profile rows of E1 give (S1) and fix the parameter x, so a solution of the quotient encoding is an invariant class. The gadget tests and the symmetry reduction are those of [step3] and `sym12.py`.

## 8. Prior art

Cameron–Liebler line classes of projective spaces are Cameron and Liebler's (1982). The affine case is not new: D'haeseleer, Mannaert, Storme and Švob [DMSS20] define Cameron–Liebler line classes in AG(3,q) by a constant intersection property with line spreads (Definition 3.1), prove that an affine class is a class of PG(3,q) with the same parameter (Theorem 3.2), give equivalent descriptions (Theorem 4.1), and prove the congruences |line(π) ∩ L| ≡ 0 (mod q+1) and |star(p) ∩ L| ≡ x (mod q+1) (Lemma 4.4) from which the integer index k_P and the plane type j_σ of §2 are read; they also give classification results and construct an example from projective classes. D'haeseleer and Ihringer [DI21] study Cameron–Liebler k-sets in AG(n,q) in the same spirit, and the survey [Ih24] collects the state of the art. Definition 2.1 and Lemmas 2.2, 2.3, 2.5 and 2.6 are therefore a re-derivation of the index form of [DMSS20]; we claim no priority for them.

What is *not* settled by that literature, as far as the searches below reach, is the parameter 36 case of AG(3,9). The gate record of [AG39] checked the congruence result [DMSS20, Corollary 4.3], x(x−1) ≡ 0 (mod 20), and found that 36 is not excluded by it.

Searches run for this paper, 14 December 2026: a full-text web search for "affine Cameron–Liebler" with "AG(3,9)" and for "Cameron–Liebler line class parameter 36" (the six results inspected were [DMSS20], [DI21], [Ih24], Rodgers, Feng and the CDC 2021 talk of Mannaert); arXiv listings for 2002.02700, 2411.16288 and 1406.6526; and the bibliographies of [AG39B] and [CL8] entry by entry. Coverage limits: a search cannot see a result stated inside a paper on a different space, and no result of this paper should be read as a claim of first-ness. The statements we have not seen elsewhere are the affine spectrum of Theorem 3.1, the per-plane second moment of Lemma 2.7 in this exact form, the twelve profiles of Theorem 4.1(3), Proposition 5.4, and Theorem 5.5.

## 9. What is not claimed

No Lean formalisation. Ten of the twelve instances of Theorem 5.5 are not decided: their general-mode SAT runs were stopped after twenty hours and seven days in two campaigns (proofs of 1.5–3.7 GiB on h1 and 3.2–7.6 GiB on h2 for the first, 7.1–18.3 GiB on h1 and 13.1–29.0 GiB on h2 for the second), and no claim is made about them; the partial DRAT files are not certificates. The second model (C9) reports INFEASIBLE for `ord13` twice; it is an uncertified solver answer and is not used. The spectrum of Theorem 3.1 uses the projective parameter list of [AG39B, §9], cited and not re-derived, through the projective-completion lemma (Lemma 2.11); the completeness of the list of prime-order classes in Lemma 5.1 is cited from [AG39B, Appendix A] and not re-derived (only its orbit counts are re-checked, C5). The existence question is untouched, and Remark 4.3 states only the transfer to PG(3,9) and the parameter 37 of L ∪ Line(H∞), nothing about the general classes of PG(3,9). The step-3 encoding and its measurements are used as they stand; we did not rebuild the AG39-style encoding, and the timing comparisons of §6 are those of [step3]. No HiGHS run is reported. No satisfiable control exercises the orbit-quotient path, and C1 fixes the whole line vector instead of imposing a single absent line.

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The research idea, the choice of problem and the direction of the work were the author's, and the assistant worked under the author's direction throughout. The author reviewed the paper, checked each numbered statement against its informal counterpart by hand, and takes responsibility for all content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the paper says so in its verification section. No numbered result of this paper is stated in Lean or checked by the Lean kernel: none has a Lean formalisation, and each rests on its prose proof, on a checked machine computation recorded in the deposit, or on both; §7 says which, and there is no Lean counterpart against which they could be checked.

## References

* P. J. Cameron and R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear Algebra Appl. 46 (1982) 91–102.
* J. Bald, *There is no set of type (3,6) in AG(3,9)*, preprint, 2026; deposit and proofs at github.com/jpbald93/ag39-type36-lean. [AG39]
* J. Bald, *Affine two-intersection sets and the q = 9 Cameron–Liebler classes in PG(n,9), n ≥ 4: a machine-checked reduction*, preprint, 2026. [AG39B]
* J. Bald, *Cameron–Liebler line classes of PG(n,7) and PG(n,8)*, preprint, 2026 (v1.2.4). [CL8]
* J. Bald, *Affine Cameron–Liebler classes of AG(3,9) with parameter 36: encodings, regression against AG39, first probes* (step 3), working note, 14 December 2026. [step3]
* J. Bald, *Runbook: machine runs for the AG(3,9) paper*, working note, 14 December 2026. [runbook]
* A. Biere, K. Fazekas, M. Fleury and M. Heisinger, *CaDiCaL, kissat, paracooba, plingeling and treengeling entering the SAT Competition 2020*, SAT Competition 2020.
* J. D'haeseleer, J. Mannaert, L. Storme and A. Švob, *Cameron–Liebler line classes in AG(3,q)*, Finite Fields Appl. 67 (2020) 101706; arXiv:2002.02700. [DMSS20]
* J. D'haeseleer and F. Ihringer, *Cameron–Liebler k-sets in AG(n,q)*, Electron. J. Combin. 28(4) (2021) P4.11. [DI21]
* F. Ihringer, *A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs*, arXiv:2411.16288. [Ih24]
* M. J. H. Heule, *The DRAT format and DRAT-trim checker*, arXiv:1610.06229.
* Y. K. Tan, M. J. H. Heule and M. O. Myreen, *cake_lpr: verified propagation redundancy checking in CakeML*, in Tools and Algorithms for the Construction and Analysis of Systems (TACAS 2021), LNCS 12652.
* M. Rodgers, *Cameron–Liebler line classes*, arXiv:2006.16352.
* T. Feng, K. Momihara and Q. Xiang, *Cameron–Liebler line classes with parameter x = (q²−1)/2*, arXiv:1406.6526.
* Google OR-Tools, CP-SAT solver, version 9.15.6755.
