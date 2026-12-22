**Verdict: major revision.** The index-form lemmas, the hand proofs of Propositions 5.2 and 5.4 and the table numbers are sound, but three things need correcting before acceptance: the second step of the spectrum theorem rests on a transfer the paper itself disclaims; the order-4 exclusion is overstated; and the paper and records disagree on the class names, the campaign coverage and the CP-SAT second model.

**F1 (major) — §3, Theorem 3.1; Abstract; §1; §9.** The proof's second step says the class and its complement "are classes of the projective completion, so x and 81−x are both parameters of classes of PG(3,9)". This is neither proved nor cited.
- It contradicts Remark 4.3, which says the affine class "is not a projective class in the weight form" and makes "no claim about the parameter … of the projective completion".
- It also contradicts §9: "not a statement about Cameron–Liebler classes of PG(3,9)".

Without this step, only the 16 values of the moment filter (`k_multi`) are established. "Pinned down to eight values" in the Abstract and the eight-row table are therefore unproved. §9 lists only the cited projective list as a limit, not this transfer.

Fix: do one of the following.
- Prove, or cite precisely (e.g. from [DMSS20]), that an affine class with parameter x is a projective class with parameter x, and drop the disclaimer in Remark 4.3.
- Or state Theorem 3.1 as the 16-value result, with the 8-value list conditional on that transfer.

**F2 (major) — §5, Corollary 5.3 and Theorem 5.5.** The claim "No class … is invariant under an element of order 4: such an element has a square equal to a point reflection" is false as a general statement.
- diag(i,1,1), with i² = −1 in GF(9), has order 4 and squares to diag(−1,1,1). That is `line2`, which is undecided.
- diag(i,i,1) squares to the half-turn.
- Semilinear order-4 elements square to linear involutions of various types.

Only order-4 elements whose square is conjugate to −1 or to diag(−1,−1,1) are excluded. Fix: restrict Corollary 5.3 and Theorem 5.5 to those elements, or delete the corollary. It is redundant for the prime-order reduction anyway.

**F3 (major) — §5, §7, Abstract; RUNS "campaign 1".** The paper says the ten instances "were searched twice on each of two machines" and that there were "two campaigns on both of two independent machines". RUNS says "Every one of these was running on both machines".

The campaign-1 table has only 14 rows, not 20:
- ord5, ord7 and ord13 are absent on h1;
- tv, tvb2 and tvb3 are absent on h2.

So campaign 1 ran each instance on one machine for six of the ten classes. Fix: state the actual campaign-1 coverage, or supply the missing six records.

**F4 (major) — VERIFICATION.md, C3 bullet and "What was not done".** The verification record is stale and contradicts the paper and `sym12.py`:
- it reads "`homology` (diag(−1,1,1))" and "`line2` (the half-turn diag(−1,−1,1)) is excluded by the hand proof";
- it says "the other nine are not decided" and "The nine undecided general-mode instances".

The code maps `homology` to (−x,−y,z), with 9 fixed points and 369 point orbits, and the paper says ten are undecided. Fix: correct the record to match v0.12.

**F5 (major) — §7; VERIFICATION C9; RUNS C9.** The second model (C9) is absent from the paper's check table C0–C8, but the record has CP-SAT returning INFEASIBLE for `ord13` twice (90 s and 62 s). The paper lists `ord13` as undecided without mentioning this. HiGHS 1.16.1 is listed among the tools, but no HiGHS result is recorded anywhere. Fix:
- add C9 to §7;
- report the `ord13` CP-SAT infeasibility as uncertified evidence and explain why it does not count as decided;
- either report or remove HiGHS.

**F6 (minor) — §4, text after Theorem 4.1.** "only the profile 3 3 3 3 3 6 6 6 6 occurs (three planes of type 6 and six of type 3)" is wrong. That multiset sums to 39; the correct profile is 6 6 6 3 3 3 3 3 3. The paragraph "The single most informative row is the balanced one" refers to a row that does not exist and duplicates the text after Table 2. "The two extreme profiles" is undefined. Fix: correct the multiset, delete the duplicate paragraph and define "extreme" or drop it.

**F7 (minor) — §2, opening.** "a plane has 81 points and 90 lines, ten in each of its ten directions" is wrong, since 10·10 ≠ 90. Fix: "nine in each of its ten directions". The proof of Lemma 2.4 already uses nine.

**F8 (minor) — §2, Lemma 2.8 proof.** "the nine planes of the parallel class with normal d" contain direction d only if d·d = 0. Fix: "the nine planes of any parallel class of planes containing direction d".

**F9 (minor) — numbering apparatus.**
- "(Lemma 4.1)" in §3 is dangling; no Lemma 4.1 exists. The two-value claim is true (only {−1,2} satisfies both moments) but needs a printed argument.
- Definition 2.1 and Lemma 2.1 share the number 2.1.
- Remark 4.3 has no 4.2 before it.
- The parameter table is unnumbered, so there is "Table 2" and "Table 3" but no Table 1.
- "A1" denotes `spectrum_check` in Theorem 3.1 but the two-weight regression in RUNS.
- (S1) and (S2) are referenced in Definition 2.1 but never labelled in §1.
- Residual numbering survives in the deposit: "Lemma 11.1" (`sym12.py`) and "Lemmas 4.1, 4.2" (`spectrum_check.py`).

Fix: renumber and resolve every reference.

**F10 (minor) — §8 versus §3.** §8 says [DMSS20, Cor. 4.3] "excludes parameters not congruent to 0 modulo 10". Read literally, that would exclude 36. §3 attributes x(x−1) ≡ 0 (mod 20) to the same corollary. Further problems:
- Theorem 3.1 also applies [DMSS20, Lemma 3.7] to the index-form definition without citing the equivalence theorem.
- GATE says the paper "cites it as the source of the definition", but Definition 2.1 is unattributed.

Fix: quote the corollary correctly, cite the equivalence result and attribute the definition at Definition 2.1.

**F11 (minor) — §3 and C7; `spectrum_check.py`.**
- "decided by an exhaustive count over the multiplicities" is inaccurate. The script calls CP-SAT with a 20 s limit, and `if ok:` treats UNKNOWN as infeasible, so a timeout would silently drop a value. 5 and 76 are indeed infeasible by hand.
- The record contains no 16 → 8 step; C7's "8 surviving parameters" is not in `spectrum_check.json`.

Fix: log the solver status for each x, fail on UNKNOWN, and say that the record covers 34 → 16 only.

**F12 (minor) — §7, Table 3; RUNS ("wall-clock seconds on one core").** In `sat`/`_reap`, `solve_s` is the time until the driver reaped the process, measured in queue order. It is not the solve time. This shows in the records:
- A1 h1 times cluster at 3424.4–3424.6;
- `ord13` takes 3424.4 s on h1 but 8.9 s on h2, with identical 51 MB proofs.

Fix: use kissat's own "total real time" line, and relabel the existing column.

**F13 (minor) — §5, §7, RUNS.** "six days 23 hours and 45 minutes" matches neither machine:
- 15 Dec 13:46Z → 22 Dec 13:32Z is 6 d 23 h 46 m (h1);
- the h2 start at 13:48Z gives 6 d 23 h 44 m.

Fix: give both durations.

**F14 (minor) — §7 and §6, cube runs.**
- "none was decided within three hours" is not supported: the RUNS tvb3 split shows 6018–6078 s, about 1.7 h, with an empty answer column.
- §6 says the cubes ran "on one core", while Run D used 32 CP-SAT workers.

Fix: report the recorded times and the actual budgets.

**F15 (minor) — §7, C1.**
- §7 says cake_lpr runs with heap 8000. VERIFICATION says the C1 negative control needed `--CML_HEAP_SIZE=20000` because heap 8000 ran out on the 41M-clause control.
- "SAT, 5 s" should be 5.5 s.

Fix: disclose the second heap setting and correct the time.

**F16 (minor) — §7, C1 and C2 strength.**
- Both controls fix all 7371 line variables (`units={'y': ...}`), so the negative control fails at once and tests no search.
- No positive control exercises the x = 36 profile rows or the orbit quotient.
- The C2 regression is negative-only: an encoding that rejected everything would also pass it.

Fix: state these limits. Ideally, add a positive control for the group quotient, for example an invariant x = 40 class.

**F17 (minor) — §5, §7.** "`RUNS.md` … carries the sizes, hashes" and "lists … the proof hashes" are not borne out: the RUNS record contains no hashes. Fix: add the hashes or correct the sentence.

**F18 (minor) — Acknowledgements.** "used to write the Lean proofs" and "Every formalised statement is checked by the Lean kernel" contradict "No Lean formalisation". Fix: remove the Lean clauses.

**F19 (minor) — header changelog.** "adds the layer-12/13/14/15 records" refers to records that appear nowhere. Fix: delete the phrase or supply the records.

**F20 (minor) — §3, Theorem 3.2 and table.**
- "the affine two-intersection classes of the earlier searches" is uncited.
- The x = 40 class has index range [−4,2] and plane types 3, 4, 6, so the label "two-intersection" is unclear.
- 41 follows from 40 by Lemma 2.9, but this is not said.

Fix: cite the source or deposit file for the x = 40 class, and derive 41 by complement.

**F21 (minor) — §1, Abstract (overreach).**
- "the affine question sits directly under the projective one" overreaches Remark 4.3.
- Problem 1.1's consequences ("the last non-trivial line classes of PG(3,9)", "the reduction of [CL8]") are unsupported; [CL8] concerns PG(n,7) and PG(n,8).
- "Every count in the paper is a machine record" is false; many counts are hand computations.

Fix: tone these down or justify them.

**F22 (minor) — §5 Theorem 5.5; §7.**
- "the ten maps of Table 3 that are marked open there": Table 3 says "not decided".
- "invariant under one of the ten maps" should read "contains a conjugate of one of the ten subgroups".
- §7's "the eleven general runs" is unexplained; there are twelve.

Fix: align the wording with Table 3 and correct the count.

**F23 (minor) — §9 omissions.** §9 does not name:
- that the completeness of the twelve classes in Lemma 5.1 is cited from [AG39B] and not re-derived (C5 checks orbit counts only);
- the projective transfer of F1;
- the uncertified CP-SAT results.

Fix: add all three.

**F24 (minor) — References.**
- cake_lpr and DRAT-trim authors: "L. Heule" should be "M. J. H. Heule".
- [draft5] and Plaisted–Greenbaum are never cited.
- Rodgers, Feng and Mannaert are discussed but not listed; CP-SAT and HiGHS have no references.
- "eight results inspected" is followed by a list of six.
- The paper and GATE describe Feng 1406.6526 differently.

Fix: correct and reconcile.

**F25 (minor) — presentation.**
- Notation varies: w^104 vs ω¹⁰⁴; "v3 e1" vs v₃e₁; ASCII "sum over" in prose; u means both the difference in Lemma 2.1 and the degree in Lemma 2.2; n_P is unused.
- The Abstract's "at least one … class lines" should read "at least ten".
- Problems 1.1 and 6.1 duplicate each other.
- §9's "counted orderings and gave 46" is implausible: 6 6 6 3 3 3 3 3 3 alone has 84 orderings.
- A stray leading space precedes "The single most informative row".

**F26 (informational) — class names, coding claim and runbook.**
- "homology" names diag(−1,−1,1), which fixes a line pointwise; the projective homology is diag(−1,1,1).
- §6's "dual of the ternary line code, of dimension 176" is unsourced.
- The [runbook] Table 1 used for the C6 size agreement is unpublished.

Checked: Lemmas 2.1–2.7 and 2.9 (all algebra re-derived); Theorem 4.1(1)–(3) (the bounds at 0 and 8–10; Table 2 equals `profiles36`); Proposition 5.2; Proposition 5.4 (5b + 7c = 18 has no solution); Lemma 5.1 orbit counts against the maps and the output; the Table 3 vars, clauses, s and MB against RUNS A2; the campaign-2 bytes, GiB, totals and ranges; 3.6–16.0 M clauses; 20 h 27 m; 729/7371/819/91; C4 against `index_check.json`. No further issue.