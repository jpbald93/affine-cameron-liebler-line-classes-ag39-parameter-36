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
    """(mode, cls) pairs already decided: an UNSAT record in results.jsonl, or a proof on disk with an s-line"""
    out = set()
    for r in (load() if os.path.exists(f'{WORK}/results.jsonl') else []):
        if r.get('kind') == 'sat' and str(r.get('result', '')).startswith('s '):
            out.add((r['mode'], r['cls']))
    for mode in ('two', 'general'):
        for cls in CLASSES:
            lg = f'{WORK}/logs/sat_{mode}_{cls}.log'
            pf = proof_path(mode, cls, 'drat')
            if os.path.exists(lg) and os.path.exists(pf):
                if any(l.strip().startswith('s UNSATISFIABLE') for l in open(lg)):
                    out.add((mode, cls))
    return out


def sat(args):
    os.makedirs(f'{WORK}/proofs', exist_ok=True)
    os.makedirs(f'{WORK}/logs', exist_ok=True)
    skip = done_sat()
    todo = [c for c in args.classes if os.path.exists(cnf_path(args.mode, c)) and (args.mode, c) not in skip]
    if len(todo) < len(args.classes):
        print('missing CNFs:', sorted(set(args.classes) - set(todo)), flush=True)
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
    log(rec)


# ---------------------------------------------------------------- collect
def collect(args):
    """record sat results already on disk (the driver may have been killed while kissat kept running)"""
    have = {(r['mode'], r['cls']) for r in load() if r['kind'] == 'sat'} if os.path.exists(f'{WORK}/results.jsonl') else set()
    for cls in args.classes:
        if (args.mode, cls) in have:
            continue
        cnf, drat = cnf_path(args.mode, cls), proof_path(args.mode, cls, 'drat')
        lg = f'{WORK}/logs/sat_{args.mode}_{cls}.log'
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
        rec = dict(kind='sat', mode=args.mode, cls=cls, rc=0, result=st, solve_s=t, collected=True,
                   cnf_sha256=sha256(cnf), cnf_bytes=os.path.getsize(cnf), log=os.path.basename(lg))
        if st == 's UNSATISFIABLE':
            rec['proof_bytes'] = os.path.getsize(drat)
            rec['proof_sha256'] = sha256(drat)
        log(rec)


# ---------------------------------------------------------------- check
def check(args):
    for cls in args.classes:
        cnf = cnf_path(args.mode, cls)
        drat = proof_path(args.mode, cls, 'drat', args.seed)
        lrat = proof_path(args.mode, cls, 'lrat', args.seed)
        if not (os.path.exists(cnf) and os.path.exists(drat)):
            print(f'{cls}: no cnf/drat', flush=True)
            continue
        t1 = time.time()
        d = subprocess.run([DRAT, cnf, drat, '-L', lrat, '-t', str(args.drat_timeout)],
                           capture_output=True, text=True)
        dver = [l.strip() for l in d.stdout.splitlines() if l.strip().startswith('s ')]
        rec = dict(kind='check', mode=args.mode, cls=cls, drat_s=round(time.time() - t1, 1),
                   drat_out=dver[-3:], drat_verified=any('VERIFIED' in l for l in dver),
                   heap=args.heap, seed=args.seed)
        if os.path.exists(lrat):
            rec['lrat_bytes'] = os.path.getsize(lrat)
            rec['lrat_sha256'] = sha256(lrat)
            t2 = time.time()
            c = subprocess.run([CAKE, f'--CML_HEAP_SIZE={args.heap}'] + [cnf, lrat], capture_output=True, text=True)
            out = (c.stdout + c.stderr).strip().splitlines()[-4:]
            rec['cake_out'] = out
            rec['cake_s'] = round(time.time() - t2, 1)
            rec['cake'] = any('VERIFIED' in l or 'verified' in l for l in out)
        else:
            rec['cake'] = False
            rec['cake_out'] = ['no lrat produced']
        log(rec)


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
    k0 = min(kk for kk, vv in y.items() if vv == 1)
    flip = {k: v for k, v in y.items()}
    flip[k0] = 0                      # the one-line change: that line is forced OUT of the class
    for tag, units in (('pos', {'y': y}), ('negctl', {'y': flip})):
        fn = f'{WORK}/cnf/control_x40_{tag}.cnf'
        cnf, meta = A.build(x=40, flags='vertical', c3=True, restrict=None, units=units, extra=None, group=None)
        A.write(cnf, fn, f'control x=40 {tag}')
        t0 = time.time()
        p = subprocess.run([KISSAT, '-q', '--unsat', fn, f'{WORK}/proofs/control_x40_{tag}.drat'],
                           capture_output=True, text=True)
        st = next((l.strip() for l in p.stdout.splitlines() if l.strip().startswith('s ')), '')
        log(dict(kind='control', mode='general', cls=f'x40_{tag}', x=40, result=st,
                 secs=round(time.time() - t0, 1), cnf_sha256=sha256(fn), var=meta['nv'], clause=cnf.n))


# ---------------------------------------------------------------- summary
def load():
    recs = []
    for line in open(f'{WORK}/results.jsonl'):
        line = line.strip()
        if line:
            recs.append(json.loads(line))
    return recs


def summary(args):
    recs = load()
    by = {}
    for r in recs:
        by.setdefault((r.get('mode'), r.get('cls')), {}).setdefault(r['kind'], []).append(r)
    rows = []
    cls_all = [c for c in CLASSES if any(k[1] == c for k in by)] + \
              sorted({k[1] for k in by if k[1] and k[1] not in CLASSES})
    for cls in cls_all:
        for mode in ('two', 'general'):
            d = by.get((mode, cls))
            if not d:
                continue
            g = (d.get('gen') or [{}])[-1]
            s = (d.get('sat') or [{}])[-1]
            c = (d.get('check') or [{}])[-1]
            cp = (d.get('cpsat') or [{}])[-1]
            mp = (d.get('mip') or [{}])[-1]
            rows.append(dict(cls=cls, mode=mode, var=g.get('var'), clause=g.get('clause'), cnf_sha=g.get('sha256'),
                             sat=s.get('result'), sat_s=s.get('solve_s'), proof=s.get('proof_sha256'),
                             drat=c.get('drat_verified'), cake=c.get('cake'), lrat_sha=c.get('lrat_sha256'),
                             cpsat=' '.join(cp.get('out') or []), mip=' '.join(mp.get('out') or []),
                             host=s.get('host')))
    cols = ['cls', 'mode', 'var', 'clause', 'sat', 'sat_s', 'drat', 'cake', 'host', 'cnf_sha', 'proof', 'lrat_sha',
            'cpsat', 'mip']
    with open(f'{WORK}/summary.csv', 'w') as f:
        f.write(','.join(cols) + '\n')
        for r in rows:
            f.write(','.join('' if r.get(c) is None else str(r.get(c)).replace(',', ';') for c in cols) + '\n')
    with open(f'{WORK}/summary.md', 'w') as f:
        f.write('# acl36 summary\n\n| class | mode | vars | clauses | SAT answer | s | drat-trim | cake_lpr | host | CP-SAT |\n')
        f.write('|---|---|---|---|---|---|---|---|---|---|\n')
        for r in rows:
            f.write(f"| {r['cls']} | {r['mode']} | {r['var']} | {r['clause']} | {r['sat']} | {r['sat_s']} | "
                    f"{r['drat']} | {r['cake']} | {r['host']} | {r['cpsat']} |\n")
    print(open(f'{WORK}/summary.md').read())


# ---------------------------------------------------------------- audit
def audit(args):
    """independent re-check of each recorded UNSAT class: CNF hash, then cake_lpr on the recorded LRAT."""
    recs = load()
    ok = True
    seen = set()
    for r in recs:
        if r['kind'] != 'check' or not r.get('cake'):
            continue
        key = (r['mode'], r['cls'])
        if key in seen:
            continue
        seen.add(key)
        cnf = cnf_path(r['mode'], r['cls'])
        h = sha256(cnf)
        reg = [x for x in recs if x['kind'] == 'sat' and (x['mode'], x['cls']) == key][-1]
        same = (h == reg['cnf_sha256'])
        c = subprocess.run([CAKE, '--CML_HEAP_SIZE=8000', cnf, proof_path(r['mode'], r['cls'], 'lrat')],
                           capture_output=True, text=True)
        out = (c.stdout + c.stderr)
        ver = 'VERIFIED' in out
        print(f'{r["mode"]:8s} {r["cls"]:9s} cnf {h[:16]} match {same}  cake_lpr {ver}', flush=True)
        ok &= same and ver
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
