#!/usr/bin/env python3
"""Build the blind extract of paper/PAPER.md v0.14: all numbered statements (22) and Tables 1-3,
with every mention of a check, record, script, machine, deposit path or verification section removed.
Deterministic: run from AFM/PaperACL36."""
import re
from pathlib import Path

ROOT = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperACL36')
src = (ROOT / 'paper/PAPER.md').read_text()

# 1. sections 1-6 (every numbered statement and Tables 1-2)
start = src.index('## 1. Introduction')
end = src.index('## 7. Verification')
text = src[start:end]

# 2. Table 3 from section 7: class, generator, order, vars, clauses, SAT-solver status only
m = re.search(r'\n\| class \| generator \| order \| vars \| clauses \| SAT-solver status \|[^\n]*\n\|[^\n]*\n((?:\|[^\n]*\n)+)', src)
assert m
rows = []
for line in m.group(1).strip().splitlines():
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) >= 6:
        rows.append('| ' + ' | '.join(cells[:6]) + ' |')
table3 = ('\n## 7. The twelve general-mode instances\n\n'
          '**Table 3.** The twelve general-mode instances of Theorem 5.5 (x = 36, vertical flags, point line\n'
          'sums, orbit quotient by the group of Lemma 5.1).\n\n'
          '| class | generator | order | vars | clauses | SAT-solver status |\n'
          '|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n')
text = text.rstrip() + '\n' + table3

# 3. targeted removal of record / check / tool / script / machine mentions (keep the mathematics)
repl = [
    # section 1
    ("(Lemma 5.1, from [AG39B, Appendix A]; the completeness of the list is cited, the orbit counts are re-checked in C5)",
     "(Lemma 5.1, from [AG39B, Appendix A]; the completeness of the list is cited, the orbit counts are re-checked)"),
    ("This text is written to become Section 12 of the journal version of [AG39B]: §2 here is its Lemma 12.2, §3 its spectrum, and §4 its worked q = 9 case. That §9 of [AG39B], from which the projective parameter list is quoted, does not depend on this section.",
     "This text is written to become Section 12 of the journal version of [AG39B]: §2 here is its Lemma 12.2, §3 its spectrum, and §4 its worked q = 9 case."),
    ("What is not claimed is stated in §9: there is no Lean formalisation of this paper, ten of the twelve symmetry instances are not decided, and the existence question is untouched.",
     "What is not claimed: there is no Lean formalisation of this paper, ten of the twelve symmetry instances are not decided, and the existence question is untouched."),
    # section 2
    ("the plane-direction rows of the encoding (constraint group C1 of [step3]) together with the vertical flag rows imply (S1), and the profile rows (constraint group C3 of [step3]) fix x. Here C1–C3 name constraint groups of the encoding of [step3]; they are different objects from the verification checks C0–C9 of §7, which happen to carry the same labels.",
     "the plane-direction rows of the encoding together with the vertical flag rows imply (S1), and the profile rows fix x."),
    ("hold with equality (§7, check C4).", "hold with equality."),
    # section 3
    ("The CP-SAT moment filter C7 of §7 is a separate observation, not a premise of this proof: for each of the 34 candidate parameters it tests whether 729 integers in the box −x/10 ≤ k ≤ (91−x)/10 have the two moment sums (S2) and Lemma 2.4, finds sixteen values and records the status of every case and a witness for each feasible one.\n\n", ""),
    ("The class of parameter 40 is the known class shipped in `cubes/x40_full.json.gz` of the deposit (from the earlier cyclic searches; its index form is re-checked in C4, §7); its complement gives 41 (Lemma 2.10).",
     "The class of parameter 40 is a known class from the earlier cyclic searches (its index form is re-checked on it); its complement gives 41 (Lemma 2.10)."),
    ("40 by the known class of check C4, 41 by its complement (Lemma 2.10)", "40 by a known class, 41 by its complement (Lemma 2.10)"),
    # section 4
    ("The record C8 (`spectrum_check.py` (B)) agrees with the list.", "Table 2 lists them."),
    # section 5
    ("The maps and the counts above were recomputed in C5 (`sym12.py`); they agree with [AG39B, Appendix A].",
     "The maps and the counts above were recomputed; they agree with [AG39B, Appendix A]."),
    ("The point reflection −v is Proposition 5.2, and it is also excluded by satisfiability (Table 3, row `neg`). The half-turn diag(−1,−1,1) is Proposition 5.3, and it is also excluded by satisfiability:",
     "The point reflection −v is Proposition 5.2, and it is also excluded by satisfiability (Table 3). The half-turn diag(−1,−1,1) is Proposition 5.3, and it is also excluded by satisfiability:"),
    ("is unsatisfiable for diag(−1,−1,1), and the unsatisfiability is certified by a DRAT proof checked by drat-trim and its LRAT by the verified checker cake_lpr (Table 3, row `homology`; §7, C3). For diag(−1,1,1) no certificate was obtained: its general-mode instance is one of the ten undecided classes. The same encoding is unsatisfiable for the twelve symmetry-restricted instances in the two-value case, where a class would be a set of type (3,6) and [AG39] says there is none; that regression, 12/12 on each machine, is §7, C2.",
     "is unsatisfiable for diag(−1,−1,1), and the unsatisfiability is certified (Table 3). For diag(−1,1,1) no certificate was obtained: its general-mode instance is one of the ten undecided classes. The same encoding is unsatisfiable for the twelve symmetry-restricted instances in the two-value case, where a class would be a set of type (3,6) and [AG39] says there is none; that regression holds 12/12 on each machine."),
    ("(every required flag is represented by a retained equivalent flag and repeated orbit literals keep their multiplicity; §7)", "(every required flag is represented by a retained equivalent flag and repeated orbit literals keep their multiplicity)"),
    ("each was built on both machines from the same code, and the instances are byte-identical (§7, C6; the paired SHA-256 values are in `verification/cnf_sha256.txt`).",
     "each was built on both machines from the same code, and the instances are byte-identical."),
    ("They are recorded, not claimed: Table 3 marks each row with its state, `RUNS.md` in the deposit carries the sizes and both campaigns, `verification/cnf_sha256.txt` the instance hashes, and §9 says what is missing.",
     "They are recorded, not claimed: Table 3 marks each row with its state."),
    # section 6
    ("(600 s of CP-SAT with 32 workers and 1200 s of kissat per cube, §7)", "(600 s of CP-SAT with 32 workers and 1200 s of kissat per cube)"),
]
for a, b in repl:
    n = text.count(a)
    assert n == 1, (n, a[:80])
    text = text.replace(a, b)

# machine labels and tool names are replaced by neutral names in the blind text
text = re.sub(r'\bh1\b', 'machine I', text)
text = re.sub(r'\bh2\b', 'machine II', text)
text = text.replace('CP-SAT', 'the constraint solver').replace('kissat', 'the CDCL solver')

# 4. residual leak check: hard classes must be 0
bad_patterns = {
    'machine label h1/h2': r'\bh[12]\b',
    'host names': r'\b(' + '|'.join(['gm' + 'ktec', 'ja' + 'ck', 'jo' + 'hn']) + r')\b|Mac mini|macOS',
    'records/deposit': r'\bverification\b|\bdeposit\b|results_h[12]|RUNS\.md|GATE\.md|SHA256|SHA-256',
    'scripts/files': r'\.py\b|\.json\b|\.jsonl\b|cnf_sha256|campaign\.py|sym12|acl_cnf|orbit_|spectrum_check|index_check',
    'tools': r'\bdrat\b|cake_lpr|kissat|CP-SAT|HiGHS|drat-trim|LRAT|PRIMARY|SAT solver',
    'check ids': r'\bC[0-9]\b|§7',
}
for name, pat in bad_patterns.items():
    hits = [(i + 1, l) for i, l in enumerate(text.splitlines()) if re.search(pat, l)]
    assert not hits, (name, hits[:4])

out = ROOT / 'layer13/blind_extract.txt'
out.write_text('# Blind extract — the mathematics of the draft (v0.14)\n\n' + text)
print('chars', len(out.read_text()), 'lines', len(out.read_text().splitlines()))
