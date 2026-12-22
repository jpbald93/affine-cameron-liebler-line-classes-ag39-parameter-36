#!/usr/bin/env python3
"""Build the frozen full-remit review prompt for PaperACL36 v0.13 (Astra 6.3 pass)."""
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
l13 = (root / 'LAYER13_BLIND.md').read_text()
l14 = (root / 'LAYER14.md').read_text()
l15 = (root / 'LAYER15_CLAIMS.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
triage = (root / 'REVIEW_TRIAGE.md').read_text()

intro = ("You are reviewing a mathematics paper for a strict, careful referee report. Read everything below and "
         "then write the report only (no preamble).\n\nThis is a full review of the FINAL revision (Draft v0.13, "
         "2026-12-22) of the paper: the whole text below is the revision under review. It has no Lean "
         "formalisation; its finite claims rest on prose proofs and on the checked machine records reproduced "
         "below. The layer records (blind restatement, restatement audit, claim table, statement sheet, earlier "
         "review triage) are included so that you can check what the paper says about them and whether the "
         "record supports it.\n\n"
         "THE PAPER (Markdown, house format):\n\n")
what = ("\n\nVERIFICATION RECORD (verbatim):\n\n" + verif +
        "\n\nRUNS RECORD (verbatim):\n\n" + runs +
        "\n\nPRIOR-ART GATE (verbatim):\n\n" + gate +
        "\n\nSPECTRUM CHECK OUTPUT:\n\n" + spec +
        "\n\nINDEX MODEL CHECK OUTPUT:\n\n" + idx +
        "\n\nORBIT COUNT OUTPUT:\n\n" + syn +
        "\n\nLAYER 13 — BLIND RESTATEMENT RECORD (verbatim):\n\n" + l13 +
        "\n\nLAYER 14 — RESTATEMENT AUDIT (verbatim):\n\n" + l14 +
        "\n\nLAYER 15 — CLAIM-BY-CLAIM TABLE (verbatim):\n\n" + l15 +
        "\n\nSTATEMENT SHEET (verbatim):\n\n" + sheet +
        "\n\nEARLIER REVIEW TRIAGE (verbatim):\n\n" + triage +
        "\n\nCODE (the encodings and checking scripts referred to by the records):\n" + code + """

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Attack the proofs of
every definition, lemma, theorem, proposition and corollary in the text (the index form in §2, the spectrum
and its lemmas, the parameter-36 structure of §4 including the two-value lemma and the profile count, the
twelve prime-order classes and the symmetry exclusions of §5 including the projective-completion lemma,
the half-turn exclusion and the restricted order-4 corollary, Theorem 5.5, and Problems 1.1). Look for
missing hypotheses, wrong quantifiers, gaps, edge cases, parity and sign slips, wrong or unverifiable
sentence-level claims, and numbers in the tables or in the text that do not match.

(B) The class names and the records. Check that the class labels of Table 3 and of the records (`neg`,
`homology`, `line2`, `baer`, `trans`, `tv`, `tvb2`, `tvb3`, `j3`, `ord5`, `ord7`, `ord13`) correspond to
the generators and orbit counts actually used in `code/sym12.py`, in the orbit-count output, and in the
instance sizes of `RUNS.md`; that the decided/undecided status, the orbit counts, the variable and clause
counts, the solve times, the proof sizes and the VERIFIED flags are exactly those of the records; and that
every count and range the paper quotes (2/12, ten undecided, the campaign-1 and campaign-2 coverage,
20 h and the campaign-2 durations, the GiB totals and per-class ranges, the clause counts, 36/81,
729/7371/819/91) matches.

(C) The internal statement apparatus. Build the two inventories. Inventory 1: every printed numbered
result (Definition, Lemma, Theorem, Proposition, Corollary, Problem, Remark, Table) and every numbered
cross-reference — every reference must resolve to a printed statement of that number and kind, no two
statements may share a number, and no residual numbering from an earlier layout may survive. Inventory 2:
the paper against the records (`VERIFICATION.md`, `RUNS.md`, `GATE.md`) and against the layer records
(`LAYER13_BLIND.md`, `LAYER14.md`, `LAYER15_CLAIMS.md`, `STATEMENT_SHEET.md`, `REVIEW_TRIAGE.md`) — the
verification table and its rows, the statement of what was not done, the prior-art claims and the limits.

(D) Claims and scope. Is anything over-claimed? Prior art: is the prior-art section correctly scoped
(the index form is the re-derivation of [DMSS20]; the projective parameter list is cited from [AG39B,
§9]; the profile count and the half-turn proof are the paper's own; no first-ness claim); does the
"What is new" / limits section name everything that is not established; are the existence question and
the projective reading stated without overreach? Does the claim table (layer 15) agree with the text?

(E) The verification record and the layers. Does the verification section claim any computation, time,
size, count or check that the records below do not support? Is anything asserted about the campaigns that
the stop record and `RUNS.md` do not show? Are the limits (no Lean, ten undecided, partial DRAT output not
certificates, the second model's uncertified answers, Run D budget) stated honestly? Does the restatement
audit (layer 14) actually compare every numbered statement with its source (the cited text, the prose
proof or the deposited check) — is any row wrong, missing or overstated? Does the blind restatement
(layer 13) cover every numbered statement and is its comparison honest?

(F) Consistency and presentation. Abstract against the body (including no citations in the abstract),
the introduction's claims against the body, references cited in the text and vice versa, table numbering,
British spelling, Unicode mathematics in running text, and no machine or host names and no private paths.

(G) The symmetry question. Check the list of twelve prime-order classes and its orbit counts; the proofs
of the point-reflection exclusion, the half-turn exclusion and the restricted order-4 corollary; the
reduction of Theorem 5.5 and whether its conclusion matches the set of classes actually decided by the
records; and whether any conclusion about parameters or profiles goes beyond what is proved or computed.

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one
sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.**
<what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending
phrase. If you find no issue in a category, say so in one line ("Checked: ...; no issue."). Do not invent
problems; do not praise.
""")
out = intro + paper.rstrip('\n') + what
(root / 'reviews').mkdir(exist_ok=True)
(root / 'reviews/prompt_astra63_final.txt').write_text(out)
print('prompt chars', len(out))
