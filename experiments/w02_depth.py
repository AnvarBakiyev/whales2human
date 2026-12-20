"""Pressure, companions and dive depth (plan: w02-depth-plan.md)."""
import argparse
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_calltype as ct  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402
import w02_switch as wsw  # noqa: E402


def kind_span(c):
    g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
    return ct.kind([x / s for x in g]), math.log(s)


def perm_p(obs, null):
    return (1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (1 + len(null))


def within_slope(rows, x, y, min_n=5, min_range=50):
    by = {}
    for r in rows: by.setdefault(r["tag"], []).append(r)
    sl = []
    for v in by.values():
        xs = [r[x] for r in v]; ys = [r[y] for r in v]
        if len(v) < min_n or max(xs) - min(xs) < min_range: continue
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        sxx = sum((a - mx) ** 2 for a in xs)
        sl.append(100 * sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sxx)
    return (sum(sl) / len(sl) if sl else float("nan")), len(sl)


def shuffle_within(rows, key, rnd):
    by = {}
    for i, r in enumerate(rows): by.setdefault(r["tag"], []).append(i)
    out = [dict(r) for r in rows]
    for idx in by.values():
        vals = [rows[i][key] for i in idx]; rnd.shuffle(vals)
        for i, v in zip(idx, vals): out[i][key] = v
    return out


def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v)
    for k, i in enumerate(o): r[i] = k
    return r


def demeaned_spearman(rows, x, y, z=None):
    by = {}
    for r in rows: by.setdefault(r["tag"], []).append(r)
    X, Y, Z = [], [], []
    for v in by.values():
        if len(v) < 2: continue
        for key, out in ((x, X), (y, Y)) + (((z, Z),) if z else ()):
            rk = rank([r[key] for r in v]); m = sum(rk) / len(rk); out.extend(a - m for a in rk)
    def corr(a, b):
        sa = math.sqrt(sum(t * t for t in a)); sb = math.sqrt(sum(t * t for t in b))
        return sum(p * q for p, q in zip(a, b)) / (sa * sb) if sa and sb else float("nan")
    if not z: return corr(X, Y)
    rxy, rxz, ryz = corr(X, Y), corr(X, Z), corr(Y, Z)
    return (rxy - rxz * ryz) / math.sqrt((1 - rxz ** 2) * (1 - ryz ** 2))


def main():
    import numpy as np
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(7); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, by_file = {}, {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
        by_file.setdefault(c["REC"], []).append(c)
    ls_rows, reg_rows, wearer_state, dive_rows = [], [], [], []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        mine = sorted((c for c in rows if c["Whale"] == "1" and c["REC"][:6] == tag and int(c["nClicks"]) >= 5
                       and len(carriers.get(round(float(c["TsTo"]), 1), ())) == 1), key=lambda c: float(c["TsTo"]))
        last = {}; info = []
        for c in mine:
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i])); d = float(depth[i])
            k, ls = kind_span(c); info.append((i, sp, p, d, k, ls, c))
            st = "desc" if sp >= .5 and p <= -20 else "level" if abs(sp) < .3 and abs(p) < 20 else None
            if k == "long-short" and t - last.get("ls", -1e9) >= 30:
                last["ls"] = t; ls_rows.append({"tag": tag, "depth": d, "ls": ls})
            if k == "regular" and st == "desc" and t - last.get("rd", -1e9) >= 30:
                last["rd"] = t; reg_rows.append({"tag": tag, "depth": d, "ls": ls})
            if st: wearer_state.append((c["REC"], t, st, tag))
        for onset, bottom, mx in wsw.dives(depth):
            v = [x[5] for x in info if onset <= x[0] <= bottom and x[1] >= .5 and x[2] <= -20]
            sp = float((depth[bottom] - depth[onset]) / max(1, (bottom - onset) / 10))
            if v: dive_rows.append({"tag": tag, "ls": sum(v) / len(v), "maxd": mx, "speed": sp})

    for lab, rr in (("long-short, any state", ls_rows), ("regular, steep descent", reg_rows)):
        obs, n = within_slope(rr, "depth", "ls")
        null = [within_slope(shuffle_within(rr, "depth", rnd), "depth", "ls")[0] for _ in range(P)]
        print("H7. %-23s calls %3d  slope of log span per 100 m %+.3f over %d tags, p = %.4f" % (lab, len(rr), obs, n, perm_p(obs, null)))

    others = []
    seen = set()
    for rec, t, st, tag in wearer_state:
        for o in by_file[rec]:
            if o["Whale"] == "1" or int(o["nClicks"]) < 5: continue
            to = float(o["TsTo"])
            if abs(to - t) <= 60: others.append((id(o), abs(to - t), st, tag, kind_span(o)[0] == "regular"))
    best = {}
    for oid, dt, st, tag, reg in others:
        if oid not in best or dt < best[oid][0]: best[oid] = (dt, {"tag": tag, "st": st, "reg": reg})
    orow = [v[1] for v in best.values()]

    def odiff(rr):
        by = {}
        for r in rr: by.setdefault(r["tag"], {}).setdefault(r["st"], []).append(r["reg"])
        d = [sum(v["desc"]) / len(v["desc"]) - sum(v["level"]) / len(v["level"])
             for v in by.values() if len(v.get("desc", [])) >= 3 and len(v.get("level", [])) >= 3]
        return (sum(d) / len(d) if d else float("nan")), len(d)
    obs, n = odiff(orow); null = [odiff(shuffle_within(orow, "st", rnd))[0] for _ in range(P)]
    for st in ("desc", "level"):
        s = [r for r in orow if r["st"] == st]
        print("H8. others' calls near wearer %-5s n=%4d  regular %4d (%.2f)" % (st, len(s), sum(r["reg"] for r in s), sum(r["reg"] for r in s) / max(1, len(s))))
    print("H8. within-tag regular share, descent minus level: %+.3f over %d tags, p = %.4f" % (obs, n, perm_p(obs, null)))

    obs = demeaned_spearman(dive_rows, "ls", "maxd")
    null = [demeaned_spearman(shuffle_within(dive_rows, "maxd", rnd), "ls", "maxd") for _ in range(P)]
    pv = perm_p(obs, null)
    print("H9. dives %d; within-tag Spearman(mean log span in descent, max depth) = %+.3f, p = %.4f" % (len(dive_rows), obs, pv))
    if pv < .05:
        obs2 = demeaned_spearman(dive_rows, "ls", "maxd", "speed")
        null2 = [demeaned_spearman(shuffle_within(dive_rows, "maxd", rnd), "ls", "maxd", "speed") for _ in range(P)]
        print("H9. partial on descent speed: %+.3f, p = %.4f" % (obs2, perm_p(obs2, null2)))


if __name__ == "__main__":
    main()
