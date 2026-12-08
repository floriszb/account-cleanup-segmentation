"""Helpers for the overnight direct write: payload per batch, verify a read-back file, log results."""
import csv, json, sys
P = json.load(open('phase3/direct/plan.json'))
def recs(step, lo, hi, typ='Account'):
    ids = sorted(P[step])[lo:hi]
    out = []
    for i in ids:
        d = {"attributes": {"type": typ}, "id": i}
        for k, v in P[step][i].items():
            if k.startswith('_'): continue
            d[k] = float(v) if k == 'AnnualRevenue' and isinstance(v, str) else v
        out.append(d)
    return out
def verify(step, lo, hi, path):
    got = {r['Id']: r for r in json.load(open(path))['records']}
    bad = []
    for d in recs(step, lo, hi):
        g = got.get(d['id'])
        if not g: bad.append((d['id'], 'missing')); continue
        for k, v in d.items():
            if k in ('attributes', 'id'): continue
            gv = g.get(k)
            ok = (abs(float(gv) - v) < 1) if k == 'AnnualRevenue' and gv is not None else gv == v
            if not ok: bad.append((d['id'], k, v, gv))
    return bad
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'payload':
        print(json.dumps({"allOrNone": False, "records": recs(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), *(sys.argv[5:6]))}, separators=(',', ':')))
    elif cmd == 'ids':
        print(",".join(f"'{d['id']}'" for d in recs(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))))
    elif cmd == 'verify':
        b = verify(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]); print(len(b), 'mismatches'); print(b[:20])
