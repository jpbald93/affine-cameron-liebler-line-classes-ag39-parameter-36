#!/usr/bin/env python3
"""Build the delta re-review prompt for PaperACL36 v0.14 (Astra 6.3)."""
from pathlib import Path
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperACL36')
def r(p): return (root/p).read_text()
paper = r('paper/PAPER.md')
verif = r('records/VERIFICATION.md'); runs = r('records/RUNS.md'); gate = r('records/GATE.md')
code = ''
for f in ('sym12.py','spectrum_check.py','index_check.py','campaign.py','acl_cnf.py'):
    code += f'\n\n--- code/{f} ---\n' + r(f'code/{f}')
spec = r('deposit/ACL36-deposit/verification/spectrum_check.json')
idx = r('deposit/ACL36-deposit/verification/index_check.json')
syn = r('deposit/ACL36-deposit/verification/sym12_h1.txt')
l13 = r('LAYER13_BLIND.md'); l14 = r('LAYER14.md'); l15 = r('LAYER15_CLAIMS.md')
sheet = r('STATEMENT_SHEET.md'); triage = r('REVIEW_TRIAGE.md')
prev = r('reviews/FINAL_REVIEW_ASTRA63.md')

import hashlib
paper_sha = hashlib.sha256((root/'paper/PAPER.md').read_bytes()).hexdigest()
changes = """
CHANGES FROM v0.13 TO v0.14 (PAPER.md sha256 aca34875... -> """ + paper_sha + """):
1. F1: §7 now prints the repository locator and SHA256SUMS, names code/ (incl. sym.py, orbit_ip.py), the
   x=40 witness cubes/x40_full.json.gz, verification/cnf_sha256.txt, says what is not shipped and how it
   is regenerated, and distinguishes raw records from the narrative VERIFICATION.md.
2. F2: campaign-1 coverage: §5, §7, §9, abstract, Intro item 3, RUNS.md and VERIFICATION.md now state the
   fourteen stopped records (baer, j3, line2, trans both machines; tv, tvb2, tvb3 h1 only; ord5, ord7,
   ord13 h2 only; seed 0) and qualify size ranges and s-line statement.
3. F3: instance hashes located in verification/cnf_sha256.txt everywhere; C6 row and RUNS header fixed.
4. F4: LAYER13_BLIND.md redone on v0.14: new blind extract incl. Tables 1-3 and Table 3 caption, leak
   check now flags any C0-C9 token (0 hits), new blind restatement by gemini-4-argon (25 items, all SAME),
   all hashes recorded.
5. F5: LAYER14.md rewritten against v0.14 (restricted Corollary 5.4; no Lemma 2.11 converse attributed to
   the lemma; parameter 37 construction explicit; Theorem 3.2 40 via x40 witness/C4; Theorem 4.1(2) j=0,8,9;
   Lemma 2.8 deps 2.4+2.7; Problem 6.1 gone; Table 1 row; 22+3 inventory).
6. F6: STATEMENT_SHEET.md regenerated from v0.14; 22 numbered items + Tables 1-3; Lemma 2.11 forward only;
   Theorem 3.2 deps = x40 witness + C4 + complement; Theorem 5.5 deps = Lemma 5.1 + Props 5.2, 5.3 (C3
   corroborating only); obsolete sentence gone.
7. F7: LAYER15_CLAIMS.md rewritten (Lemma 2.2 once; Lemma 2.4 single verdict; index-form refs to 2.3 and
   2.6; C2 described as consequence of [AG39] under a symmetry assumption, not a re-derivation; five unseen
   statements); GATE.md addendum fixed (Lemma 2.7; five; 8 returned/6 inspected) plus v0.14 addendum.
8. F8: campaign.py check() and audit() rewritten: exact success lines `s VERIFIED` / `s VERIFIED UNSAT`,
   exit status 0, fresh LRAT (deleted before drat-trim), CNF/DRAT/LRAT SHA-256 checks against the sat
   record, expected-key completeness, seed suffixes handled, --records option.
9. F9: Theorem 3.1 proof rewritten from Lemma 2.8 (x(x-1) === 0 mod 20) and the cited list; the C7
   moment filter is described after the proof as a separate observation, not a premise.
10. F10: spectrum_check.py records k_status for every parameter 0..91 and k_witness for feasible ones,
    leaves theorem fields null and exits non-zero on any UNKNOWN; regenerated spectrum_check.json.
11. F11: Theorem 4.1(3) proof adds the elementary enumeration via d_i = j_i - 4 (triples (2,0,0),(1,1,5),
    (1,2,1),(0,3,6),(0,4,2); 1,4,2,4,1 = 12) and says non-increasing nine-tuples (multisets).
12. F12: new unnumbered paragraph after Lemma 2.11 gives the reverse identification with the spread
    definition of [DMSS20] (degree x + 90 w_P; w=0 on H_infinity; k_P = 9 w_P; converse spread sum).
13. F13: §5 stabiliser wording: prime-order subgroup, Cauchy's theorem, chosen generator.
14. F14: §5/§7 orbit-quotient wording: one Boolean variable per orbit of line indicators, retained
    equivalent flags, orbit-key deduplication, multiplicity, flag sum giving (S1); no unsound reduction.
15. F15: C2 check scope (3 classes on h1, 9 on h2, one checked proof per class); index_check.py asserts
    totals and states flag bounds only; sym12.py compares fixed points with the expected table.
16. F16: abstract cube-search sentence and §6 worded as observed failure at small budgets.
17. F17: VERIFICATION determinism sentence: "second host supplied no additional seed", no identical-output claim.
18. F18: search count 8 returned / 6 inspected; DMSS20 abstract-only 14 Dec / full text 22 Dec; refs for
    [AG39B] (v1.0.2 URL), [step3] files, [runbook] v2; Proposition 5.2 attributed to [step3, Proposition 1].
19. F19: half-turn Proposition 5.3 and restricted Corollary 5.4 in reading order; docstrings updated
    (spectrum_check.py/index_check.py); inventory 22 items + 3 tables.
20. F20: §7 review sequence (three reports on v0.12, two deltas on v0.13, final check; two model families;
    triage header fixed); acknowledgement adds one sentence placing "Lean proofs" in the wider project.
21. F21: Tables in MiB; column "SAT-solver status"; "two certified UNSAT, ten unresolved by SAT"; abstract
    says integer function k; §2/§7 distinguish constraint groups C1-C3 of [step3] from checks C0-C9.
RUNS.md regenerated by gen_runs.py; VERIFICATION.md, GATE.md edited; paper.pdf rebuilt (14 pp, format gate
0 failures / 2 known warnings); deposit rebuilt.

SECOND ROUND (after the delta report DELTA_REVIEW_ASTRA63_v014.md):
- campaign-1 coverage fixed everywhere to SEVEN instances on each machine (baer, j3, line2, trans both;
  tv, tvb2, tvb3 h1 only; ord5, ord7, ord13 h2 only; 14 records).
- Theorem 3.1 second step: applying the list to x leaves 56; applying it to 81-x removes 56.
- affine spread has 81 lines (729/9), fixed in PAPER and LAYER14; LAYER14 wording 91 parallel classes,
  34 candidates / 18 values; LAYER14 reverse-identification row matches PAPER's citations (Theorem 3.2,
  Lemma 4.4).
- STATEMENT_SHEET: Lemma 2.11 cites [DMSS20, Theorem 3.2, Lemma 4.4]; Lemma 5.1 maps from
  [AG39B, Appendix A] implemented in sym12.py; §7 wording fixed.
- GATE: Lemma 2.4 excluded from the DMSS20 list, non-trivial qualifier on the projective list, [Ih24];
  LAYER15: invariance under a prime-order subgroup, queries quoted as in GATE.
- §8 and LAYER15 quote the three actual GATE search strings.
- spectrum_check.py: keys initialised, UNKNOWN leaves theorem fields null without crashing; §3 says
  witness for each feasible one.
- campaign.py: check() returns non-zero on failure, requires lrat_ok, lrat_match_sat, lrat_match_previous;
  audit() requires the complete expected set (12 two + general neg,homology), rc 0, all three hashes,
  refuses an empty set, hashes local DRAT; collect uses seed suffixes; summary groups by seed and
  reports check_ok; controls() creates proofs dir, checks rc and expected s-line, returns non-zero.
  VERIFICATION states that the pre-v0.14 check records predate these fields and the two C3 certificates
  were re-checked fresh (cert_provenance.txt).
- acl_cnf.py build() docstring updated; C0a output added as verification/c0_gadgets.txt.
- LAYER13 was re-run on the final text (see the hashes in LAYER13_BLIND.md).
"""

intro = ("You are re-reviewing a mathematics paper after a revision. Your previous report is included below "
         "(FINAL_REVIEW_ASTRA63.md, on v0.13). The authors revised the paper to v0.14 to fix your findings. "
         "Check that every major finding is actually fixed in the v0.14 text, records, layers and code, that the "
         "fixes are correct, and that no new error or inconsistency was introduced. Report ONLY remaining "
         "defects (with F-numbers), or state clearly that the revision is clean. Be concise but exact.\n\n")

dep = root/'deposit/ACL36-deposit'
manifest = ('\n\nDEPOSIT MANIFEST (SHA256SUMS):\n' + (dep/'SHA256SUMS').read_text() +
            '\n\nCNF SHA-256 (both machines):\n' + (dep/'verification/cnf_sha256.txt').read_text() +
            '\n\nRAW RESULTS h1 (first 4 lines):\n' + '\n'.join((dep/'verification/results_h1.jsonl').read_text().splitlines()[:4]) +
            '\n\nRAW RESULTS h2 (first 4 lines):\n' + '\n'.join((dep/'verification/results_h2.jsonl').read_text().splitlines()[:4]) +
            '\n\nCAMPAIGN-2 STOP RECORD (head):\n' + (dep/'verification/campaign2_stop.json').read_text()[:600] +
            '\n\nCERT PROVENANCE (head):\n' + (dep/'verification/cert_provenance.txt').read_text()[:800] +
            '\n\nC0A GADGET OUTPUT:\n' + (dep/'verification/c0_gadgets.txt').read_text() +
            '\n\nThe full deposit is the public repository; every file listed in SHA256SUMS exists there.')
what = ("\n\nYOUR PREVIOUS REPORT (on v0.13):\n\n" + prev +
        manifest +
        "\n\nTHE v0.14 PAPER (Markdown, full text):\n\n" + paper +
        "\n\n" + changes +
        "\n\nv0.14 VERIFICATION RECORD:\n\n" + verif +
        "\n\nv0.14 RUNS RECORD:\n\n" + runs +
        "\n\nv0.14 PRIOR-ART GATE:\n\n" + gate +
        "\n\nv0.14 SPECTRUM CHECK OUTPUT (trimmed to the keys):\n\n" + spec[:6000] +
        "\n\nv0.14 INDEX MODEL CHECK OUTPUT:\n\n" + idx +
        "\n\nv0.14 ORBIT COUNT OUTPUT (h1):\n\n" + syn +
        "\n\nv0.14 LAYER 13 — BLIND RESTATEMENT:\n\n" + l13 +
        "\n\nv0.14 LAYER 14 — RESTATEMENT AUDIT:\n\n" + l14 +
        "\n\nv0.14 LAYER 15 — CLAIM TABLE:\n\n" + l15 +
        "\n\nv0.14 STATEMENT SHEET:\n\n" + sheet +
        "\n\nv0.14 REVIEW TRIAGE (round 4 appended):\n\n" + triage +
        "\n\nv0.14 CODE:\n" + code +
        "\n\nWrite the delta report only (no preamble). For each finding that remains, give its number, what is "
        "still wrong, and the exact location. If all are fixed and no new defect exists, say so in one line.")
(root/'reviews/prompt_astra63_v014.txt').write_text(intro + what)
print('chars', len(intro + what))
