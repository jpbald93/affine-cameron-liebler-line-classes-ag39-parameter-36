# Runs

`results_h1.jsonl` and `results_h2.jsonl` hold the raw records. The two machines are h1, a 32-core x86-64 machine with 30 GB of memory, and h2, an 18-core arm64 machine with 48 GB; no other name is used for them here. The `s` column is the driver's elapsed time to reaping (wall-clock seconds on one core per class; an upper bound for a queued run, the solve time for a single run); "proof" is the DRAT size in MiB; the instance hashes are in `verification/cnf_sha256.txt`; the checks are drat-trim (DRAT → LRAT) and cake_lpr on that LRAT. A verification is shown on the machine where it was made: for the nine classes whose check column is filled on h2 the same instance was also solved unsatisfiable on h1, and the three checked on h1 were also solved on h2. Each proof was checked on one machine only.

## A1 (runbook) — two-weight regression (parameter 36 with k ∈ {−1,2}; twelve symmetry-restricted instances; [AG39] says none)

| class | generator | h1 | s | proof MiB | drat / cake | h2 | s | proof MiB | drat / cake |
|---|---|---|---|---|---|---|---|---|---|
| neg | −v | UNSAT | 7.1 | 180 | VERIFIED / VERIFIED | UNSAT | 4.0 | 180 |  |
| homology | diag(−1,−1,1) | UNSAT | 7.3 | 178 | VERIFIED / VERIFIED | UNSAT | 4.2 | 178 |  |
| line2 | diag(−1,1,1) | UNSAT | 69.6 | 352 | VERIFIED / VERIFIED | UNSAT | 39.1 | 352 |  |
| baer | v ↦ v³ | UNSAT | 92.7 | 324 |  | UNSAT | 47.5 | 324 | VERIFIED / VERIFIED |
| trans | v ↦ v+e₁ | UNSAT | 93.0 | 186 |  | UNSAT | 43.6 | 186 | VERIFIED / VERIFIED |
| tv | v ↦ v+v₃e₁ | UNSAT | 93.2 | 130 |  | UNSAT | 43.6 | 130 | VERIFIED / VERIFIED |
| tvb2 | v ↦ v+v₃e₁+e₂ | UNSAT | 86.0 | 169 |  | UNSAT | 8.7 | 169 | VERIFIED / VERIFIED |
| tvb3 | v ↦ v+v₃e₁+e₃ | UNSAT | 3507.8 | 2447 |  | UNSAT | 1762.4 | 2447 | VERIFIED / VERIFIED |
| j3 | J₃v | UNSAT | 3447.2 | 274 |  | UNSAT | 1763.3 | 274 | VERIFIED / VERIFIED |
| ord5 | B ⊕ 1 | UNSAT | 3424.6 | 70 |  | UNSAT | 1763.4 | 70 | VERIFIED / VERIFIED |
| ord7 | ω¹⁰⁴v | UNSAT | 3424.5 | 96 |  | UNSAT | 1763.3 | 96 | VERIFIED / VERIFIED |
| ord13 | ω⁵⁶v | UNSAT | 3424.4 | 51 |  | UNSAT | 8.9 | 51 | VERIFIED / VERIFIED |

## A2 (runbook) — general case, one instance per conjugacy class (Theorem 5.5)

| class | generator | order | vars | clauses | SAT-solver status | s | proof MiB | drat-trim | cake_lpr | host |
|---|---|---|---|---|---|---|---|---|---|---|
| neg | −v | 2 | 1,014,543 | 15,917,899 | UNSAT | 307.7 | 144 | VERIFIED | VERIFIED | h1 |
| homology | diag(−1,−1,1) | 2 | 994,159 | 15,825,307 | UNSAT | 646.3 | 87 | VERIFIED | VERIFIED | h1 |
| line2 | diag(−1,1,1) | 2 | 1,014,127 | 16,039,371 | not decided |  |  |  |  |  |
| baer | v ↦ v³ | 2 | 1,000,310 | 15,892,929 | not decided |  |  |  |  |  |
| trans | v ↦ v+e₁ | 3 | 698,075 | 10,782,675 | not decided |  |  |  |  |  |
| tv | v ↦ v+v₃e₁ | 3 | 844,577 | 12,123,171 | not decided |  |  |  |  |  |
| tvb2 | v ↦ v+v₃e₁+e₂ | 3 | 815,795 | 11,824,821 | not decided |  |  |  |  |  |
| tvb3 | v ↦ v+v₃e₁+e₃ | 3 | 805,265 | 11,620,107 | not decided |  |  |  |  |  |
| j3 | J₃v | 3 | 796,553 | 11,569,131 | not decided |  |  |  |  |  |
| ord5 | B ⊕ 1 | 5 | 394,319 | 6,262,459 | not decided |  |  |  |  |  |
| ord7 | ω¹⁰⁴v | 7 | 417,923 | 5,567,523 | not decided |  |  |  |  |  |
| ord13 | ω⁵⁶v | 13 | 305,117 | 3,638,523 | not decided |  |  |  |  |  |

## The ten undecided runs (campaign 1)

The stopped records (14 of the 20 class/host pairs: seven instances on each machine — baer, j3, line2 and trans on both, tv, tvb2 and tvb3 on h1 only, ord5, ord7 and ord13 on h2 only — at the default seed 0; `verification/cnf_sha256.txt` also lists three small unseeded h2 proof files (tv, tvb2, tvb3: 45, 42, 43 MiB) which are not among these records and are not used) were written when the first campaign was stopped on 15 December 2026 at 11:38Z (06:38 EST), 20 hours and 27 minutes after they started and about 50 minutes before the 07:30 EST deadline the author had set; each log ends without an s-line, so the state is not decided. The proof sizes are those of the moment the runs were stopped. The `note` field of each stopped record reads "stopped at the 7:30 AM EST deadline"; the recorded `ts` is the true instant, 11:38Z, so the stop was early and that note overstates it. The timestamps were not altered.

| class | machine | hours | proof GiB |
|---|---|---|---|
| baer | h1 | 20.4 | 1.6 |
| baer | h2 | 20.4 | 3.3 |
| j3 | h1 | 20.4 | 1.5 |
| j3 | h2 | 20.4 | 3.2 |
| line2 | h1 | 20.4 | 1.9 |
| line2 | h2 | 20.4 | 4.4 |
| ord13 | h2 | 20.4 | 6.3 |
| ord5 | h2 | 20.4 | 7.6 |
| ord7 | h2 | 20.4 | 4.3 |
| trans | h1 | 20.4 | 3.7 |
| trans | h2 | 20.4 | 7.4 |
| tv | h1 | 20.4 | 3.1 |
| tvb2 | h1 | 20.4 | 1.9 |
| tvb3 | h1 | 20.4 | 1.7 |

## Campaign 2 — seeded restart of the ten undecided classes

The ten classes undecided after campaign 1 were relaunched with new seeds because kissat is deterministic: seed 11 on h1 and seed 13 on h2, ten instances on each machine. They ran from 15 December 2026 13:46Z to 22 December 2026 13:32Z (6 days 23 hours 46 minutes on h1, 44 minutes on h2), with no time limit, and were stopped by the author's decision. No s-line appeared in any of the twenty logs: 0 of 10 decided. The DRAT files listed below are partial search output, not certificates, and nothing is claimed about the ten classes. Stopped processes: h1 campaign.py pid 2210137, kissat pids 2210138–2210147; h2 campaign.py pid 26193, kissat pids 26194–26203; the local monitor was stopped too. Record: `verification/campaign2_stop.json`.

| class | h1 pid | h1 proof bytes | h1 proof GiB | h2 pid | h2 proof bytes | h2 proof GiB |
|---|---|---|---|---|---|---|
| baer | 2210139 | 7,610,564,608 | 7.1 | 26195 | 14,054,064,128 | 13.1 |
| j3 | 2210144 | 9,206,497,280 | 8.6 | 26200 | 15,852,371,968 | 14.8 |
| line2 | 2210138 | 10,734,272,512 | 10.0 | 26194 | 19,056,820,224 | 17.7 |
| ord13 | 2210147 | 17,939,038,208 | 16.7 | 26203 | 27,321,696,256 | 25.4 |
| ord5 | 2210145 | 19,659,751,424 | 18.3 | 26201 | 31,112,298,496 | 29.0 |
| ord7 | 2210146 | 11,280,580,608 | 10.5 | 26202 | 18,107,858,944 | 16.9 |
| trans | 2210140 | 18,084,790,272 | 16.8 | 26196 | 27,194,818,560 | 25.3 |
| tv | 2210141 | 15,976,103,936 | 14.9 | 26197 | 25,964,838,912 | 24.2 |
| tvb2 | 2210142 | 9,572,450,304 | 8.9 | 26198 | 16,464,740,352 | 15.3 |
| tvb3 | 2210143 | 9,090,105,344 | 8.5 | 26199 | 15,820,914,688 | 14.7 |

Totals: h1 129,154,154,496 bytes (120.3 GiB), h2 210,950,422,528 bytes (196.5 GiB). The class names are the runbook's: `homology` is diag(−1,−1,1), the half-turn (also excluded by Proposition 5.3), and `line2` is diag(−1,1,1); the `line2` instance is one of the ten undecided classes.

## The split of the tvb3 instance into nine cubes

The index of the orbit of the origin under v ↦ v + v₃e₁ + e₃ takes one of nine values; the nine instances with that value fixed exhaust the possibilities, so nine unsatisfiable cubes imply the instance itself is unsatisfiable.

| cube | answer | s | proof MiB |
|---|---|---|---|
| tvb3_k-1 |  | 6066.1 | 262 |
| tvb3_k-2 |  | 6072.2 | 260 |
| tvb3_k-3 |  | 6078.0 | 261 |
| tvb3_k0 |  | 6059.9 | 265 |
| tvb3_k1 |  | 6053.7 | 263 |
| tvb3_k2 |  | 6047.4 | 261 |
| tvb3_k3 |  | 6040.0 | 263 |
| tvb3_k4 |  | 6031.3 | 261 |
| tvb3_k5 |  | 6018.5 | 258 |

## C9 — the index model in CP-SAT (900 s cap; repeated runs of a group are listed as recorded)

```
neg x=36: 365 point orbits, 3731 line orbits, 455 plane orbits: INFEASIBLE (1s, 7280 branches, 0 conflicts)
homology x=36: 369 point orbits, 3731 line orbits, 419 plane orbits: INFEASIBLE (132s, 10302122 branches, 2801590 conflicts)
line2 x=36: 405 point orbits, 3771 line orbits, 455 plane orbits: UNKNOWN (900s, 138512 branches, 1655 conflicts)
tv x=36: 297 point orbits, 2565 line orbits, 333 plane orbits: UNKNOWN (900s, 6654286 branches, 17030 conflicts)
baer x=36: 378 point orbits, 3744 line orbits, 429 plane orbits: UNKNOWN (900s, 102568 branches, 1995 conflicts)
tvb2 x=36: 243 point orbits, 2511 line orbits, 279 plane orbits: UNKNOWN (900s, 4548093 branches, 19440 conflicts)
trans x=36: 243 point orbits, 2511 line orbits, 333 plane orbits: UNKNOWN (900s, 9185215 branches, 37327 conflicts)
tvb3 x=36: 243 point orbits, 2457 line orbits, 279 plane orbits: UNKNOWN (900s, 631703 branches, 2852 conflicts)
tv x=36: 297 point orbits, 2565 line orbits, 333 plane orbits: UNKNOWN (900s, 2180245 branches, 8444 conflicts)
j3 x=36: 249 point orbits, 2463 line orbits, 279 plane orbits: UNKNOWN (900s, 30140318 branches, 12517902 conflicts)
tvb2 x=36: 243 point orbits, 2511 line orbits, 279 plane orbits: UNKNOWN (900s, 3107914 branches, 13540 conflicts)
ord5 x=36: 153 point orbits, 1475 line orbits, 171 plane orbits: UNKNOWN (900s, 3951396 branches, 6536 conflicts)
tvb3 x=36: 243 point orbits, 2457 line orbits, 279 plane orbits: UNKNOWN (900s, 868783 branches, 3420 conflicts)
ord7 x=36: 105 point orbits, 1053 line orbits, 117 plane orbits: UNKNOWN (900s, 20753482 branches, 12508944 conflicts)
ord13 x=36: 57 point orbits, 567 line orbits, 63 plane orbits: INFEASIBLE (90s, 781525 branches, 3803 conflicts)
j3 x=36: 249 point orbits, 2463 line orbits, 279 plane orbits: UNKNOWN (900s, 272090 branches, 2239 conflicts)
ord5 x=36: 153 point orbits, 1475 line orbits, 171 plane orbits: UNKNOWN (900s, 23590374 branches, 14875372 conflicts)
ord7 x=36: 105 point orbits, 1053 line orbits, 117 plane orbits: UNKNOWN (900s, 10412710 branches, 26344 conflicts)
ord13 x=36: 57 point orbits, 567 line orbits, 63 plane orbits: INFEASIBLE (62s, 664163 branches, 3545 conflicts)
```

## C1 — controls

| instance | answer | s | vars | clauses |
|---|---|---|---|---|
| x40_negctl | UNSAT | 3.2 | 2,199,546 | 40,953,443 |
| x40_pos | SAT | 5.5 | 2,199,546 | 40,953,443 |
