# LAYER 13 — blind restatement (no-Lean form), v0.14

This paper has no Lean file, so the Lean bidirectional comparison of the `afm-blind-reformalization`
skill has nothing to compare against. Following the precedent of the no-Lean paper [AG39B], layer 13 is
recorded as: a stripped blind extract of the mathematics, a leak check on it, a blind restatement by an
independent model, and a row-by-row comparison. **Run 2026-12-22 on the final v0.14 text**
(`paper/PAPER.md` sha256 `47b1bbc56b73e6c59e9c90677d6e7bf7db73f5e47685863a533bd15e473eb866`); the v0.13
run is kept in the working directory (`layer13/v013/`, not deposited) and is superseded.

## Stage 1 — blind text and leak check

* `layer13/make_blind_extract.py` builds `layer13/blind_extract.txt` from the v0.14 text deterministically:
  every section 1–6 and the six statement columns of Table 3 (class, generator, order, vars, clauses,
  SAT-solver status — the machine, timing and checker columns are removed), with every mention of a check, record, script,
  machine label (h1/h2 become "machine I/II") or tool name removed. Input `PAPER.md` sha256 `47b1bbc5…`,
  extract sha256 `1bd7a25bf95cf02f3f419196d568cef1e11fef53ac972c17bce40b5c4c509780` (27,104 bytes; 26,533 chars).
* The extract contains all 22 numbered statements (Problem 1.1; Definition 2.1; Lemmas 2.2–2.11; Theorems
  3.1, 3.2; Theorem 4.1, Lemma 4.2, Remark 4.3; Lemma 5.1, Proposition 5.2, Proposition 5.3, Corollary 5.4,
  Theorem 5.5) and Tables 1–3, including the caption of Table 3. The unnumbered paragraph after Lemma 2.11
  (the reverse identification with [DMSS20]) is carried in the extract as text, not as a numbered item.
* Leak check `layer13/leakcheck.py` (hard classes: machine labels h1/h2, host names, record/deposit words,
  file and script names, tool names, URLs and paths, Lean words, check ids `C0–C9` or `§7`) → **PASS, 0
  hits in every hard class**. The only remaining soft hits are the mathematical citations `[step3]` and
  `[runbook]` (six occurrences, allowed). The v0.13 defects are gone: no bare `C5` in the extract, and the
  extract now contains the whole Table 3 it compares against.

## Stage 2 — blind writer

* `layer13/build_prompt_blind.py` writes `layer13/prompt_blind_argon.txt` (sha256 `bf5be43b…`, 28,146 bytes; 27,574
  chars: the instruction plus the 26,533-char extract).
* Writer: **gemini-4-argon** via the Genspark Gemini proxy (`generateContent`, thinkingBudget 8192,
  maxOutputTokens 32000), not the writer of the paper (Genspark, deepseek-v4.1-flash) and not one of its
  reviewers. It was given only `blind_extract.txt` in the prompt and told to read nothing else.
  `layer13/argon_blind_times.txt`: 2026-12-22, 76 s, finishReason STOP.
* Output: `layer13/BLIND_RESTATEMENT_ARGON.raw.md` (sha256
  `e22798c743c20a5557f7221ba1469cccdfc34fde72b3bbd0568e7d75444dd919`, 17,052 bytes): **25 items — all
  22 numbered statements and Tables 1–3** — a list of undefined terms, and the final line "I read only the
  text of this message." (self-reported, not enforced).

## Stage 3 — pairing (built from `STATEMENT_SHEET.md`, not by the blind writer)

| blind item | paper item | | blind item | paper item |
|---|---|---|---|---|
| Problem 1.1 | Problem 1.1 | | Theorem 3.1 | Theorem 3.1 (spectrum) |
| Definition 2.1 | Definition 2.1, (S1), (S2) | | Table 1 | Table 1 (eight parameters) |
| Lemma 2.2 | Lemma 2.2 (index determined) | | Theorem 3.2 | Theorem 3.2 |
| Lemma 2.3 | Lemma 2.3 (degrees, size) | | Theorem 4.1 | Theorem 4.1 |
| Lemma 2.4 | Lemma 2.4 (second moment) | | Lemma 4.2 | Lemma 4.2 (two-value case) |
| Lemma 2.5 | Lemma 2.5 (plane type) | | Table 2 | Table 2 (12 profiles) |
| Lemma 2.6 | Lemma 2.6 (flag identity) | | Remark 4.3 | Remark 4.3 (projective reading) |
| Lemma 2.7 | Lemma 2.7 (plane second moment) | | Lemma 5.1 | Lemma 5.1 (twelve classes) |
| Lemma 2.8 | Lemma 2.8 (profiles) | | Proposition 5.2 | Proposition 5.2 (point reflection) |
| Lemma 2.9 | Lemma 2.9 (directions) | | Proposition 5.3 | Proposition 5.3 (half-turn) |
| Lemma 2.10 | Lemma 2.10 (complement) | | Corollary 5.4 | Corollary 5.4 (restricted order 4) |
| Lemma 2.11 | Lemma 2.11 (projective completion, forward) | | Theorem 5.5 | Theorem 5.5 |
| | | | Table 3 | Table 3 (twelve instances) |

## Stage 4 — comparison row by row

Every one of the 25 items was compared with the printed statement of v0.14 on hypotheses, quantifiers,
conclusion and numbers. **Verdict: SAME in every row.** The only differences are wording points:

| item | blind reading | paper | verdict |
|---|---|---|---|
| Problem 1.1, Definition 2.1 | question and definition exactly as printed; (S1), (S2), integer k on 729 points | same | SAME |
| Lemmas 2.2–2.10 | hypotheses, conclusions and all constants reproduced (2.3: u_P = x+10k_P, |L| = 91x; 2.4: 9x(91−x)/10; 2.5: 0 ≤ j_σ ≤ 9, 10j_σ lines; 2.6: 0 ≤ k_P + j_σ ≤ 10; 2.7: 9j_σ(10−j_σ); 2.8: sum j = x, sum j² = x(x+9)/10; 2.9: x lines per direction and degree x on H∞; 2.10: 1−k, parameter 81−x) | same | SAME |
| Lemma 2.11 | weights k_P/9 and 0 on H∞; line weights 0 or 1; parameter x | same, forward direction only | SAME; no converse is attributed to the lemma |
| Theorem 3.1, Table 1 | eight values {0,1,36,40,41,45,80,81}; statuses: 0,1,40,41,80,81 realised, 36 and 45 open | same | SAME |
| Theorem 3.2 | 0,1,40,41,80,81 realised; 40 by a known class, 41 its complement | same | SAME |
| Theorem 4.1 | (1) k ∈ [−3,5], degrees 6,16,…,86; (2) 1 ≤ j ≤ 7, 10…70 lines; (3) one of 12 multisets; (4) 36 lines per direction and per direction in each parallel class | same | SAME |
| Lemma 4.2 | values −1, 2 on 378, 351 points; lines meet X in 3 or 6; plane types 3 or 6 | same | SAME |
| Table 2 | the twelve printed multisets, non-increasing nine-tuples, sum 36, sum of squares 162, entries in [1,7], not claimed realised | same | SAME |
| Remark 4.3 | weights/degrees as Lemma 2.11; L ∪ Line(H∞) has parameter 37; nothing decided about 36 or 37 | same | SAME |
| Lemma 5.1 | twelve maps and orbit triples reproduced in order; v₃ and v ↦ v³ defined | same | SAME |
| Propositions 5.2, 5.3, Corollary 5.4, Theorem 5.5 | point reflection; half-turn; order-4 elements whose square is a point reflection or a conjugate of diag(−1,−1,1); ten open subgroups | same | SAME |
| Table 3 | twelve rows with class, generator, order, vars, clauses and status (UNSAT: neg, homology; the other ten not decided) | same six columns | SAME |

Wording ambiguities recorded by the blind writer and resolved after the run (none changes a statement):
(i) §1 does not say explicitly that x is an integer, whereas Definition 2.1 requires an integer parameter x
(and (S2) forces 9x ∈ ℤ); (ii) the matrices/elements for J₃, B ∈ GL(2,9) and the Singer element ω (and the
basis) are not written out in coordinates in the text; they are the standard ones of [AG39B, Appendix A]
and are fixed in `sym12.py`.

## What this layer does not establish

It does not check the proofs (layer 12 and the prose itself), nor the truth of the cited inputs
[DMSS20], [AG39], [AG39B] (taken as printed; their own records). It establishes that the printed
statements of v0.14 are unambiguous and mean what a reader who sees only the mathematics reads into them.

## Files

`layer13/blind_extract.txt`, `layer13/make_blind_extract.py`, `layer13/prompt_blind_argon.txt`,
`layer13/BLIND_RESTATEMENT_ARGON.raw.md`, `layer13/leakcheck.py`, `layer13/build_prompt_blind.py`,
`layer13/run_blind_argon.py`, `layer13/argon_blind_times.txt` (the superseded v0.13 run exists only in the working directory).
