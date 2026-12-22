**Verdict: major revision** — the hand proofs of §2, Theorem 4.1 and Propositions 5.2/5.4 hold, but Corollary 5.3 (and the "no element of order 4" clause of Theorem 5.5) is false as argued, Remark 4.3 contradicts the proof of Theorem 3.1, and the records disagree with the paper and with each other in several places.

**F1 (major) — §5, Corollary 5.3 and Theorem 5.5.** "No class with parameter 36 is invariant under an element of order 4: such an element has a square equal to a point reflection" is not true of every element of order 4. The square is an involution of AGL(3,9) and can be any of the three linear classes. For example diag(i,1,1) with i² = −1 squares to diag(−1,1,1), which is `line2`, one of the ten undecided classes. Only order-4 elements whose square is conjugate to −1 (Proposition 5.2) or to diag(−1,−1,1) (Proposition 5.4) are excluded. Theorem 5.5 repeats the overclaim ("under no element of order 4"). Fix: restrict the corollary to those two cases, or delete it, since the prime-order reduction does not use it.

**F2 (major) — Remark 4.3 against Theorem 3.1, §1 and Problem 1.1.** The proof of Theorem 3.1 needs "both are classes of the projective completion", and Problem 1.1 says a positive answer "would give … line classes of PG(3,9)". Remark 4.3 says the affine class "is not a projective class". These cannot both stand, and the remark is the one that is wrong in the standard sense.
- The flag criterion |Star(P)∩L| + |Line(π)∩L| = x + 10·|Pencil(P,π)∩L| holds in all three cases. For P affine and π affine it reads x+10k_P+10j = x+10(k_P+j). For P at infinity and π affine it reads x+10j = x+10j, by Lemmas 2.8 and 2.4. For P at infinity and π = H∞ it reads x = x.
- So L is a projective class of parameter 36, and L together with the lines of H∞ has parameter 37.
- Fix: add this short proof as a lemma (Theorem 3.1 depends on it and currently only asserts it), and rewrite or delete the "not a projective class in the weight form" sentence.

**F3 (major) — §5/§7/§9 against the C9 record.** `RUNS.md` C9 and `VERIFICATION.md` report the CP-SAT index model as INFEASIBLE for `ord13`, twice (90 s and 62 s), and for `neg` and `homology`. The paper never mentions C9 and lists `ord13` as "not decided" after about 17–25 GiB of kissat proof. Either this is an uncertified exclusion that should be reported as such, or it signals a discrepancy between the second model and the SAT encoding. Fix: report C9 in §7 and §9, state that it is uncertified, and reconcile it with the undecided SAT run, ideally by a hand argument or a cubed, certified run for `ord13`.

**F4 (major) — `VERIFICATION.md` against the paper, `RUNS.md` and `sym12.py`.** The verification record is stale and contradicts v0.12.
- It says "`homology` (diag(−1,1,1))" and "`line2` (the half-turn diag(−1,−1,1)) is excluded by the hand proof".
- It says "the other nine are not decided" and "The nine undecided general-mode instances", while its own campaign section says ten.
- The code (`homology` = (−v₀,−v₁,v₂), 9 fixed points, 369/3731/419), the orbit output, the C9 orbit counts and `RUNS.md` all support the paper's reading: `homology` is the half-turn and ten are undecided.
- Fix: correct the record. The label is also a misnomer, since geometrically the homology is diag(−1,1,1), as the paper's own version note says. Rename the label or say so once.

**F5 (major) — §5/§7, campaign 1.** The paper says the ten instances "were searched twice on each of two machines". The campaign-1 table in `RUNS.md` has 14 rows, not 20: `ord5`, `ord7`, `ord13` appear on h2 only and `tv`, `tvb2`, `tvb3` on h1 only. This contradicts the sentence above that table ("Every one of these was running on both machines"). In addition, campaign 1 used seed 0 on both machines and kissat is deterministic, as the paper itself says, so the two machines were not independent searches. Fix: supply the six missing rows or correct the claim, and describe the effort as three seeds (0, 11, 13).

**F6 (major) — §3, Theorem 3.1.** Five problems with the proof and its record.
- The step from 16 to 8 values rests entirely on the parameter list of [AG39B, §9], an unpublished preprint of which this text is to become Section 12. Say explicitly that §9 does not depend on §12. The abstract's "pinned down" should carry the same condition.
- `spectrum_check.py` outputs sixteen values under both `k_multi` and `spectrum`. The eight are not a machine record, so the C7 result "8 surviving parameters" is a hand step. This contradicts the abstract's "Every count in the paper is a machine record".
- `counts_feasible` treats a CP-SAT UNKNOWN (20 s limit) as infeasible, because `if ok:` is false for None. That is the unsound direction for an exclusion, and it is not an "exhaustive count". Fix: abort on UNKNOWN and log the status.
- The DMSS congruence does no work. Σk² ≡ Σk (mod 2) already gives x(x−1) ≡ 0 (mod 20). Say so or drop the citation.
- The argument "both x and 81−x … not among the trivial ones" should be phrased with the full projective list, including the trivial parameters 0, 1, 2, 80, 81, 82. The integrality of x (from u_P = x + 10k_P) should be stated. The complement is cited as [DMSS20, Lemma 3.7] here but is Lemma 2.9 of the paper.

**F7 (major) — §3, Theorem 3.2 and the table.** Parameter 41 has no proof and no record; "the affine two-intersection classes of the earlier searches" is not a citation. Fix: 41 = 81 − 40 by Lemma 2.9. For 40, the proof is C4 (line sums exact, Σk = 360), not the solver accepting it in C1; cite C4 and give the provenance of `x40_full.json.gz`. The name "two-intersection classes" also conflicts with the next sentence ("36 and 45 are the only parameters in the two-weight range") and with C4, which finds k ∈ [−4,2] and plane types 3, 4, 6.

**F8 (minor) — §3, dangling reference.** "has k ∈ {−1,2} (Lemma 4.1)": there is no Lemma 4.1, and Theorem 4.1 does not state this. The claim is true: a two-valued index needs difference 1, 3 or 9, and the moments leave only {−1,2}. But it is unproved here, and §6's "at least three index values" depends on it. Fix: state and prove it.

**F9 (minor) — §4, wrong profile.** "only the profile 3 3 3 3 3 6 6 6 6 occurs (three planes of type 6 and six of type 3)": the printed multiset has five 3s and four 6s and sums to 39. It should read 3 3 3 3 3 3 6 6 6. The fact that two-weight plane types are 3 or 6 (j(9−j) = 18) is used but not proved. The "uniform … 144 … 162" sentence appears twice, and "The single most informative row is the balanced one" and "extreme profiles" have no defined meaning.

**F10 (minor) — §2, slips.**
- "a plane has 81 points and 90 lines, ten in each of its ten directions" should read nine in each; Lemma 2.4 has it right.
- Lemma 2.8's proof says "the parallel class with normal d". Planes with normal d do not contain direction d. It should read "any parallel class of planes containing the direction d".
- Definition 2.1 cites "(S1) and (S2) above", but the displays in §1 are unlabelled.
- "plane types are integers in [3,6]" should read {3,4,6}.
- The abstract's "at least one … class lines" should read at least ten.
- Theorem 4.1(2)'s case j = 10 is vacuous, since j ≤ 9.

**F11 (minor) — §7, tvb3 cubes and Run D.** "none was decided within three hours": `RUNS.md` shows the nine cubes at 6018–6078 s, about 1.7 h, with blank answers. No CP-SAT record of the cubes is supplied. Run D (five cubes) has no outcome record in the supplied files at all. Fix: correct the time and deposit or cite the records.

**F12 (minor) — §7/Table 3, solve times.** `campaign.py::_reap` records the time until the process is reaped in launch order, not the solve time. The A1 table shows it: 3424.4, 3424.5 and 3424.6 s on h1 for `ord13`, `ord7` and `ord5`, against 8.9 s for `ord13` on h2. "solve times are wall-clock on one core per class" is therefore only an upper bound, and this includes the 646 s for `homology`. Fix: take the times from the kissat logs.

**F13 (minor) — §7, details not matching the records.**
- The duration 13:46Z on 15 December to 13:32Z on 22 December is 6 d 23 h 46 m (44 m on h2), not 45 m.
- C1 "SAT, 5 s": the record says 5.5 s.
- The C1 cake_lpr check needed `--CML_HEAP_SIZE=20000`, since 8000 runs out on the 41-million-clause control. §7 mentions only 8000.
- "the eleven general runs" should read twelve.
- Solver commits, the CP-SAT and HiGHS versions and the cake_lpr release date are not in the supplied records, and no HiGHS run is recorded anywhere.
- The campaign-1 `stopped` records with a `note` field cannot be produced by the deposited driver; say how they were written.
- C0 and C5 are the same run of `sym12.py`, listed as two checks.
- "independently of [AG39B]": `sym12.py` relies on `sym.py` (`induced`, `singer`, `order`), which is not supplied.

**F14 (minor) — §6, unsupported number.** "the dual of the ternary line code, of dimension 176" has no record or citation. The step-3 timings ("more than four times slower", five cubes, positive control "not refound in ten minutes") are quoted from an unavailable note. Mark these as quoted and unverified, or deposit the records.

**F15 (minor) — controls.** C1 is run with `group=None` at x = 40 and with every line fixed. No satisfiable control exercises the orbit-quotient path, and all quotient results are UNSAT. Both certified exclusions (`neg`, `homology`) have hand proofs, so Theorem 5.5 does not depend on the encoding, and the paper should say so. A satisfiable quotient control is still needed before any further UNSAT from this encoding is trusted.

**F16 (minor) — statement apparatus.**
- Definition 2.1 and Lemma 2.1 share a number.
- Problems 1.1 and 6.1 are the same problem.
- Remark 4.3 has no 4.2 before it.
- The parameter table is unnumbered, and Tables 2 and 3 follow with no Table 1.
- "A1" denotes both the spectrum step and the two-weight regression in `RUNS.md`.
- "Run D", "B-set cube", "E1/E2" and "layer-12/13/14/15 records" are undefined or have no counterpart in the records.
- Residual numbering survives in the code docstrings: "Lemmas 4.1, 4.2" and "j in [0,10]" in `spectrum_check.py`, "Lemma 11.1" in `sym12.py`, and "the system is square" in `index_check.py`.
- Theorem 5.5 should say "a conjugate of one of the ten maps".

**F17 (minor) — §8/§9, prior art and scope.**
- §8 describes [DMSS20, Cor. 4.3] as excluding "parameters not congruent to 0 modulo 10", which would exclude 36. §3 states it as x(x−1) ≡ 0 (mod 20). Reconcile the two.
- "eight results inspected" lists six.
- The gate read only the abstract of [DMSS20], so "the index form … is one of them" is unverified. Read the paper and cite the definition at Definition 2.1.
- Feng's arXiv:1406.6526 is, as far as I recall (not checked here), the x = (q²−1)/2 construction for q ≡ 5 or 9 (mod 12). If so, "q ≡ 1 (mod 12)" is wrong, the gate's "neither bears on AG(3,9)" is wrong, and it is probably the source of the parameter 40 class, which should then be cited in Theorem 3.2.
- The "not seen elsewhere" list omits Proposition 5.4 and the spectrum, both of which the gate addendum names.
- §9's "by contrast" has no referent, and "counted orderings and gave 46" is implausible: the orderings of 6 6 6 3 3 3 3 3 3 alone number 84.
- "the last open case for PG(3,9)" is unsupported, given that the cited list also contains 26, 30, 32 and 37.
- §9 does not list F1, F3 or the dependence of Theorem 3.2 on an unprovenanced file.

**F18 (minor) — references and presentation.**
- Uncited entries: [draft5], Biere et al., Heule, Tan et al., Plaisted–Greenbaum.
- Cited without entries: Rodgers, Feng, CP-SAT, HiGHS.
- The Singer element is written both w and ω.
- Running text uses ASCII "w^104", "v^3" and "sum" rather than Unicode.
- The AI statement says the assistant "was used to write the Lean proofs" and "Every formalised statement is checked by the Lean kernel", although there is no Lean.
- `VERIFICATION.md` carries home-directory paths and process ids.

**F19 (informational) — checked, no issue.**
- Lemmas 2.1–2.7 and 2.9 are correct as proved, as are Theorem 4.1(1)–(4) and all twelve rows of Table 2 against `profiles36`.
- Proposition 5.2 is correct. Proposition 5.4 is correct: the parity step, k_P ∈ {−2,3,5}, and 5b + 7c = 18 having no solution.
- Lemma 5.1's count of twelve classes (4 + 5 + 1 + 1 + 1) and all point-orbit counts are consistent with the fixed-point counts in the output.
- Table 3 matches `RUNS.md` A2 in variables, clauses, 308/646 s, 144/87 MB and the VERIFIED flags.
- The following all match: 2/12 decided, 3.6–16.0 million clauses, 20 h 27 m, 7.1–18.3 and 13.1–29.0 GiB, the byte totals and 120.3/196.5 GiB, 1.5–3.7 and 3.2–7.6 GiB, 729/7371/819/91, 3276, 324 and 1782.
- The abstract has no citations; no host names appear; spelling is British; the partial DRAT output is correctly disclaimed.