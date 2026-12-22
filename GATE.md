# Prior-art record

Date of the searches: 14 December 2026. Engines: general web search with full-text snippets; arXiv
listing pages; the reference lists of the papers the task supplied and of the two deposits of [AG39] and
[AG39B].

## What was searched

1. `"affine" "Cameron-Liebler" line class AG(3,9) parameter 36 two-intersection set` — eight results
   returned; six were inspected and are named in §8 ([DMSS20], [DI21], [Ih24], Rodgers, Feng and the
   CDC 2021 talk of Mannaert).
2. `Cameron–Liebler line classes AG(3,q)` — the 2020 paper of D'haeseleer, Mannaert, Storme and Švob
   (arXiv:2002.02700, Finite Fields Appl. 67 (2020) 101706) located and its abstract read.
3. `Švob Cameron–Liebler line classes AG(3,q) Finite Fields Applications 2020` — the same paper, plus the
   survey arXiv:2411.16288 and the CDC 2021 talk of Mannaert.
4. The bibliographies of [AG39B] and [CL8], entry by entry, for "affine" and "AG(3,q)".

## What was found

* **D'haeseleer, Mannaert, Storme, Švob [DMSS20]** define Cameron–Liebler line classes in AG(3,q) by a
  constant intersection property with line spreads (Definition 3.1), prove that an affine class is a
  class of PG(3,q) with the same parameter (Theorem 3.2), give equivalent descriptions (Theorem 4.1),
  and prove the congruences (Lemma 4.4) from which the integer index and plane type of §2 are read;
  they give classification results and an example. This is the same object as the one studied here, and
  the paper cites it as the source of the definition. **The index form (Definition 2.1 and Lemmas 2.2,
  2.3, 2.5 and 2.6 in the v0.14 numbering) is not new**; the paper says so in §8. The full text of
  DMSS20 was read on 22 December 2026 (arXiv:2002.02700) in the layer-14 audit; the 14 December
  searches had read its abstract only.
* The gate record of [AG39] checked [DMSS20, Corollary 4.3] — the only result there that constrains the
  parameter numerically in the range that matters — and found that it does not exclude parameter 36
  (the congruence condition it imposes is satisfied by 36).
* **D'haeseleer–Ihringer [DI21]** and the survey **[Ih24]** treat Cameron–Liebler k-sets in AG(n,q) in the
  same framework; no statement about parameter 36 in AG(3,9) was found.
* **Rodgers** (arXiv:2006.16352) and **Feng** (arXiv:1406.6526) are about the projective construction and
  about affine two-intersection sets in AG(2,q); neither bears on AG(3,9).
* Nothing found states the parameter spectrum of AG(3,9), the profile count of Theorem 4.1(3), or the
  symmetry statement of Theorem 5.5.

## Coverage limits

A snippet search cannot see a result stated inside a paper on a different space, a thesis, or a paper not
indexed by the engine used. The Tallini Scafati papers of 1981–82, cited by the step-3 package for the
affine two-intersection types, were not accessible from here. No claim of first-ness is made anywhere in
the paper; the sentence in §8 names the five results we have not seen elsewhere and stops there.

## Verdict recorded before the paper was written

`EXISTS-PARTIAL` for the index form (DMSS20), `NONE-FOUND` for the parameter-36 structure and for the
symmetry theorem, with the two coverage limits above. This is the gate the paper's §8 reports.

## Claims added in v0.10 and v0.11 (addendum, 22 December 2026)

The searches above were not repeated; the date of the searches stays 14 December 2026. Two things
entered the paper after them and are accounted for here:

* **The eight-value spectrum (Theorem 3.1, v0.10).** The second step uses the projective parameter list
  of [AG39B, §9] (a non-trivial class of PG(3,9) has parameter x or 82−x in {26, 30, 32, 36, 37, 40, 41}). That
  list is cited prior work and the paper claims nothing for it; its own contribution is the affine
  residue/moment filter (34 → 16 values) and the combination (16 → 8). Nothing in the searches above
  states the affine spectrum, and the coordinate list used was read from the cited paper.
* **The half-turn exclusion (Proposition 5.3, v0.10; numbered 5.4 in v0.10–v0.13).** A hand proof for diag(−1,−1,1) is an original
  argument of this paper; it is covered by the `NONE-FOUND` verdict above for the symmetry statement
  and by the coverage limits. No separate search for this involution was run.
* **Campaign 2 (v0.11).** New seeded runs of the ten undecided classes (0 of 10 decided) add no
  mathematical claim; they only extend the record of what was searched.
* **v0.13 review round (22 December 2026).** The claims did not change; the search date stays
  14 December 2026. The full text of [DMSS20] was read in the layer-14 audit: Definition 3.1 (line
  spreads), Theorem 3.2 (affine class is a projective class with the same parameter), Theorem 3.8
  (converse), Theorem 4.1 (equivalent descriptions) and Lemma 4.4 (congruences giving the integer
  index) are the source of Definition 2.1 and Lemmas 2.2, 2.3, 2.5, 2.6 (Lemma 2.4 is an elementary double count); Lemma 2.11 restates Theorem 3.2.
  [AG39B, Lemma 2.3(c)] gives the parameter 37 of L ∪ Line(H∞). Rodgers (arXiv:2006.16352) and
  Feng–Momihara–Xiang (arXiv:1406.6526) are now cited in §8. No priority claim is made anywhere.

The statements the paper names as not seen elsewhere (§8) are five: the affine spectrum of Theorem 3.1,
the per-plane second moment of Lemma 2.7 in this exact form, the twelve profiles of Theorem 4.1(3),
Proposition 5.3 (the half-turn exclusion), and Theorem 5.5.

## v0.14 corrections (addendum, 22 December 2026)

The claims do not change. The Astra 6.3 review of v0.13 found stale references in this record, corrected
here: the per-plane second moment is Lemma 2.7 (not 2.6); the unseen list has five entries, as §8 prints;
the search count is eight results returned and six inspected and named. The proof of Theorem 3.1 (v0.14)
now derives the congruence x(x−1) ≡ 0 (mod 20) from Lemma 2.8 instead of the CP-SAT filter, so the
paper's own contribution to the spectrum is the elementary residue/moment argument (34 → 18) plus the
cited projective list (18 → 8); C7 remains as a separate moment-feasibility observation. The numbering of
the half-turn proposition and its corollary changed (Proposition 5.3, Corollary 5.4). The searches were not
repeated; the search date stays 14 December 2026.
