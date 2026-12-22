#!/usr/bin/env python3
"""Campaign driver for the AG(3,9) parameter-36 paper (encodings E1/E2 of the step-3 package).

Subcommands (all append to $WORK/results.jsonl, one JSON record per run):

  gen      --mode two|general [--classes ...]        build the CNF per class (E1 under the class's group)
  sat      --mode ... [--classes ...] --jobs N --timeout S
                                                     kissat on each CNF, keep the DRAT proof, record hashes
  check    --mode ... [--classes ...]                drat-trim (DRAT -> LRAT) then cake_lpr on each UNSAT class
  cpsat    --mode ... [--classes ...] --secs S --workers W
                                                     E2 (index model, CP-SAT) under the class's group
  mip      --mode ... [--classes ...] --secs S       E2 in HiGHS (when highspy is installed)
  controls                                           positive control (x = 40 class from x40_full.json) and its
                                                     one-line-removed negative control, in general mode
  summary                                            $WORK/summary.md and summary.csv
  audit                                              re-check every recorded UNSAT class from its CNF and LRAT

Environment: WORK (default ~/acl36/work), SAT_SOLVER, DRAT_TRIM, CAKE_LPR, HOSTTAG.
"""
import os
import sys
import json
import time
import gzip
import socket
import hashlib
import argparse
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get('WORK') or os.path.expanduser('~/acl36/work')
KISSAT = os.environ.get('SAT_SOLVER') or os.path.expanduser('~/ag39/tools/kissat/build/kissat')
DRAT = os.environ.get('DRAT_TRIM') or os.path.expanduser('~/ag39/tools/drat-trim/drat-trim')
CAKE = os.environ.get('CAKE_LPR') or os.path.expanduser('~/cake_lpr/cake_lpr')
HOST = os.environ.get('HOSTTAG') or socket.gethostname().split('.')[0]
CLASSES = ['neg', 'homology', 'line2', 'baer', 'trans', 'tv', 'tvb2', 'tvb3', 'j3', 'ord5', 'ord7', 'ord13']
# the runbook's two machines, by the order in which their classes appear in Table 1
M1 = ['neg', 'homology', 'line2', 'baer', 'trans', 'tv', 'tvb2', 'tvb3', 'j3']
M2 = ['ord5', 'ord7', 'ord13']

sys.path.insert(0, HERE)


def now():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def sha256(path, limit=None):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def log(rec):
    os.makedirs(WORK, exist_ok=True)
    rec.setdefault('ts', now())
    rec.setdefault('host', HOST)
    with open(f'{WORK}/results.jsonl', 'a') as f:
        f.write(json.dumps(rec, sort_keys=True) + '\n')
    print(json.dumps(rec, sort_keys=True), flush=True)


def cnf_path(mode, cls):
    return f'{WORK}/cnf/{mode}_{cls}.cnf'


def tag(seed):
    """'' for the default seed (the paths of the first campaign), '_sN' otherwise"""
    return '' if not seed else f'_s{int(seed)}'


def proof_path(mode, cls, ext, seed=0):
    return f'{WORK}/proofs/{mode}_{cls}{tag(seed)}.{ext}'


# ---------------------------------------------------------------- gen
def gen(args):
    import acl_cnf as A
    import sym12
    import sym
    os.environ['LSUM'] = '1'
    os.makedirs(f'{WORK}/cnf', exist_ok=True)
    for cls in args.classes:
        fn = cnf_path(args.mode, cls)
        if os.path.exists(fn) and not args.force:
            print(f'{cls}: exists, {os.path.getsize(fn)} bytes', flush=True)
        else:
            perm = sym12.point_map(cls)
            lp, sp = sym.induced(perm)
            t0 = time.time()
            cnf, meta = A.build(x=args.x, flags='vertical', c3=True,
                                restrict=('two' if args.mode == 'two' else None),
                                units=None, extra=None, group=(perm, lp, sp))
            # the comment line records the instance; it is part of the hashed bytes
            A.write(cnf, fn, f'acl36 {args.mode} {cls} x={args.x} flags=vertical lsum=1 sym={cls}')
            dt = time.time() - t0
        h = sha256(fn)
        hdr = open(fn, 'rb').read(200).split(b'\n')
        nv = nc = 0
        for line in hdr:
            if line.startswith(b'p cnf'):
                _, _, nv, nc = line.split()
                nv, nc = int(nv), int(nc)
                break
        log(dict(kind='gen', mode=args.mode, cls=cls, cnf=os.path.basename(fn), bytes=os.path.getsize(fn),
                 var=nv, clause=nc, sha256=h))


# ---------------------------------------------------------------- sat
def done_sat():
    """(mode, cls, seed) triples already decided UNSAT (a sat record, or a proof with an `s UNSATISFIABLE` log)"""
    out = set()
    if os.path.exists(f'{WORK}/results.jsonl'):
        for r in load():
            if r.get('kind') == 'sat' and str(r.get('result', '')) == 's UNSATISFIABLE':
                out.add((r['mode'], r['cls'], r.get('seed') or 0))
    for mode in ('two', 'general'):
        for cls in CLASSES:
            for seed in (0,):
                lg = f'{WORK}/logs/sat_{mode}_{cls}{tag(seed)}.log'
                pf = proof_path(mode, cls, 'drat', seed)
                if os.path.exists(lg) and os.path.exists(pf):
                    if any(l.strip() == 's UNSATISFIABLE' for l in open(lg)):
                        out.add((mode, cls, seed))
    return out


def sat(args):
    os.makedirs(f'{WORK}/proofs', exist_ok=True)
    os.makedirs(f'{WORK}/logs', exist_ok=True)
    skip = done_sat()
    missing = [c for c in args.classes if not os.path.exists(cnf_path(args.mode, c))]
    if missing:
        print('missing CNFs:', missing, flush=True)
        return 1
    todo = [c for c in args.classes if (args.mode, c, args.seed or 0) not in skip]
    running = []
    for cls in todo:
        cnf = cnf_path(args.mode, cls)
        drat = proof_path(args.mode, cls, 'drat', args.seed)
        out = f'{WORK}/logs/sat_{args.mode}_{cls}{tag(args.seed)}.log'
        cmd = [KISSAT, '-q', '--unsat'] + ([f'--seed={args.seed}'] if args.seed else []) + [cnf, drat]
        if args.timeout:
            cmd = ['timeout', str(int(args.timeout))] + cmd
        t0 = time.time()
        f = open(out, 'w')
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT)
        running.append((cls, p, f, t0, cnf, drat))
        print(f'started {cls} seed {args.seed} pid {p.pid}', flush=True)
        if args.jobs and len(running) >= args.jobs:
            _reap(running.pop(0), args)
    for item in running:
        _reap(item, args)
    return 0


def _reap(item, args):
    cls, p, f, t0, cnf, drat = item
    rc = p.wait()
    f.close()
    dt = time.time() - t0
    lines = open(f.name).read().splitlines()
    st = next((l.strip() for l in lines if l.strip().startswith('s ')), '')
    rec = dict(kind='sat', mode=args.mode, cls=cls, rc=rc, result=st or '(no s-line)', solve_s=round(dt, 1),
               cnf_sha256=sha256(cnf), cnf_bytes=os.path.getsize(cnf), log=os.path.basename(f.name),
               seed=args.seed)
    if st == 's UNSATISFIABLE' and os.path.exists(drat):
        rec['proof_bytes'] = os.path.getsize(drat)
        rec['proof_sha256'] = sha256(drat)
        lrat = proof_path(args.mode, cls, 'lrat', args.seed)
        if os.path.exists(lrat):
            rec['lrat_sha256'] = sha256(lrat)
    log(rec)


# ---------------------------------------------------------------- collect
def collect(args):
    """record sat results already on disk (the driver may have been killed while kissat kept running)"""
    have = {(r['mode'], r['cls'], r.get('seed') or 0) for r in load() if r['kind'] == 'sat'} \
        if os.path.exists(f'{WORK}/results.jsonl') else set()
    for cls in args.classes:
        if (args.mode, cls, args.seed or 0) in have:
            continue
        cnf = cnf_path(args.mode, cls)
        drat = proof_path(args.mode, cls, 'drat', args.seed)
        lg = f'{WORK}/logs/sat_{args.mode}_{cls}{tag(args.seed)}.log'
        if not (os.path.exists(cnf) and os.path.exists(drat) and os.path.exists(lg)):
            continue
        lines = open(lg).read().splitlines()
        st = next((l.strip() for l in lines if l.strip().startswith('s ')), '')
        if not st:
            continue
        t = None
        for l in lines:
            if 'total real time since initialization' in l:
                t = float(l.split(':')[1].split()[0])
        if t is None:
            t = round(os.path.getmtime(lg) - os.path.getmtime(cnf), 1)
        rec = dict(kind='sat', mode=args.mode, cls=cls, rc=None, rc_note='not recoverable from log',
                   result=st, solve_s=t, collected=True,
                   seed=args.seed, cnf_sha256=sha256(cnf), cnf_bytes=os.path.getsize(cnf),
                   log=os.path.basename(lg))
        if st == 's UNSATISFIABLE':
            rec['proof_bytes'] = os.path.getsize(drat)
            rec['proof_sha256'] = sha256(drat)
            lrat = proof_path(args.mode, cls, 'lrat', args.seed)
            if os.path.exists(lrat):
                rec['lrat_sha256'] = sha256(lrat)
        log(rec)


# ---------------------------------------------------------------- check
def _sat_record(mode, cls, seed):
    recs = load() if os.path.exists(f'{WORK}/results.jsonl') else []
    rs = [r for r in recs if r.get('kind') == 'sat' and r.get('mode') == mode and r.get('cls') == cls
          and (r.get('seed') or 0) == (seed or 0)]
    return rs[-1] if rs else {}


def check(args):
    """drat-trim (DRAT -> a fresh LRAT), then cake_lpr on that LRAT, with exact acceptance tests.

    A check passes only on the exact success line of each checker (`s VERIFIED`; `s VERIFIED UNSAT`) with
    exit status 0, on an LRAT written by this drat-trim run, with the SHA-256 of the CNF, DRAT and LRAT
    equal to the recorded sat values (and to any earlier check of the same key), and with a complete
    record (`ok`). The command exits non-zero if any class fails."""
    bad = 0
    for cls in args.classes:
        cnf = cnf_path(args.mode, cls)
        drat = proof_path(args.mode, cls, 'drat', args.seed)
        lrat = proof_path(args.mode, cls, 'lrat', args.seed)
        if not (os.path.exists(cnf) and os.path.exists(drat)):
            print(f'{cls}: no cnf/drat', flush=True)
            bad += 1
            continue
        sat = _sat_record(args.mode, cls, args.seed)
        sat_unsat = (str(sat.get('result', '')) == 's UNSATISFIABLE')
        cnf_h, drat_h = sha256(cnf), sha256(drat)
        if os.path.exists(lrat):
            os.remove(lrat)                      # only an LRAT written by this run is acceptable
        t1 = time.time()
        d = subprocess.run([DRAT, cnf, drat, '-L', lrat, '-t', str(args.drat_timeout)],
                           capture_output=True, text=True)
        drat_lines = [l.strip() for l in d.stdout.splitlines() if l.strip().startswith('s ')]
        drat_ok = (d.returncode == 0 and _exact_line(d.stdout, 's VERIFIED')
                   and os.path.exists(lrat) and os.path.getsize(lrat) > 0)
        rec = dict(kind='check', mode=args.mode, cls=cls, seed=args.seed,
                   drat_s=round(time.time() - t1, 1), drat_rc=d.returncode,
                   drat_out=drat_lines[-3:], drat_verified=drat_ok,
                   cnf_sha256=cnf_h, drat_sha256=drat_h,
                   sat_unsat=sat_unsat,
                   cnf_match=(sat_unsat and cnf_h == sat.get('cnf_sha256')),
                   drat_match=(sat_unsat and drat_h == sat.get('proof_sha256')), heap=args.heap)
        if drat_ok:
            rec['lrat_bytes'] = os.path.getsize(lrat)
            rec['lrat_sha256'] = sha256(lrat)
            t2 = time.time()
            c = subprocess.run([CAKE, f'--CML_HEAP_SIZE={args.heap}', cnf, lrat], capture_output=True, text=True)
            out = (c.stdout + c.stderr).strip().splitlines()[-4:]
            rec['cake_out'] = out
            rec['cake_rc'] = c.returncode
            rec['cake_s'] = round(time.time() - t2, 1)
            rec['cake'] = (c.returncode == 0 and _exact_line(c.stdout + '\n' + c.stderr, 's VERIFIED UNSAT'))
        else:
            if os.path.exists(lrat):
                os.remove(lrat)                  # never leave a partial or stale LRAT behind
            rec['cake'] = False
            rec['cake_rc'] = None
            rec['cake_out'] = ['drat-trim did not verify; cake_lpr not run']
        lrat_ok = bool(rec.get('lrat_sha256') and rec.get('lrat_bytes', 0) > 0)
        rec['lrat_ok'] = lrat_ok
        if lrat_ok and sat and sat.get('lrat_sha256') != rec.get('lrat_sha256'):
            upd = dict(sat)
            upd['lrat_sha256'] = rec['lrat_sha256']
            upd['lrat_updated_by_check'] = True
            log(upd)
        rec['lrat_match_sat'] = bool(lrat_ok and sat.get('lrat_sha256') == rec.get('lrat_sha256'))
        prev = []
        if os.path.exists(f'{WORK}/results.jsonl'):
            prev = [x for x in load() if x.get('kind') == 'check' and x.get('mode') == args.mode
                    and x.get('cls') == cls and (x.get('seed') or 0) == (args.seed or 0)
                    and x.get('lrat_sha256')]
        rec['lrat_match_previous'] = lrat_ok and all(x['lrat_sha256'] == rec['lrat_sha256'] for x in prev)
        rec['ok'] = bool(sat_unsat and drat_ok and rec['cake'] and rec['cnf_match'] and rec['drat_match']
                         and lrat_ok and rec['lrat_match_sat'] and rec['lrat_match_previous'])
        bad += (not rec['ok'])
        log(rec)
    return 1 if bad else 0


# ---------------------------------------------------------------- cpsat / mip
def cpsat(args):
    for cls in args.classes:
        env = dict(os.environ, WORKERS=str(args.workers))
        t0 = time.time()
        p = subprocess.run([sys.executable, 'orbit_ip.py', cls, str(args.x), str(args.secs)],
                           cwd=HERE, capture_output=True, text=True, env=env)
        out = (p.stdout + p.stderr).strip().splitlines()
        log(dict(kind='cpsat', mode=args.mode, cls=cls, x=args.x, secs=args.secs, out=out[-3:],
                 wall=round(time.time() - t0, 1)))


def mip(args):
    for cls in args.classes:
        t0 = time.time()
        p = subprocess.run([sys.executable, 'orbit_mip.py', cls, str(args.x), str(args.secs)],
                           cwd=HERE, capture_output=True, text=True)
        out = (p.stdout + p.stderr).strip().splitlines()
        log(dict(kind='mip', mode=args.mode, cls=cls, x=args.x, secs=args.secs, out=out[-3:],
                 wall=round(time.time() - t0, 1)))


# ---------------------------------------------------------------- controls
def controls(args):
    """positive: the known x = 40 class (x40_full.json); negative: one of its lines removed."""
    import acl_cnf as A
    os.environ['LSUM'] = '1'
    base = json.load(gzip.open(os.path.join(HERE, '..', 'cubes', 'x40_full.json.gz')))
    y = base['y']
    assert sum(y.values()) == 91 * 40, sum(y.values())
    os.makedirs(f'{WORK}/cnf', exist_ok=True)
    os.makedirs(f'{WORK}/proofs', exist_ok=True)
    k0 = min(kk for kk, vv in y.items() if vv == 1)
    flip = {k: v for k, v in y.items()}
    flip[k0] = 0                      # the one-line change: that line is forced OUT of the class
    bad = 0
    for tag, units, want, want_rc in (('pos', {'y': y}, 's SATISFIABLE', 10),
                                       ('negctl', {'y': flip}, 's UNSATISFIABLE', 20)):
        fn = f'{WORK}/cnf/control_x40_{tag}.cnf'
        drat = f'{WORK}/proofs/control_x40_{tag}.drat'
        cnf, meta = A.build(x=40, flags='vertical', c3=True, restrict=None, units=units, extra=None, group=None)
        A.write(cnf, fn, f'control x=40 {tag}')
        t0 = time.time()
        p = subprocess.run([KISSAT, '-q', '--unsat', fn, drat], capture_output=True, text=True)
        st = next((l.strip() for l in p.stdout.splitlines() if l.strip().startswith('s ')), '')
        ok = (st == want and p.returncode == want_rc)
        bad += (not ok)
        log(dict(kind='control', mode='general', cls=f'x40_{tag}', x=40, result=st, rc=p.returncode,
                 ok=ok, secs=round(time.time() - t0, 1), cnf_sha256=sha256(fn), var=meta['nv'],
                 clause=cnf.n))
    return 1 if bad else 0


# ---------------------------------------------------------------- summary
def load(path=None):
    recs = []
    for line in open(path or f'{WORK}/results.jsonl'):
        line = line.strip()
        if line:
            recs.append(json.loads(line))
    return recs


def _exact_line(text, want):
    return any(l.strip() == want for l in text.splitlines())


def summary(args):
    recs = load()
    by = {}
    for r in recs:
        by.setdefault((r.get('mode'), r.get('cls'), r.get('seed') or 0), {}).setdefault(r['kind'], []).append(r)
    rows = []
    cls_all = [c for c in CLASSES if any(k[1] == c for k in by)] + \
              sorted({k[1] for k in by if k[1] and k[1] not in CLASSES})
    for cls in cls_all:
        for mode in ('two', 'general'):
            seeds = sorted({k[2] for k in by if k[0] == mode and k[1] == cls})
            for seed in seeds:
                d = by.get((mode, cls, seed))
                g = (d.get('gen') or [{}])[-1]
                s = (d.get('sat') or [{}])[-1]
                c = (d.get('check') or [{}])[-1]
                cp = (d.get('cpsat') or [{}])[-1]
                mp = (d.get('mip') or [{}])[-1]
                cc_ok = c.get('ok') if c else None
                rows.append(dict(cls=cls, mode=mode, seed=seed, var=g.get('var'), clause=g.get('clause'),
                                 cnf_sha=g.get('sha256'), sat=s.get('result'), sat_s=s.get('solve_s'),
                                 proof=s.get('proof_sha256'), check_ok=cc_ok,
                                 drat=c.get('drat_verified'), cake=c.get('cake'), lrat_sha=c.get('lrat_sha256'),
                                 cpsat=' '.join(cp.get('out') or []), mip=' '.join(mp.get('out') or []),
                                 host=s.get('host')))
    cols = ['cls', 'mode', 'seed', 'var', 'clause', 'sat', 'sat_s', 'check_ok', 'drat', 'cake', 'host',
            'cnf_sha', 'proof', 'lrat_sha', 'cpsat', 'mip']
    with open(f'{WORK}/summary.csv', 'w') as f:
        f.write(','.join(cols) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(c) is None else str(r.get(c)).replace(',', ';') for c in cols) + '\n')
    with open(f'{WORK}/summary.md', 'w') as f:
        f.write('# acl36 summary\n\n| class | mode | seed | vars | clauses | SAT answer | s | check ok | drat-trim | cake_lpr | host | CP-SAT |\n')
        f.write('|---|---|---|---|---|---|---|---|---|---|---|---|\n')
        for r in rows:
            f.write(f"| {r['cls']} | {r['mode']} | {r['seed']} | {r['var']} | {r['clause']} | {r['sat']} | "
                    f"{r['sat_s']} | {r['check_ok']} | {r['drat']} | {r['cake']} | {r['host']} | {r['cpsat']} |\n")
    print(open(f'{WORK}/summary.md').read())


# ---------------------------------------------------------------- audit
EXPECTED_TWO = list(CLASSES)
EXPECTED_GENERAL = ['neg', 'homology']


def expected_check_keys():
    """the advertised check set: twelve two-weight classes (C2) and two general classes (C3), seed 0"""
    return {('two', c, 0) for c in EXPECTED_TWO} | {('general', c, 0) for c in EXPECTED_GENERAL}


def _h64(s):
    return isinstance(s, str) and len(s) == 64 and all(c in '0123456789abcdef' for c in s)


def audit(args):
    """Re-check the complete expected set of UNSAT instances recorded in the results file(s).

    Expected keys are the advertised check set (twelve `two` classes and `general` neg, homology at seed 0)
    together with every `sat` record with result s UNSATISFIABLE. Every key must have a `sat` record with
    the UNSAT result, CNF and DRAT hashes and an LRAT hash, and a `check` record with exact success lines,
    `drat_rc == cake_rc == 0`, `ok is True`, `lrat_ok is True`, `lrat_match_sat is True`,
    `lrat_match_previous is True`, and the same CNF, DRAT and LRAT SHA-256 values as the sat record.
    Where the CNF, DRAT and LRAT files are present, each current hash is compared and cake_lpr is run
    again (exit status 0, exact line `s VERIFIED UNSAT`). An empty or incomplete expected set fails the
    audit. `--records` takes one or more result files separated by ':'."""
    paths = args.records.split(':') if args.records else [f'{WORK}/results.jsonl']
    recs = []
    for pth in paths:
        recs += load(pth)
    sats = {}
    for r in recs:
        if r.get('kind') == 'sat' and str(r.get('result', '')) == 's UNSATISFIABLE':
            key = (r['mode'], r['cls'], r.get('seed') or 0)
            sats.setdefault(key, []).append(r)
    checks = {}
    for r in recs:
        if r.get('kind') == 'check':
            key = (r['mode'], r['cls'], r.get('seed') or 0)
            checks.setdefault(key, []).append(r)
    expected = set(expected_check_keys()) | set(sats)
    ok = bool(expected)
    if not expected:
        print('empty expected set: FAIL', flush=True)
    have_files = 0
    passed = 0
    for key in sorted(expected):
        srecs = sats.get(key, [])
        sat = srecs[-1] if srecs else None
        good = []
        if sat is not None and _h64(sat.get('cnf_sha256')) and _h64(sat.get('proof_sha256')) \
                and _h64(sat.get('lrat_sha256')):
            for r in checks.get(key, []):
                if not (r.get('drat_verified') is True and r.get('cake') is True):
                    continue
                if r.get('drat_rc') != 0 or r.get('cake_rc') != 0:
                    continue
                if not (r.get('ok') is True and r.get('lrat_ok') is True
                        and r.get('lrat_match_sat') is True and r.get('lrat_match_previous') is True):
                    continue
                if not _exact_line('\n'.join(r.get('drat_out') or []), 's VERIFIED'):
                    continue
                if not _exact_line('\n'.join(r.get('cake_out') or []), 's VERIFIED UNSAT'):
                    continue
                if not (r.get('cnf_match') is True and r.get('drat_match') is True):
                    continue
                if not (_h64(r.get('cnf_sha256')) and _h64(r.get('drat_sha256'))
                        and _h64(r.get('lrat_sha256'))):
                    continue
                if sat.get('cnf_sha256') != r.get('cnf_sha256') \
                        or sat.get('proof_sha256') != r.get('drat_sha256') \
                        or sat.get('lrat_sha256') != r.get('lrat_sha256'):
                    continue
                good.append(r)
        if not good:
            print(f'{key}: no passing check record (or missing sat record/hashes)', flush=True)
            ok = False
            continue
        passed += 1
        r = good[-1]
        cnf = cnf_path(r['mode'], r['cls'])
        drat = proof_path(r['mode'], r['cls'], 'drat', r.get('seed') or 0)
        lrat = proof_path(r['mode'], r['cls'], 'lrat', r.get('seed') or 0)
        cnf_same = lrat_same = drat_same = None
        if os.path.exists(cnf):
            have_files += 1
            cnf_same = (sha256(cnf) == sat.get('cnf_sha256') == r.get('cnf_sha256'))
            ok &= bool(cnf_same)
        if os.path.exists(drat):
            drat_same = (sha256(drat) == sat.get('proof_sha256') == r.get('drat_sha256'))
            ok &= bool(drat_same)
        ver = None
        if os.path.exists(lrat):
            lrat_same = (sha256(lrat) == sat.get('lrat_sha256') == r.get('lrat_sha256'))
            ok &= bool(lrat_same)
            if os.path.exists(cnf):
                heap = r.get('heap') or 8000
                c = subprocess.run([CAKE, f'--CML_HEAP_SIZE={heap}', cnf, lrat],
                                   capture_output=True, text=True)
                ver = (c.returncode == 0 and _exact_line(c.stdout + '\n' + c.stderr, 's VERIFIED UNSAT'))
                ok &= bool(ver)
        print(f'{r["mode"]:8s} {r["cls"]:9s} seed {key[2]:2d} recorded ok; local hashes: '
              f'cnf {cnf_same} drat {drat_same} lrat {lrat_same} cake_lpr {ver}', flush=True)
    print('expected', len(expected), 'passed', passed, 'files hashed', have_files)
    print('audit', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['gen', 'sat', 'collect', 'check', 'cpsat', 'mip', 'controls', 'summary', 'audit'])
    ap.add_argument('--mode', default='general', choices=['two', 'general'])
    ap.add_argument('--classes', default='')
    ap.add_argument('--x', type=int, default=36)
    ap.add_argument('--jobs', type=int, default=1)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--timeout', type=int, default=0)
    ap.add_argument('--secs', type=float, default=600)
    ap.add_argument('--drat-timeout', type=int, default=2000000)
    ap.add_argument('--records', default='', help='for audit: result file(s), separated by \':\'')
    ap.add_argument('--heap', type=int, default=8000, help='cake_lpr --CML_HEAP_SIZE, MiB')
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--seed', type=int, default=0,
                    help='kissat --seed; 0 is the default of the first campaign, non-zero also suffixes '
                         'the proof and log names (proofs/<mode>_<cls>_sN.drat)')
    args = ap.parse_args()
    args.classes = [c for c in args.classes.split(',') if c] or CLASSES
    sys.exit(getattr(sys.modules[__name__], args.cmd)(args) or 0)


if __name__ == '__main__':
    main()
