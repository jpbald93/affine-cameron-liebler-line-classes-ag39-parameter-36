- **F1 (major) — §7, `SHA256SUMS`, `REVIEW_TRIAGE.md` Round 5.** The repository locator remains unpinned: no release tag or commit identifies v0.14. The historical certificates remain unavailable for direct verification; regeneration is not verification of the original proof bytes. Round 5 also incorrectly says the review prompt contains both complete results files and stop/provenance records: it contains excerpts only. The manifest establishes the advertised inventory, not independent inspection of those files.

- **F2 (minor) — `RUNS.md`, campaign 1; §§7, 9; `VERIFICATION.md`.** The h2 `ord5` file is 8,222,932,992 bytes = 7.658203125 GiB, hence **7.7 GiB**, not 7.6. Correct the h2 range to 3.2–7.7 GiB. Moreover, `cnf_sha256.txt` lists nonempty unseeded h2 `tv`, `tvb2`, `tvb3` proofs (45, 42, 43 MiB respectively). The fourteen stopped records are correctly identified, but distinguish documented full-duration runs from these additional short or otherwise undocumented outputs.

- **F4 (minor) — `LAYER13_BLIND.md`, Stages 1–2 and Files.** `layer13/argon_blind_times.txt` and `layer13/v013/` are claimed as retained files but absent from `SHA256SUMS`. The comparison covers six columns of Table 3, not the “whole” table. The manifest hashes of the current manuscript, extract, prompt and restatement agree with the stated hashes.

- **F5 (minor) — `LAYER14.md`, Theorem 4.1(4).** “91 directions (parallel classes of nine planes)” conflates line directions with parallel classes of planes. There are 91 of each, but each plane parallel class contains ten line directions. The proof applies Lemma 2.9 to those ten directions.

- **F6 (minor) — `STATEMENT_SHEET.md`, Lemma 2.8 and concluding sentence.** The first-moment derivation requires Lemma 2.5 as well as (S2). The assertion that the paper's numbers are entries of deposited records still omits the expressly quoted, separately undeposited [step3] measurements.

- **F7 (minor) — `LAYER15_CLAIMS.md`, Lemmas 2.9–2.10.** `NONE-FOUND` for Lemma 2.9 conflicts with §2's express attribution of its equivalent degree-at-infinity assertion to [DMSS20, Theorem 3.2]. Distinguish the established property from its elementary index-form proof.

- **F8 (major) — `campaign.py`, `check()`, `audit()`, `summary()`; §7.**
  - `check()` does not require an UNSAT solver result or the corresponding solver return code. `lrat_match_sat` also passes when the solver record has no LRAT hash, contrary to the unconditional three-hash description.
  - `audit()` never directly compares the recorded SAT and check LRAT hashes. It accepts absent `lrat_match_sat` and `lrat_match_previous` fields, does not require `ok` or `lrat_ok`, and can accept absent CNF/DRAT hashes through `None == None`. It skips even existing local files when either CNF or LRAT is absent.
  - `summary()` can report `check_ok=True` for historical records lacking the new return-code and hash checks.
  - §7 describes the strengthened criteria as having been applied to the certificate checks generally, whereas `VERIFICATION.md` correctly acknowledges that the historical C2 records cannot pass the new audit. Explicitly distinguish historical flags from fresh verification.

- **F10 (minor) — §3, §7 C7, `VERIFICATION.md` C7.** The moment observation concerns 34 candidate **parameters**, not 34 residues or a test only “at \(x=36\)”. There are four residue classes modulo 10.

- **F18 (minor) — References [step3], [runbook].** Filenames and dates are supplied, but neither working note has an accessible locator or appears in the manifest. The quoted measurements and runbook comparisons consequently remain independently untraceable.

- **F20 (minor) — `REVIEW_TRIAGE.md`, end of Round 4; `LAYER15_CLAIMS.md`.** The frozen-revision record is deposited under `verification/frozen_revision_v014.txt`, not `records/frozen_revision_v014.txt`; `GATE.md` is at the repository root, not `records/GATE.md`.

- **F21 (minor) — `LAYER13_BLIND.md`, `LAYER14.md`, Markdown tables.** Unescaped mathematical vertical bars, including `|L|`, `|d_i|` and `10 | x(91−x)`, introduce unintended table-cell separators in Markdown.

- **F25 (minor) — `campaign.py`, `controls()`.** `p.returncode in (10, 20)` accepts a SAT answer with UNSAT exit code and vice versa. Require 10 for the positive control and 20 for the negative control.

- **F26 (new, minor) — `campaign.py`, `done_sat()`, `sat()`, `collect()`.** The restart logic remains seed-insensitive: `done_sat()` keys only by mode and class and treats any recorded `s ` line, including `s UNKNOWN`, as decided. `sat()` silently succeeds when requested CNFs are missing or skipped, and `collect()` fabricates `rc=0` without recovering the solver's exit status. These behaviours undermine reproducible seeded reruns and reliable provenance.