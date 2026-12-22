- **F1 (major) — §7; verification apparatus.** The repository URL is not pinned to a release or commit. The supplied revision still omits `SHA256SUMS`, the raw JSONL files, certificate provenance, campaign-2 stop record, `sym.py`, `orbit_ip.py`, the parameter-40 witness and the reproduction README. The asserted deposit contents and certificate regeneration therefore remain independently unverified. C0a is still identified only as console output in `VERIFICATION.md`.

- **F2 (major) — Abstract, §1 item 3, §§5 and 7, `RUNS.md` campaign 1, `VERIFICATION.md` campaign 1.** All six locations retain the unsupported claim of ten runs on h2 and seven on h1. The enumerated fourteen records establish **seven on each host**, four shared and three exclusive to each. The change list and round-4 triage incorrectly mark this correction as applied.

- **F3 (major) — §7 C6.** The hash locator is corrected, but `verification/cnf_sha256.txt` is not supplied. The twelve paired digests and cross-host byte identity remain unverified.

- **F4 (major) — `LAYER13_BLIND.md`, heading and Stage 1.** The purported final input has SHA-256 prefix `c00acad8…`, whereas the supplied v0.14 change list identifies `9e493e1a…`. The final-text comparison is therefore not established. Stage 4 also records a Lemma 5.1 ambiguity before claiming that Lemma 2.2 raised the only ambiguity.

- **F5 — `LAYER14.md`.** The reverse-identification row repeats the erroneous 91-line spread count (F12). Theorem 4.1(4)'s row says “nine parallel classes”; there are **91 parallel classes of nine planes each**. Theorem 3.1's row confuses 34 and 18 candidate integers with residue classes: there are four residue classes at each modulus.

- **F6 — `STATEMENT_SHEET.md`, Lemmas 2.11 and 5.1.** The former attributes a citation of [DMSS20, Theorem 3.8] to the unnumbered paragraph, which does not cite it. The latter attributes the twelve maps to [step3], whereas §7 identifies the twelve group actions as this paper's contribution. Reconcile the provenance.

- **F7 — `GATE.md`, v0.10/v0.11 addendum; `LAYER15_CLAIMS.md`, Theorem 5.5.** The gate still attributes Lemmas 2.2–2.6 collectively to [DMSS20], including Lemma 2.4, contrary to layer 15, and states the projective parameter list without its non-triviality qualification. Layer 15 describes C2 as restricted to classes with a prime-order stabiliser; the restriction is invariance under a prime-order **subgroup** of the stabiliser.

- **F8 (major) — `campaign.py`, `check()`, `audit()`, `_reap()`, `collect()` and `summary()`; §7 and `VERIFICATION.md`.** The revised acceptance machinery still does not implement its advertised guarantees:
  - `_reap()` and `collect()` record no LRAT hash; `check()` records the newly generated hash but never compares it with an expected one. Its `ok` condition omits that comparison, and failed or missing checks still yield process exit status zero.
  - `audit()` accepts missing CNF/DRAT hashes, ignores recorded checker return codes, does not require an LRAT hash when files are absent, and never hashes the local DRAT. It can report `PASS` for an empty expected set.
  - Expected keys are inferred exclusively from surviving UNSAT records, with duplicate host records overwritten; completeness of the advertised C2/C3 set is not established. The printed passing count includes failed checks.
  - `collect()` ignores seed suffixes; `summary()` combines records without matching seeds and reports checker flags rather than overall acceptance.
  
  The historical C2 checks have not been demonstrated to satisfy the revised criteria.

- **F9 — Theorem 3.1, second step.** Applying the projective list to **both** \(x\) and \(81-x\) cannot leave 56, as the sentence claims. Applying it to \(x\) alone leaves nine candidates; applying it to the complement removes 56.

- **F10 — `spectrum_check.py`, main routine; §3 following Theorem 3.1.** A first-stage UNKNOWN sets `spectrum = None` before subsequent `spectrum.append(x)` calls, causing `AttributeError` if another candidate passes. An UNKNOWN arising only in `plane_types()` leaves `projective_filter` and `spectrum_theorem` undefined, causing `KeyError` before JSON output. Neither path reliably produces the promised provisional record. Section 3 also incorrectly promises a witness for every case rather than every feasible case.

- **F12 — §2, unnumbered paragraph following Lemma 2.11; `LAYER14.md`, corresponding row.** An affine line spread contains \(729/9=81\) lines, not 91. The corrected summation proves the intended equivalence.

- **F14 — `acl_cnf.py`, `build()` docstring.** It still asserts “one variable per orbit” and “each constraint is generated once per orbit of its support”, contrary to the corrected implementation description in §7.

- **F18 — §8, references and `GATE.md`.** The actual search strings recorded in the gate differ from those attributed to it in §8 and layer 15. The gate retains the obsolete `[DH24]` label. [step3] and [runbook] are identified by filenames but still lack accessible deposit locators.

- **F25 (new) — `campaign.py`, `controls()`.** The command creates `$WORK/cnf` but not `$WORK/proofs` before requesting DRAT output. A clean-workspace control run can consequently fail; the solver return code is not checked, and the command can nevertheless exit successfully.