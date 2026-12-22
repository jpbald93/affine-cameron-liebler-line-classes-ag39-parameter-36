# REVIEW_TRIAGE — PaperACL36 (layers 12–15)

House rules applied: three reviewers (one model of one family — `gpt-6.2-astra` — and two models of a
second family — `claude-fable-5-2` and `claude-opus-5-5`; not three independent families), all on the
same frozen revision, concurrent, each with the full remit (statement apparatus, statement-to-code,
mathematics, numbers, claims and scope, prior art); every report dispositioned; changed text
re-reviewed (delta round); no machine names in prompts or reports; a report counts only if it exists.
Statement numbers in the round 1–3 entries are those of v0.12/v0.13; v0.14 renumbers the half-turn
proposition as Proposition 5.3 and its corollary as Corollary 5.4.

## Round 1 — frozen revision v0.12, PAPER.md sha256 `e2cb17c2585a8480be7405c6114773eb3db679bc04b9f5b00043910cd1b5f9a3`

Dispatched concurrently 2026-12-22T14:05:36Z (Opus 14:05:37Z). Prompt `reviews/prompt_full_v012.txt`
(113,556 chars, sha256 `6e53cb9e…`): `paper/PAPER.md` v0.12, `records/{VERIFICATION,RUNS,GATE}.md`,
`verification/{spectrum_check.json,index_check.json,sym12_h1.txt}` and code (`sym12.py`,
`spectrum_check.py`, `index_check.py`, `campaign.py`, `acl_cnf.py`).

| family | model | dispatch / reply | report | findings |
|---|---|---|---|---|
| Astra | `gpt-6.2-astra`, effort high | 14:05:36Z → 14:09:10Z (214 s) | `reviews/REPORT_ASTRA_v012.md` | 18 findings (F1–F8 major, F9–F11 major, F12 informational, F13–F18 minor), verdict major revision |
| Fable 5.2 | `claude-fable-5-2`, effort medium | 14:05:36Z: two empty answers at 24k tokens (the reasoning budget was consumed); retry at `--max-tokens 60000` dispatched 14:10:51Z → 14:16:30Z | `reviews/REPORT_FABLE52_v012.md` | F1–F18 (F1–F7 major), F19 informational; verdict major revision |
| Opus 5.5 | `claude-opus-5-5`, effort medium | 14:05:37Z: two empty answers at 24k tokens; retry at 60k dispatched 14:10:51Z → 14:16:30Z | `reviews/REPORT_OPUS55_v012.md` | F1–F5 major, F6–F25 minor, F26 informational; verdict major revision |

The two empty 24k dispatches were failed attempts, not reports; logs are kept
(`reviews/log_r1_fable52_24k_empty.txt`, `log_r1_opus55_24k_empty.txt`). All three reports were received
on the same frozen text. The reports agree on the three blocking items: the order-4 corollary, the
projective completion against Remark 4.3, and the record/paper disagreement. No two reviewers disagreed
on any mathematical statement.

### Dispositions (applied to v0.13, PAPER.md sha256 `1471f3f7…`)

| # | finding (reporter ids) | severity | disposition | fix |
|---|---|---|---|---|
| 1 | Corollary 5.3 / Theorem 5.5 overclaim on order 4: diag(i,1,1) has order 4 and squares to diag(−1,1,1), the undecided class (A F1, Fa F1, O F2) | major | APPLIED | Corollary 5.3 restricted to elements whose square is a point reflection or a conjugate of diag(−1,−1,1); "order 4" removed from Theorem 5.5 and its proof |
| 2 | Theorem 3.1's projective step unproved and contradicted by Remark 4.3 (A F2, Fa F2, O F1) | major | APPLIED | new Lemma 2.11 (weights k_P/9 on affine points, 0 on H∞; [DMSS20, Theorems 3.2, 3.8]); proof of Theorem 3.1 uses it; Remark 4.3 rewritten with the parameter 37 of L ∪ Line(H∞) ([AG39B, Lemma 2.3(c)]); §1 sentences corrected |
| 3 | VERIFICATION.md stale/mislabelled: "homology (diag(−1,1,1))", "line2 (the half-turn)", "nine undecided" (A F9, Fa F4, O F4) | major | APPLIED | VERIFICATION.md rewritten; `homology` = diag(−1,−1,1) (the half-turn), `line2` = diag(−1,1,1); ten undecided; §5 note states the label convention; RUNS.md sentence fixed |
| 4 | campaign-1 coverage claim "ten on both machines" false (14 stopped records; h1 seven, h2 ten); seed 0 on both and kissat deterministic (A F13, Fa F5, O F3) | major | APPLIED | §5, §7, RUNS.md, VERIFICATION and the abstract/intro say the actual coverage and the shared-seed determinism |
| 5 | C9 (CP-SAT) omitted from §7: INFEASIBLE for ord13 twice, neg, homology; HiGHS listed without a run (A F10, Fa F3, O F5) | major | APPLIED | C9 row added to §7 (§9, VERIFICATION, RUNS C9 heading); stated uncertified and not used; HiGHS removed from the tools; "no HiGHS run is reported" in §9 |
| 6 | `spectrum_check.py` treats CP-SAT UNKNOWN as infeasible ("exhaustive count" inaccurate); the 8 values are not a script output (A F3, A F4, Fa F6, O F11) | major | APPLIED | script keeps every status in the JSON and aborts on UNKNOWN (none occurred); plane-type loop 0..9; explicit projective-filter step (A4) added; C7 row and §3 proof wording rewritten; docstring updated |
| 7 | two-value claim cites a nonexistent Lemma 4.1 and has no proof (A F5, Fa F8, O F9) | major/minor | APPLIED | Lemma 4.2 (two-value case) with proof from the two moments; statement after Table 1 rewritten |
| 8 | wrong profile tuple "3 3 3 3 3 6 6 6 6" (sums to 39); duplicated uniform-profile sentences (A F7, Fa F9, O F6) | minor | APPLIED | corrected to 6 6 6 3 3 3 3 3 3; duplicate paragraph removed; Table 2 caption says moment-admissible |
| 9 | "a plane has … ten in each of its ten directions" (A F6, Fa F10, O F7) | minor | APPLIED | nine in each |
| 10 | Lemma 2.9 proof "parallel class with normal d" (A F6, Fa F10, O F8) | minor | APPLIED | proof sums (S1) over the 81 lines of direction d |
| 11 | (S1),(S2) referenced but not printed; parameter domain (A F6, Fa F10, O F9) | minor | APPLIED | labels printed at the displays; "integer parameter x" |
| 12 | numbering: Definition 2.1 and Lemma 2.1 share 2.1; Remark 4.3 has no 4.2; unnumbered parameter table; Problem 6.1 duplicate; script docstrings stale (A F16, Fa F16, O F9) | minor | APPLIED | Definition 2.1, Lemmas 2.2–2.11 (new Lemma 2.11), Theorem 4.1, Lemma 4.2, Remark 4.3; Table 1 labelled; Problem 6.1 removed; docstrings fixed |
| 13 | §8 misstates [DMSS20, Cor. 4.3] ("not congruent to 0 mod 10"); DMSS20's index form not verified; "almost certainly" (A F17, Fa F17, O F10) | minor | APPLIED | DMSS20 full text read (arXiv:2002.02700): Definition 3.1, Theorems 3.2/3.8/4.1, Lemma 4.4 cited exactly; Cor. 4.3 = x(x−1) ≡ 0 (mod 20); §8 rewritten; GATE addendum |
| 14 | Theorem 3.2 proof: 41 by complement; 40 provenance and C4 (A F7, Fa F7, O F20) | minor | APPLIED | 40 = deposit's known class (C4); 41 = complement (Lemma 2.10) |
| 15 | C1 fixes the whole line vector; negative control is not "one line prescribed absent"; heap 20000 for the control; C1 wording (A F14, Fa F15, O F15–F16) | minor | APPLIED | §7 C1 row and VERIFICATION rewritten; heap 20000 stated; §9 says C1 is a unit-consistency test and no satisfiable quotient control exists |
| 16 | C2 twelve symmetry-restricted instances do not re-derive [AG39]'s theorem (A F11, O F16) | major/minor | APPLIED | §5 proof, §7 C2 row and VERIFICATION call it a regression against a consequence of [AG39] |
| 17 | soundness of the orbit quotient / parameter fixed by profile rows (A F11) | major | APPLIED | §7 sentence added: invariant class gives orbit-constant solution; vertical flag rows and profile rows give (S1) and x |
| 18 | `solve_s` is time to reaping, not the solve time (A F14, Fa F12, O F12) | minor | PARTIAL | §7 and RUNS header now call `s` an elapsed-time-to-reap upper bound; historical values not recomputed (`kissat -q` logs carry no time) |
| 19 | campaign-2 duration 45 m vs 46 m / 44 m (A F13, Fa F13, O F13) | minor | APPLIED | 6 d 23 h 46 m (h1), 6 d 23 h 44 m (h2) in §5, §7, RUNS.md, VERIFICATION |
| 20 | tvb3 cubes "three hours" (6018–6078 s); Run D outcome not deposited (A F13, Fa F11, O F14) | minor | APPLIED | about 100 minutes; Run D numbers attributed to [step3] and stated as not separately recorded |
| 21 | "eleven general runs" (A F14, Fa F13, O F22) | minor | APPLIED | twelve |
| 22 | RUNS.md "carries the proof hashes" (O F17) | minor | APPLIED | "instance hashes"; RUNS has no proof hashes |
| 23 | §9 omissions: completeness of Lemma 5.1 cited not derived; C9 uncertified; projective transfer (O F23) | minor | APPLIED | all three in §9 |
| 24 | §1 overreach ("last open case", Problem 1.1 consequences, "every count is a machine record") (O F21) | minor | APPLIED | §1 and Problem 1.1 rewritten; "every computational count …; the other counts are proved by hand" in the abstract |
| 25 | AI statement mentions Lean proofs although there is no Lean (A F18, Fa F18, O F18) | minor | DECLINED | the house format requires the canonical paragraph verbatim (format gate checks the four sentences in order); the scope sentence states no Lean and §7/§9 repeat it |
| 26 | w vs ω, u used twice, n_P unused, ASCII mathematics (Fa F18, O F25) | minor | PARTIAL | w→ω; u→h in Lemma 2.2; n_P removed; display blocks keep the paper's ASCII style |
| 27 | references: uncited [draft5], Plaisted–Greenbaum; missing Rodgers/Feng/CP-SAT; Heule initials; Feng congruence (Fa F18, O F24) | minor | APPLIED | [draft5] and Plaisted–Greenbaum removed; Rodgers, Feng–Momihara–Xiang, CP-SAT added; initials fixed; "six results inspected" |
| 28 | 176 dual / step-3 measurements unsourced (Fa F14, O F26) | minor | APPLIED | cited to [step3] in §6 |
| 29 | script audit substring checks (A F15) | minor | PARTIAL | not changed; the two certificates were re-checked with fresh manual drat-trim / cake_lpr runs (cert_provenance.txt) |
| 30 | C0 and C5 are the same run (A F14, Fa F13) | minor | APPLIED | C5 says "same run as C0b" |
| 31 | "the runbook's Table 1" vs our Table 1 (A F16, Fa F16) | minor | APPLIED | our Table 1 labelled; the other is "[runbook] Table 1" |
| 32 | §1 "eight results inspected" listed six (Fa F17, O F24) | minor | APPLIED | six |
| 33 | the deposited copy of `x40_full.json.gz` provenance (A F7, Fa F7) | minor | APPLIED | §3 cites the deposit file and the earlier searches |

After the fixes: `paper/PAPER.md` sha256 `1471f3f7b7916e5ebae143a03f71af90d839aec9408bf95da1e5234c1b37e20c`,
`paper.pdf` 13 pp sha256 `847cf750…`, format gate 0 failures / 2 known warnings. Delta round below.

## Round 2 (delta) — v0.13, PAPER.md sha256 `1471f3f7…` (after the first round of fixes)

Dispatched concurrently 2026-12-22T14:34:55Z, prompt `reviews/prompt_delta_v013.txt`
(sha256 `f0d3b38f…`, full revised paper plus the change list). Both replies received 14:38:18Z.

| family | model | dispatch / reply | report | outcome |
|---|---|---|---|---|
| Astra | `gpt-6.2-astra`, high | 14:34:55Z → 14:38:18Z (202 s) | `reviews/DELTA_ASTRA_v013.md` | six remaining points (Lemma 2.11 converse, soundness sentence, determinism wording, abstract "completely", deposit locator, [DH24] authorship) — all applied or worded down |
| Fable 5.2 | `claude-fable-5-2`, medium | 14:34:55Z → 14:38:18Z | `reviews/DELTA_FABLE52_v013.md` | **no mathematical error found**; eight small gaps (Lemma 2.11 converse, Lemma 4.2 mean, E1 described three ways, `neg` certificate, C9 times, "every number" overstatement, campaign-1 wording, Cor 5.3 order, Theorem 3.1 hypothesis) — all applied |

Opus 5.5 did not re-read the delta (its round-1 report is on v0.12); the changed sections are the
ones listed above.

Dispositions of the delta findings: Lemma 2.11 converse dropped (forward only); §7 soundness
sentence now cites [step3, §1] and the C1 rows; campaign-1 wording says "the second host supplied
no additional seed" (prefix agreement across architectures is not claimed); "describe completely"
and "feasible search" toned down; Run D and the dimension-176 number are marked as quoted from
[step3]; C9 times given (neg 1 s, homology 132 s, ord13 90 s and 62 s); `neg` certificate named in
the abstract, §1 and Theorem 5.5 proof; Corollary 5.3 moved after Proposition 5.4; Theorem 3.1
title adds the cited list; §8 sentence rewritten; [Ih24] = F. Ihringer.

## Round 3 (final check) — PAPER.md sha256 `1641f27c…`, after the delta fixes

Astra was asked to check only the last edits (prompt `reviews/prompt_final_check.txt`), 73 s,
`reviews/FINAL_CHECK_ASTRA.md`: three wording points, all applied — the [Ih24] initial, "the C1
plane-direction rows together with the vertical flag rows imply (S1)", and the campaign-1 sentence
"No additional seed" instead of "one search". Fable 5.2 and Opus 5.5 did not re-read this last
wording pass; the three points are their own delta items.

Final frozen text: `paper/PAPER.md` sha256 `aca34875dccd76606d8185a58831dd26f0a3d50cbaef952a76b6bdb97d77bfbd`,
`paper.pdf` 13 pp sha256 `58102c6b…`, `paper.tex` sha256 `f8cc374b…`, format gate 0 failures / 2
known warnings (title lacks "Lean 4" — nothing is formalised; pdftotext ligature). No further edits.


## Round 4 — second external review (Astra 6.3) of the final v0.13 text, 22 December 2026

Frozen text: `paper/PAPER.md` v0.13 sha256 `aca34875dccd76606d8185a58831dd26f0a3d50cbaef952a76b6bdb97d77bfbd`.
Dispatch `gpt-6.3-astra`, effort high, `reviews/prompt_astra63_final.txt` (sha256 `24ac78cb…`, full
paper, records, code and layer files), 269 s, 64,357 tokens. Report `reviews/FINAL_REVIEW_ASTRA63.md`
(20,409 chars), verdict **major revision**: no mathematical error (F22–F24 confirm lemmas, numbers,
maps, orbit counts and Table 3), but the layer records still described an earlier draft and two record
sentences were wrong. Every finding was dispositioned in v0.14:

| # | finding | severity | disposition in v0.14 |
|---|---|---|---|
| F1 | verification apparatus: no public locator, missing dependencies/witness/certificate location, "every number is a line of" overstated | major | APPLIED in part (packet artifact): §7 prints the repository locator and `SHA256SUMS`, names `code/` (including `sym.py`, `orbit_ip.py`), the x = 40 witness and `verification/cnf_sha256.txt`, says what is not shipped and how it is regenerated, and distinguishes raw records from the narrative `VERIFICATION.md`; certificates re-checked in `cert_provenance.txt` |
| F2 | campaign-1 coverage said ten on h2 and seven on h1 (17) but the records hold 14 (7 + 7) | major | APPLIED: §5, §7, §9, abstract, intro, `RUNS.md`, `VERIFICATION.md` now list the fourteen records (baer, j3, line2, trans both; tv, tvb2, tvb3 h1; ord5, ord7, ord13 h2), qualify the size ranges and the s-line statement |
| F3 | "`RUNS.md` carries the instance hashes" false; C6 locator "proof column" false | major | APPLIED: hashes located in `verification/cnf_sha256.txt` (paired values); §5, §7, C6 row, `RUNS.md` header and README corrected |
| F4 | layer 13 comparison claimed Table 3 and marred by a "C5" leak and a Lemma 2.11 converse | major | APPLIED: layer 13 repeated on the v0.14 text with a new blind extract that includes Tables 1–3, a clean leak check and a row-by-row comparison of the 22 numbered items and 3 tables |
| F5 | layer 14 rows stale (unrestricted order 4, converse, parameter 37, two-intersection 40/41, j = 10, Lemma 2.8 deps, Problem 6.1) | major | APPLIED: `LAYER14.md` rewritten against the v0.14 text |
| F6 | statement sheet says v0.12, "equivalence", wrong dependencies, obsolete sentence | major | APPLIED: `STATEMENT_SHEET.md` regenerated from v0.14, with proof dependencies separated from corroborating checks |
| F7 | layer 15 / gate: "re-derived" claim, duplicate Lemma 2.2, Lemma 2.4 twice, missing index-form refs, "three" vs five unseen, Lemma 2.6 stale | major | APPLIED: `LAYER15_CLAIMS.md` and `GATE.md` corrected |
| F8 | `campaign.py` acceptance by substring; audit skips, seeds, LRAT hash, completeness | major | APPLIED: exact success lines (`s VERIFIED`, `s VERIFIED UNSAT`) with exit status 0, fresh LRAT (deleted before drat-trim), CNF/DRAT/LRAT SHA-256 checks, expected-key completeness in `audit`; recorded in §7 and `VERIFICATION.md` |
| F9 | Theorem 3.1 need not use C7: Lemma 2.8 gives x(x−1) ≡ 0 (mod 20) | minor | APPLIED: proof rewritten; C7 retained as a separate moment-feasibility observation |
| F10 | C7 status recording and provisional output | minor | APPLIED: `spectrum_check.py` records `k_status` for every parameter, `k_witness` for feasible ones, leaves theorem fields null on any UNKNOWN |
| F11 | Theorem 4.1(3) elementary enumeration; "nine-tuples" wording | minor | APPLIED: enumeration via d_i = j_i − 4 added; "non-increasing nine-tuples (multisets)" |
| F12 | reverse identification with the spread definition | minor | APPLIED: unnumbered paragraph after Lemma 2.11 with the derivation; the lemma stays forward only |
| F13 | subgroup vs element conjugacy | minor | APPLIED: §5 wording (prime-order subgroup, Cauchy, chosen generator) |
| F14 | orbit-quotient description | minor | APPLIED: §5 and §7 explain the retained flags, multiplicities and the flag sum giving (S1); no unsound reduction found |
| F15 | C2/C4/C5 precise scope | minor | APPLIED: C2 checked on one machine per class (3 h1, 9 h2); `index_check.py` asserts totals; flag bounds only; `sym12.py` compares fixed points with the expected table |
| F16 | abstract's cube-search reach | minor | APPLIED: abstract and §6 word it as the observed failure at the stated budgets |
| F17 | `VERIFICATION.md` determinism sentence | minor | APPLIED: "the second host supplied no additional seed"; identical output no longer claimed |
| F18 | search-result count six vs eight; DMSS20 reading; version-specific refs; Prop 5.2 attribution | minor | APPLIED: eight returned, six inspected; DMSS20 abstract-only 14 Dec / full text 22 Dec; [AG39B] v1.0.2 URL, [step3] package, [runbook] v2; Proposition 5.2 attributed to [step3, Proposition 1] |
| F19 | inventory 22 items + 3 tables; Proposition 5.4 before Corollary 5.3; docstrings | minor | APPLIED: renumbered Proposition 5.3 / Corollary 5.4 in reading order, inventory corrected, all docstrings updated |
| F20 | review sequence; acknowledgement Lean phrase | minor | APPLIED: §7 and this file state the actual sequence (v0.12 round, v0.13 deltas, final check; two model families); the acknowledgement places "Lean proofs" in the wider project and says this paper has none |
| F21 | MiB units, "SAT-solver status", "two certified UNSAT, ten unresolved by SAT", integer k, constraint vs check labels | minor | APPLIED: Tables and `RUNS.md` in MiB; column and row wording; abstract says integer; §2/§7 distinguish constraint groups C1–C3 of [step3] from checks C0–C9 |
| F22–F24 | informational: mathematics, symmetry checks, numerical reconciliation | info | NOTED: no change; confirmations recorded |

After the fixes the paper is v0.14 (`paper/PAPER.md`); the delta was re-read by Astra 6.3 (report in
`reviews/`), and the review record with the final hashes is in `verification/frozen_revision_v014.txt` (deposited at that path; `GATE.md` is at the deposit root).


## Round 5 — delta re-review (Astra 6.3) of v0.14, 22 December 2026

Frozen text `paper/PAPER.md` sha256 `c00acad8…` (the delta prompt's change list carried the earlier hash
`9e493e1a…` by mistake — corrected in the record). Dispatch `gpt-6.3-astra`, effort high, 91 s,
`reviews/DELTA_REVIEW_ASTRA63_v014.md` (5,392 bytes). Verdict: a further list of defects (F1–F25, some
major), mostly still pointing at the stale campaign-1 sentence and at the stricter check/audit fields;
the report was dispositioned and the fixes applied to the final text (v0.14, second freeze):

| # | finding | disposition |
|---|---|---|
| F1 | locator not pinned; deposit files "omitted"; C0a only console | PARTIAL (packet): all deposit files exist in the public repo and the prompt now carries `SHA256SUMS`, `cnf_sha256.txt`, both raw results files, `campaign2_stop.json`, `cert_provenance.txt`; C0a output added as `verification/c0_gadgets.txt`; tags/releases remain the author's |
| F2 | campaign-1 "ten on h2, seven on h1" still in six places | APPLIED: all six places now say seven instances on each machine (14 records listed); RUNS.md/VERIFICATION regenerated |
| F3 | hash file not supplied | PARTIAL (packet): in the deposit/repo, now included in the review prompt |
| F4 | delta prompt hash mismatch; LAYER13 Lemma 5.1 ambiguity left | APPLIED: prompt change list uses the current hash; LAYER13 row corrected; layer 13 re-run on the final text |
| F5 | LAYER14: 91 lines in a spread; 91 parallel classes; 34/18 wording | APPLIED |
| F6 | STATEMENT_SHEET: Theorem 3.8 citation; maps provenance | APPLIED: Theorem 3.2 + Lemma 4.4; maps [AG39B, Appendix A], implementation sym12.py; §7 wording fixed |
| F7 | GATE: Lemma 2.4 in DMSS20 list; non-trivial qualifier; LAYER15 subgroup wording | APPLIED |
| F8 | campaign.py check/audit gaps (rc, hashes, completeness, seeds, summary, exit status) | APPLIED: check requires lrat hash + previous/sat match, returns non-zero; audit complete expected set (12 two + general neg/homology), requires rc 0 and all three hashes, refuses empty set, hashes local DRAT; collect uses seed suffixes; summary groups by seed and reports check_ok. Historical pre-v0.14 check records are stated in VERIFICATION as predating these fields; the two C3 certificates re-checked fresh |
| F9 | Theorem 3.1 sentence applied list to both x and 81−x and still listed 56 | APPLIED: list for x leaves 56; applying to 81−x removes it |
| F10 | spectrum_check UNKNOWN paths crash; "witness of every case" | APPLIED: keys initialised, provisional handling safe; "witness for each feasible one" |
| F12 | affine spread has 81 lines, not 91 | APPLIED in PAPER §2 and LAYER14 |
| F14 | acl_cnf.py build() docstring stale | APPLIED |
| F18 | search strings vs GATE; [DH24] label; note locators | APPLIED: §8 and LAYER15 quote the three GATE queries; GATE survey label [Ih24]; [step3]/[runbook] remain working notes named by file |
| F25 | controls(): proofs dir missing, rc unchecked, exit 0 | APPLIED: proofs dir created, rc and expected s-line checked, non-zero exit on failure |

After these fixes the text was frozen again, the blind restatement repeated on the final text, the deposit
rebuilt and the delta reviewer sent the final text with the deposit manifest.

## Round 6 — second delta re-review (Astra 6.3) of v0.14, 22 December 2026

Frozen text `paper/PAPER.md` sha256 `0a65560b…`; dispatch `gpt-6.3-astra` high, 99 s, report
`reviews/DELTA_REVIEW_ASTRA63_v014_r2.md` (4,852 B). Dispositions (applied before the final freeze):

| # | finding | disposition |
|---|---|---|
| F1 | locator unpinned; prompt has excerpts only; historical cert bytes | PARTIAL: the tag/commit is the author's step and the hand-back gives the commit; §7 prints the repo and `SHA256SUMS`; the strict criteria chapter now separates historical flags from fresh verification |
| F2 | h2 ord5 file 8,222,932,992 B = 7.7 GiB; three small unseeded h2 files | APPLIED: h2 range 3.2–7.7 GiB in PAPER §7/§9 and VERIFICATION; the three files (tv 45, tvb2 42, tvb3 43 MiB) named as not among the fourteen records and not used (PAPER §7, RUNS.md, VERIFICATION) |
| F4 | `argon_blind_times.txt` / v013 in manifest; "whole Table 3" wording | APPLIED: argon_blind_times.txt added to the deposit; v013 stated as working-directory only; "six statement columns of Table 3" |
| F5 | LAYER14 Theorem 4.1(4) directions vs parallel classes | APPLIED: ten line directions of each of 91 parallel classes of nine planes |
| F6 | STATEMENT_SHEET Lemma 2.8 deps and quoted [step3] numbers | APPLIED: Lemma 2.5 + (S2) + Lemmas 2.4, 2.7; quoted [step3] measurements excepted |
| F7 | LAYER15 Lemma 2.9/2.10 degree-at-infinity | APPLIED: established [DMSS20, Theorem 3.2] property vs elementary index-form proof |
| F8 | check/audit/summary strictness; §7 historical note | APPLIED: sat result/rc required, sat LRAT hash compared (an updated sat record is appended with the LRAT hash when check creates it), audit requires ok/lrat_ok/matches and explicit 64-hex hashes, hashes each existing local file, summary check_ok only from the record's `ok`; §7 and VERIFICATION say the historical C2/C3 flags predate the new fields and only the two C3 certificates are re-checked fresh |
| F10 | "34 candidate parameters", not residues or "at x = 36" | APPLIED: §3 sentence; §7 C7 row and VERIFICATION say 34 candidate parameters (moment-feasibility observation over all parameters that pass the elementary congruences) |
| F18 | [step3]/[runbook] locators | NOTED: working notes supplied with the task data, not deposited; named by file and date in the references and GATE |
| F20 | deposit paths | APPLIED: `verification/frozen_revision_v014.txt`, `GATE.md` at the deposit root |
| F21 | unescaped bars in Markdown tables | APPLIED: `\|L\|`, `\|d_i\|`, `\mid` in LAYER14 |
| F25 | controls rc 10 vs 20 | APPLIED: positive expects 10, negative 20 |
| F26 | done_sat seed-insensitive/any s-line; sat silent on missing CNF; collect rc 0 | APPLIED: done_sat keys on (mode, cls, seed) and only `s UNSATISFIABLE`; sat returns 1 on missing CNFs; collect records rc None with a note |

After these fixes the text was frozen a third time (`paper/PAPER.md` sha256 `47b1bbc5…`), the blind
restatement repeated on that text, the deposit rebuilt (86 files, 85/85 SHA256SUMS), and the repo updated.
