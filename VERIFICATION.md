# Verification record — affine CL classes of AG(3,9), parameter 36

This file is a pointer to the commands and to the raw records; the values in the paper's tables are
entries of `verification/results_h1.jsonl`, `verification/results_h2.jsonl`, `RUNS.md` or the check
record named below, and this prose is not an independent source. The two machines are called h1 and h2
in the records (no other name is used for them):

* h1 — x86-64, 32 cores, 30 GB, kissat 4.0.4 (`~/ag39/tools/kissat/build/kissat`), drat-trim
  (`~/ag39/tools/drat-trim/drat-trim`), cake_lpr (`~/cake_lpr/cake_lpr`), Python 3.14.3, root
  `~/acl36`.
* h2 — arm64, 18 cores, 48 GB, the same three binaries under the same relative paths, Python
  3.12.15, root `~/acl36`.

The instance generator is `code/acl_cnf.py` (unchanged from the step-3 package), driven by
`code/campaign.py`; the twelve group actions are `code/sym12.py` (new; checked against the orbit
table); the second model is `code/orbit_ip.py` (CP-SAT, unchanged except that it now accepts the
twelve names) and `code/orbit_mip.py` (HiGHS, no run reported). The class names follow the working
note: `homology` is diag(−1,−1,1) (the half-turn, 9 fixed points, 369/3731/419 orbits) and
`line2` is diag(−1,1,1) (the homology, 81 fixed points, 405/3771/455 orbits).

## Checks and where each one is recorded

| id | check | command | record |
|---|---|---|---|
| C0a | gadget tests of the encoding | `python3 test_gadgets.py` | `verification/c0_gadgets.txt` (9 gadget families, 0 failures; run 22 December 2026) |
| C0b / C5 | the twelve group actions, order, fixed points and orbit counts | `python3 sym12.py` | `verification/sym12_h1.txt`, `sym12_h2.txt`, 12/12 rows match the expected table |
| C1 | controls: x = 40 line vector fixed accepted, one bit changed rejected | `python3 campaign.py controls` | `verification/results_h1.jsonl`, `results_h2.jsonl` kind=`control`; DRAT/LRAT of the negative control checked separately (heap 20000) |
| C2 | two-weight regression, twelve symmetry-restricted instances | `campaign.py gen/sat/check --mode two` | `results_h1.jsonl`, `results_h2.jsonl`, `kind=sat|check` |
| C3 | general case, 12 instances (Theorem 5.5) | `campaign.py gen/sat/check --mode general` | same files, `mode=general` |
| C4 | the lemmas of §2 on a known class of parameter 40 | `python3 index_check.py` | `verification/index_check.json` |
| C6 | cross-machine identity of instances | `sha256sum cnf/*.cnf` on both machines; `campaign.py gen` rebuilds the CNFs | `verification/cnf_sha256.txt` (paired SHA-256 values); the proof columns of `RUNS.md` hold sizes only |
| C7 | moment-feasibility observation at x = 36 (not used in the proof of Theorem 3.1) | `python3 spectrum_check.py` | `verification/spectrum_check.json` (`k_status` for every parameter 0–91, `k_witness` for each feasible one, 34 → 16, no `UNKNOWN`; theorem fields would be null on any UNKNOWN) |
| C8 | the twelve profiles | `python3 spectrum_check.py` (B) | `verification/spectrum_check.json` (`profiles36`) |
| C9 | second model per class | `orbit_ip.py <group> 36 900` on h2 | `verification/cpsat_h2.log` (repeated runs listed in `RUNS.md`) |

Checker acceptance (`campaign.py check`, `audit`): a check passes only on the exact success line (`s VERIFIED` from drat-trim, `s VERIFIED UNSAT` from cake_lpr) with exit status 0, an LRAT written fresh by that drat-trim run, and CNF, DRAT and LRAT SHA-256 equal to the corresponding `sat` record; `audit` requires a passing check record for every expected UNSAT instance (the twelve C2 `two` classes and the two C3 classes `neg`, `homology`, all at seed 0), refuses an empty expected set, and re-hashes the local CNF, DRAT and LRAT and re-runs cake_lpr where the files are present. The check records written before v0.14 (the twelve C2 rows and the two C3 rows) predate these fields (no return code, no CNF/DRAT hash in the `check` record); the historical C2 flags are therefore recorded, not re-demonstrated under the new criteria, and the two C3 certificates were re-checked freshly (`cert_provenance.txt`).

## What the runs establish, exactly

* C2: twelve two-weight instances (parameter 36, k ∈ {−1,2}, the AG39 case) with the orbit quotient
  by one of the twelve prime-order groups are unsatisfiable, 12/12 on each machine. Each proof was
  checked by drat-trim and cake_lpr on one machine only: three classes on h1 (neg, homology, line2)
  and nine on h2. This is a regression against a consequence of [AG39] (the symmetric two-weight
  classes are empty); it is not a re-derivation of [AG39]'s theorem, which makes no symmetry
  assumption.
* C3: twelve general instances, one per conjugacy class of prime-order subgroups. Two are certified
  UNSAT: `neg` (point reflection) and `homology` = diag(−1,−1,1) (the half-turn), drat-trim and
  cake_lpr VERIFIED on h1; the half-turn is also excluded by the hand proof of Proposition 5.3. The
  remaining ten (`line2` = diag(−1,1,1) among them) are unresolved by the SAT searches (below). The
  hand proofs of Propositions 5.2 and 5.3 prove Theorem 5.5 without the two certificates.
* C1: the encoding fixes all 7371 line variables to a known class with parameter 40 and accepts it
  (SAT in 5.5 s); changing one of those fixed bits from 1 to 0 gives an unsatisfiable instance
  (3.2 s), whose DRAT was checked by drat-trim (16 s, LRAT byte-identical to the stored one) and
  cake_lpr (48.7 s, `--CML_HEAP_SIZE=20000`; heap 8000 exhausts on this 41-million-clause control).
  It is a unit-consistency test of the encoding, not a search test, and it does not exercise the
  orbit-quotient path. See `verification/cert_provenance.txt`.
* C4: on the same class, the index computed from the line sums is integral with values in [−4,2],
  |L| = 3640, sum k = 360 and sum k² = 1836, the degrees are 40 + 10k, the plane types are 3, 4
  and 6, every parallel class has profile 3 3 3 3 4 6 6 6 6, the identities of Lemmas 2.4, 2.7 and
  2.8 hold with equality, and the flag bounds hold on every flag. The script asserts the totals and
  exits non-zero on any failure; the flag bounds are checked, not the full flag identity.
* C7: of the 34 parameters in [0,81] with x ≡ 0,1,5,6 (mod 10), exactly sixteen admit the box and
  moment conditions of Lemmas 2.3 and 2.4 (a CP-SAT model over the multiplicities, exact on
  integers). The JSON records `k_status` for every parameter 0–91 (`yes`, `no`, `unknown`, or
  `early` for an arithmetic rejection) and `k_witness` for each feasible parameter; there was no
  UNKNOWN, and any UNKNOWN would leave the theorem fields null and exit non-zero. This moment filter
  is a separate observation: the proof of Theorem 3.1 in the paper uses Lemma 2.8 instead. The
  step from the 18 congruence candidates to the eight values uses the projective list of [AG39B, §9]
  (via Lemma 2.11 and Lemma 2.10), which is cited, not re-derived.
* C8: the twelve profiles of Theorem 4.1(3) are the moment-admissible multisets (sum 36, sum of
  squares 162, entries in [1,7]); the recorded output agrees with Table 2. The paper also gives the
  elementary enumeration of these twelve multisets, so the count does not rest on this record.
* C9: the index model in CP-SAT, restricted to each group, returns INFEASIBLE for `neg`, `homology`
  and `ord13` (90 s and 62 s in the two `ord13` runs), and UNKNOWN for the other classes at the
  900 s cap. These answers carry no certificate and are not used in any proof; the `ord13` SAT
  instance remains undecided.

## The two campaigns on the ten undecided general-mode instances

The fourteen campaign-1 stopped logs and the twenty campaign-2 logs contain no s-line: 0 of 10
decided in either campaign. The records are `RUNS.md` and `verification/results_h1.jsonl` /
`results_h2.jsonl` (the campaign-1 `stopped` records); the second campaign has its own stop record,
`verification/campaign2_stop.json`.

* Campaign 1: default seed 0 on both machines; seven instances ran on each machine: fourteen
  stopped records — baer, j3, line2 and trans on both machines, tv, tvb2 and tvb3 on h1 only,
  ord5, ord7 and ord13 on h2 only. No additional seed was supplied; no claim of identical output is
  made (the stopped proof files differ in length, as the stops came at different moments). It was stopped on
  15 December 2026 at 11:38Z, after 20 h 27 m. The fourteen stopped proof files were 1.5–3.7 GiB on
  h1 and 3.2–7.7 GiB on h2. `cnf_sha256.txt` also lists three small unseeded h2 proof files (tv,
  tvb2, tvb3: 45, 42, 43 MiB, dated 15 December); they are not among the fourteen stopped records and
  no claim uses them. Each stopped record's `note` field reads "stopped at the 7:30 AM EST
  deadline"; the recorded `ts` is the true instant, 11:38Z (about 50 minutes before that deadline),
  and the note is not used.
* Campaign 2: new seeds because kissat is deterministic — seed 11 on h1, seed 13 on h2; launched
  15 December 2026 at 13:46:33Z (h1; h2 at 13:48:42Z) and stopped on 22 December 2026 at 13:32:21Z
  (h1; h2 at 13:32:26Z) by the author's decision, after 6 d 23 h 45 m 48 s (h1) and 6 d 23 h 43 m
  44 s (h2). Process ids stopped: on h1 campaign.py pid 2210137 and kissat pids 2210138–2210147;
  on h2 campaign.py pid 26193 and kissat pids 26194–26203; the local monitor of the run was
  stopped as well. Final proof sizes (bytes, partial DRAT output, NOT certificates):

  | class | h1 bytes | h2 bytes |
  |---|---|---|
  | baer | 7,610,564,608 | 14,054,064,128 |
  | j3 | 9,206,497,280 | 15,852,371,968 |
  | line2 | 10,734,272,512 | 19,056,820,224 |
  | ord13 | 17,939,038,208 | 27,321,696,256 |
  | ord5 | 19,659,751,424 | 31,112,298,496 |
  | ord7 | 11,280,580,608 | 18,107,858,944 |
  | trans | 18,084,790,272 | 27,194,818,560 |
  | tv | 15,976,103,936 | 25,964,838,912 |
  | tvb2 | 9,572,450,304 | 16,464,740,352 |
  | tvb3 | 9,090,105,344 | 15,820,914,688 |

  Totals: h1 129,154,154,496 bytes (120.3 GiB), h2 210,950,422,528 bytes (196.5 GiB).

  No certificate was produced for any of the ten; the partial proofs establish nothing and are not
  used in the paper except as sizes.

## Provenance of the two general-mode certificates (re-checked 2026-12-22)

`verification/cert_provenance.txt`. On h1, the SHA-256 of `cnf/general_neg.cnf`,
`proofs/general_neg.drat` and `proofs/general_neg.lrat` equal the values recorded in
`results_h1.jsonl` (and likewise for `homology`). Fresh runs of drat-trim on the stored DRAT files
printed the exact line `s VERIFIED` with exit status 0 and wrote an LRAT byte-identical to the stored
one; cake_lpr (`--CML_HEAP_SIZE=8000`) on the stored LRAT files printed the exact line
`s VERIFIED UNSAT` with exit status 0 (neg 19 s, homology 16 s). Both certificates therefore still
verify as recorded; the fresh runs are the record, not the older flags. The control `x40_negctl` was re-checked
too: drat-trim VERIFIED and cake_lpr VERIFIED UNSAT at heap 20000.

## What was not done

* No Lean file. The paper's numbered results rest on prose proofs, on the machine records above, or
  on both. Layers 10 and 11 have no object.
* The ten undecided general-mode instances remain undecided by the SAT searches; two campaigns
  (20 h and about 7 days, seeds 0 and 11/13) produced no answer for any of them. C9's INFEASIBLE
  answers for `neg`, `homology` and `ord13` are uncertified.
* No HiGHS run is reported.
* The AG39-style encoding (`ag39_style.py`) was not rebuilt or re-timed; the timing comparison of §6
  is quoted from the step-3 report.
* Run D (the five cubes) was run at 600 s of CP-SAT and 1200 s of kissat per cube, far below the
  runbook's 24 h / 72 h stop budget. It measures the encodings and nothing more. The `tvb3` split
  cubes are recorded at 6018–6078 s of kissat with no answer.
* No satisfiable control exercises the orbit-quotient path; C1 fixes the whole line vector; C2 is
  symmetry-restricted. The two SAT-certified general exclusions are not load-bearing (the hand
  proofs of Propositions 5.2 and 5.3 cover the same two classes).
* The AI statement in the paper is the canonical house paragraph plus the scope sentence for a paper
  with no Lean formalisation: no numbered result is stated in Lean or checked by the Lean kernel.
  The title warns in the format checker because it does not say "… in Lean 4"; nothing is formalised.

## Deliberate departures from the house format

1. The title does not say "… in Lean 4" because nothing is formalised; the checker warns.
2. `pdftotext` opens with "Aﬀine" (the ﬀ ligature), so the checker's title test warns; page 1 carries the
   title, the author block, the ORCID and the date.
