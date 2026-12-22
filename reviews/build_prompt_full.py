#!/usr/bin/env python3
"""Build the frozen full-remit review prompt for PaperACL36 (v0.12)."""
from pathlib import Path
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperACL36')
paper = (root / 'paper/PAPER.md').read_text()
verif = (root / 'records/VERIFICATION.md').read_text()
runs = (root / 'records/RUNS.md').read_text()
gate = (root / 'records/GATE.md').read_text()
code = ''
for f in ('sym12.py', 'spectrum_check.py', 'index_check.py', 'campaign.py', 'acl_cnf.py'):
    code += f'\n\n--- code/{f} ---\n' + (root / 'code' / f).read_text()
spec = (root / 'deposit/ACL36-deposit/verification/spectrum_check.json').read_text()
idx = (root / 'deposit/ACL36-deposit/verification/index_check.json').read_text()
syn = (root / 'deposit/ACL36-deposit/verification/sym12_h1.txt').read_text()

intro = ("You are reviewing a mathematics paper for a strict, careful referee report. Read everything below and "
         "then write the report only (no preamble).\n\nThis is a full review of the current revision of the "
         "paper: the whole text below is the revision under review. It has no Lean formalisation; its finite "
         "claims rest on prose proofs and on the checked machine records reproduced below.\n\n"
         "THE PAPER (Markdown, house format):\n\n")
what = ("\n\nVERIFICATION RECORD (verbatim):\n\n" + verif +
        "\n\nRUNS RECORD (verbatim):\n\n" + runs +
        "\n\nPRIOR-ART GATE (verbatim):\n\n" + gate +
        "\n\nSPECTRUM CHECK OUTPUT:\n\n" + spec +
        "\n\nINDEX MODEL CHECK OUTPUT:\n\n" + idx +
        "\n\nORBIT COUNT OUTPUT:\n\n" + syn +
        "\n\nCODE (the encodings and checking scripts referred to by the records):\n" + code + """

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Attack the proofs of
every lemma, theorem, proposition and corollary (Definition 2.1, Lemmas 2.1–2.9, Theorems 3.1 and 3.2,
Theorem 4.1, Remark 4.3, Lemma 5.1, Propositions 5.2 and 5.4, Corollary 5.3, Theorem 5.5, Problems 1.1
and 6.1). Look for missing hypotheses, wrong quantifiers, gaps, edge cases, parity and sign slips, wrong
or unverifiable sentence-level claims, and numbers in the tables or in the text that do not match.

(B) The class names and the records. Check that the class labels of Table 3 and of the records (`neg`,
`homology`, `line2`, `baer`, `trans`, `tv`, `tvb2`, `tvb3`, `j3`, `ord5`, `ord7`, `ord13`) correspond to
the generators and orbit counts actually used in `code/sym12.py`, in the orbit-count output, and in the
instance sizes of `RUNS.md`; that the decided/undecided status, the orbit counts, the variable and clause
counts, the solve times, the proof sizes and the VERIFIED flags are exactly those of the records; and that
every count and range the paper quotes (2/12, 10 undecided, 20 h 27 m, 6 d 23 h 45 m, 120.3 and 196.5 GiB,
7.1–18.3 GiB, 13.1–29.0 GiB, 3.6–16.0 million clauses, 36/81, 729/7371/819/91) matches.

(C) The internal statement apparatus. Build the two inventories. Inventory 1: every printed numbered
result (Definition, Lemma, Theorem, Proposition, Corollary, Problem, Remark) and every numbered
cross-reference — every reference must resolve to a printed statement of that number and kind, no two
statements may share a number, and no residual numbering from an earlier layout may survive. Inventory 2:
the paper against the records (`VERIFICATION.md`, `RUNS.md`, `GATE.md`) — the verification table C0–C8,
the statement of what was not done, the prior-art claims in §8 and the limits in §9.

(D) Claims and scope. Is anything over-claimed? Prior art: is §8 correctly scoped (the index form is
the re-derivation of [DMSS20]; the projective parameter list is cited from [AG39B, §9]; the profile count
and the half-turn proof are the paper's own); does §9 name everything that is not established; are the
existence question and the projective reading (Remark 4.3) stated without overreach?

(E) The verification record. Does §7 claim any computation, time, size, count or check that the records
below do not support? Is anything asserted about the campaigns that the stop record and `RUNS.md` do not
show? Are the limits (no Lean, ten undecided, partial DRAT output not certificates, CP-SAT/HiGHS second
model, Run D budget) stated honestly?

(F) Consistency and presentation. Abstract against the body (including no citations in the abstract),
the introduction's claims against the body, references cited in the text and vice versa, table numbering,
British spelling, Unicode mathematics in running text, and no machine or host names and no private paths.

(G) The symmetry question. Check Lemma 5.1's list of twelve maps and its orbit counts; the proofs of
Propositions 5.2 and 5.4 and Corollary 5.3; the reduction of Theorem 5.5 and whether its conclusion
matches the set of classes actually decided by the records; and whether any conclusion about parameters
(Theorem 3.1) or profiles (Theorem 4.1(3)) goes beyond what is proved or computed.

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one
sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.**
<what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending
phrase. If you find no issue in a category, say so in one line ("Checked: ...; no issue."). Do not invent
problems; do not praise.
""")
out = intro + paper.rstrip('\n') + what
(root / 'reviews').mkdir(exist_ok=True)
(root / 'reviews/prompt_full_v012.txt').write_text(out)
print('prompt chars', len(out))
