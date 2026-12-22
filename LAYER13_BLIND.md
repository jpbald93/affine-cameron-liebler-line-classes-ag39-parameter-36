# LAYER 13 — blind restatement (no-Lean form)

This paper has no Lean file, so the Lean bidirectional comparison of the `afm-blind-reformalization`
skill has nothing to compare against. Following the precedent of the no-Lean paper [AG39B] and the
no-Lean definition in the publishability check, layer 13 is recorded as: a statement sheet (in
`STATEMENT_SHEET.md`), a blind restatement of the stripped mathematics by an independent model, and a
row-by-row comparison. Run 2026-12-22 (v0.13, the revision reviewed in layer 12).

## Stage 1 — blind text and leak check

* `layer13/blind_extract.txt` (22,248 chars, 4,304 words; sha256 `7e67254e…`): the mathematics of
  §§1–6 of `paper/PAPER.md` v0.13, with the verification and acknowledgement sections removed, all
  displays unfenced, the statement labels and proofs kept, and every reference to a machine, a record
  file, a script, a check id or a deposit path removed. The automatic `blind_md.py` output on the
  full paper is kept as `layer13/paperacl36_blind_full.txt`; the extract is the hand-cleaned §§1–6
  part of it (the automatic script drops display blocks that are mathematics here).
* Leak check: `layer13/leakcheck.py` (adapted from `blind_leakcheck.py` for a no-Lean paper: machine
  labels h1/h2, host names, deposit/verification words, file and script names, tool names, URLs and
  paths, Lean/Mathlib words, check ids and §7 refs, step-3/runbook refs) → **PASS, 0 hits in every
  class**. The only residual words in the extract are mathematical citations ([DMSS20], [AG39B]).

## Stage 2 — blind writer

* Writer: **gemini-4-argon** via the Genspark Gemini proxy (`generateContent`, thinkingBudget 8192,
  maxOutputTokens 32000), not the writer of the paper (Genspark, deepseek-v4.1-flash) and not one of
  its three reviewers (Astra, Fable 5.2, Opus 5.5). It was given only `blind_extract.txt` in the
  prompt and told to read nothing else. `layer13/argon_blind_times.txt`: 2026-12-22T14:36:5xZ,
  100 s, finishReason STOP, 16,387 chars.
* Output: `layer13/BLIND_RESTATEMENT_ARGON.raw.md` (sha256 `e14e8297…`): 24 numbered items (Problem 1.1,
  Definition 2.1, Lemmas 2.2–2.11, Theorems 3.1, 3.2, 4.1, Lemma 4.2, Remark 4.3, Lemma 5.1,
  Propositions 5.2, 5.4, Corollary 5.3, Theorem 5.5), Tables 1–3, and a list of undefined terms.
  It ends "I read only the text of this message." (self-reported, not enforced).

## Stage 3 — pairing (built from the statement sheet, not by the blind writer)

| blind item | paper item | | blind item | paper item |
|---|---|---|---|---|
| Problem 1.1 | Problem 1.1 | | Lemma 2.11 | Lemma 2.11 (projective completion) |
| Definition 2.1 | Definition 2.1 (S1),(S2) | | Theorem 3.1 | Theorem 3.1 (spectrum) |
| Lemma 2.2 | Lemma 2.2 (index determined) | | Table 1 | Table 1 (eight parameters) |
| Lemma 2.3 | Lemma 2.3 (degrees, size) | | Theorem 3.2 | Theorem 3.2 |
| Lemma 2.4 | Lemma 2.4 (second moment) | | Theorem 4.1 | Theorem 4.1 |
| Lemma 2.5 | Lemma 2.5 (plane type) | | Lemma 4.2 | Lemma 4.2 (two-value case) |
| Lemma 2.6 | Lemma 2.6 (flag identity) | | Table 2 | Table 2 (12 profiles) |
| Lemma 2.7 | Lemma 2.7 (plane second moment) | | Remark 4.3 | Remark 4.3 (projective reading) |
| Lemma 2.8 | Lemma 2.8 (profiles) | | Lemma 5.1 | Lemma 5.1 (twelve classes) |
| Lemma 2.9 | Lemma 2.9 (directions) | | Proposition 5.2 | Proposition 5.2 |
| Lemma 2.10 | Lemma 2.10 (complement) | | Corollary 5.3 | Corollary 5.3 |
| | | | Proposition 5.4 | Proposition 5.4 (half-turn) |
| | | | Theorem 5.5 | Theorem 5.5 |
| | | | Table 3 | Table 3 (twelve instances) |

## Stage 4 — comparison row by row

Every one of the 24 items was compared with the printed statement on hypotheses, quantifiers,
conclusion and numbers. The comparison is a **SAME** in every row; the only differences found were
wording ambiguities, recorded here:

| item | blind reading | paper | verdict |
|---|---|---|---|
| Definition 2.1 | S1/S2 read as the two conditions of §1, x integer, k on 729 points | exactly the printed definition | SAME |
| Lemmas 2.2–2.10 | hypotheses, conclusions and all constants reproduced (2.3: u_P = x+10k_P, |L| = 91x; 2.4: 9x(91−x)/10; 2.5: 0≤j≤9, 10j lines; 2.6: 0≤k+j≤10; 2.7: 9j(10−j); 2.8: sum j = x, sum j² = x(x+9)/10; 2.9: x lines per direction; 2.10: parameter 81−x) | same | SAME |
| Lemma 2.11 | weights k_P/9 and 0 on H∞; projective line sums 0 or 1; converse for classes disjoint from Line(H∞) | same; converse cited [DMSS20, Theorems 3.2, 3.8] | SAME |
| Theorem 3.1, Table 1 | eight values {0,1,36,40,41,45,80,81}; statuses 0,1,40,41,80,81 realised, 36 and 45 open | same | SAME |
| Theorem 3.2 | 0,1,40,41,80,81 realised | same | SAME |
| Theorem 4.1 | (1) k∈[−3,5], degrees 6,16,…,86; (2) 1≤j≤7, 10…70 lines; (3) one of 12 multisets; (4) 36 lines per direction, 36 per direction in each parallel class | same | SAME |
| Lemma 4.2 | values −1, 2 on 378, 351 points; lines meet X in 3 or 6; j ∈ {3,6} | same | SAME |
| Table 2 | the twelve printed multisets, entries in [1,7] | same, listed as moment-admissible | SAME |
| Remark 4.3 | weights/degrees as Lemma 2.11; L ∪ Line(H∞) has parameter 37; nothing decided about 36 or 37 | same | SAME |
| Lemma 5.1 | twelve maps and orbit triples reproduced in order | same | SAME; blind flagged two ambiguities: $v\mapsto v^3$ and $v_3$; after the run the paper now defines both ("v₃ is the third coordinate of v, and v↦v^3 is the componentwise Frobenius map of GF(9)") |
| Propositions 5.2, 5.4, Corollary 5.3, Theorem 5.5 | point reflection; order-4 elements whose square is −1 or diag(−1,−1,1); half-turn; ten open subgroups | same | SAME |
| Table 3 | twelve rows with generator, order, vars, clauses and state (UNSAT: neg, homology; others not decided) | same | SAME |

Ambiguities recorded by the blind writer and resolved after the run: (i) v↦v³ and v₃ are now defined
in Lemma 5.1; (ii) "two-weight case" vs "two-value case" unified to the latter; (iii) the blind
writer noted that "C5" appears in §1 without definition — the sentence stands as a check reference in
the paper and was removed from the blind extract only.

## What this layer does not establish

It does not check the proofs (that is layer 12 and the prose itself), nor the truth of the cited
inputs [DMSS20], [AG39], [AG39B] (taken as printed; their own records). It establishes that the
printed statements of v0.13 are unambiguous and mean what a reader who sees only the mathematics
reads into them.

## Files

`layer13/blind_extract.txt`, `layer13/prompt_blind_argon.txt`, `layer13/BLIND_RESTATEMENT_ARGON.raw.md`,
`layer13/leakcheck.py`, `layer13/build_prompt_blind.py`, `layer13/run_blind_argon.py`,
`layer13/argon_blind_times.txt`, `layer13/paperacl36_blind_full.txt`.
