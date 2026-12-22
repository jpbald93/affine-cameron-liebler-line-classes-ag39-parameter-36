#!/usr/bin/env python3
"""Leak check for the no-Lean blind extract: report any mention of the verification record,
machines, files, URLs, tools or record names."""
import re, sys
text = open(sys.argv[1], encoding='utf-8').read()
pats = {
    'machine label h1': r'\bh1\b', 'machine label h2': r'\bh2\b',
    'host names': r'\b(jack|john|gmktec|ubuntu|linux)\b|Mac mini|macOS',
    'deposit/verification': r'\bverification\b|\bdeposit\b|\bresults_h[12]\b|RUNS\.md|GATE\.md|SHA256',
    'code / file names': r'\.py\b|\.json\b|\.jsonl\b|evidence/|campaign\.py|sym12|acl_cnf|orbit_',
    'tool names': r'drat|cake_lpr|kissat|CP-SAT|HiGHS|drat-trim|LRAT',
    'URLs / paths': r'https?://|github|/home/|~/',
    'Lean / formalisation': r'Mathlib|\.lean\b|sorry\b',
    'check ids / section 7 refs': r'check C\d|§7|C[0-9] (smoke|controls|regression|general|index|groups|cross-host|spectrum|profiles)',
    'step3 / runbook refs': r'\[step3\]|step-3|runbook',
}
bad = 0
for k, p in pats.items():
    ms = [(i + 1, m.group(0)) for i, ln in enumerate(text.split('\n')) for m in [re.search(p, ln)] if m]
    print(f"{k}: {len(ms)}" + (f" {ms[:8]}" if ms else ""))
    if k not in ('step3 / runbook refs',) and ms:
        bad += len(ms)
print("LEAK CHECK:", "FAIL" if bad else "PASS (0 hits in the hard classes)")
sys.exit(1 if bad else 0)
