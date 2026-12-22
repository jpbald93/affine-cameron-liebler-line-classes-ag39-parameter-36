**Verdict: no mathematical error found in v0.13; a short list of small gaps and inconsistencies remains, none of which affects a theorem.**

I recomputed the following by hand and found them correct:
- Lemmas 2.2–2.10 and the forward half of Lemma 2.11.
- The 34 → 18 → 16 → 8 chain of Theorem 3.1 (the two moment-admissible values dropped are 5 and 76).
- Theorem 4.1(2) and the completeness of the twelve profiles in Table 2.
- Lemma 4.2, Propositions 5.2 and 5.4, and Corollary 5.3 as restricted.
- The count of twelve conjugacy classes, and nine of the twelve orbit-count triples plus the point counts of the other three, in Lemma 5.1.
- The campaign durations.

**Remaining or new issues**

1. **Lemma 2.11, converse: the proof is incomplete.** The cited [DMSS20, Thms 3.2, 3.8] give a class in the spread sense of their Definition 3.1. Definition 2.1 needs an *integer* index k with (S1) and (S2), and the paper never proves the two definitions equivalent (§1 only asserts it). The converse is not used in any proof, so either drop it or add the short direct argument:
   - The weight is determined by w_Q = (deg Q − x)/90.
   - A point of H∞ has degree x because H∞ carries no class line, so w = 0 there.
   - k_P = (deg P − x)/10 is an integer by [DMSS20, Lemma 4.4] or the star/plane identity.

   Relatedly, §8 still does not describe Theorem 3.8, although change 9 says it does.

2. **Lemma 4.2: the restriction to a ∈ {−3,…,0} is not justified.** Add "the mean of k is 4/9, so a ≤ 0 < b". The values a = 1,…,5 give no solution with b > a anyway, so the result stands. Two miscitations of the same kind: sum k = 324 is (S2), not Lemma 2.3, here and in "the two moment sums of Lemmas 2.3 and 2.4" in the proof of Theorem 3.1.

3. **The encoding E1 is described three ways.**
   - §2 says E1 has the line rows, with plane and profile rows redundant in E2.
   - The proof of Theorem 5.5 says E1 has line, plane and profile rows.
   - The new soundness sentence in §7 and the Table 3 caption speak of "vertical flag rows", a term never defined.

   The converse half of that soundness sentence ("a solution of the vertical flag rows and the profile rows satisfies every line sum (S1)") is asserted without proof. It is not needed for UNSAT soundness; either prove it or mark it as taken from [step3].

4. **The `neg` SAT certificate is not mentioned where it should be.** Table 3, C3 and §7 record `neg` as UNSAT with both checkers VERIFIED. The abstract, §1 item 3 and the proof of Theorem 5.5 say only the half-turn is "also excluded by satisfiability". Make these agree.

5. **C9 row is ambiguous.** "INFEASIBLE for `neg`, `homology` and `ord13` (90 s and 62 s)" gives three instances and two times. §7 and §9 suggest both times are the two `ord13` runs; say so and give the `neg` and `homology` times. C6 still says "no second encoding" beside the new C9 "second model"; write "no second CNF encoding".

6. **"Every computational count is a machine record in the deposit" is overstated.** This appears in the abstract and as "every number below is a line of…" in §7. By the paper's own account, the Run D outcome (and the dimension 176 in §6) come from [step3] with no deposited record. Qualify both sentences.

7. **Campaign 1 wording.**
   - "A shared instance gave identical output" cannot be literal, since the two machines stopped at different proof sizes (§9). Say whether prefix agreement was actually checked or is inferred from kissat's determinism.
   - No reason is given for why h1 ran only seven instances.
   - The first-campaign proof sizes appear only in §9, not in §5, §7 or the pointer to `RUNS.md`.

8. **Small items.**
   - Corollary 5.3 uses Proposition 5.4 before it is stated; move it after.
   - Theorem 5.5 says "DRAT proof checked … by cake_lpr"; cake_lpr checks the LRAT derived from it, as the C1 row correctly says.
   - §8 still calls Corollary 4.3 "the one result of [DMSS20] that constrains the parameter". This is stale now that Lemma 2.11 uses their Theorem 3.2 to import the projective list.
   - Theorem 3.1 is stated unconditionally, while the abstract and §9 call it conditional on [AG39B, §9]. Put the hypothesis in the statement, or say "by [AG39B, §9]" there.