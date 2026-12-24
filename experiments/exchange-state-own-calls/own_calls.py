"""T-1895 on the wearers' own 1+1+3 only. Rules: plan.md.   python3 own_calls.py CODAS.csv S06_DIR
Needs numpy and scipy. Prints totals by date, no coda rows."""
import csv, glob, os, sys
from collections import defaultdict
import numpy as np
from scipy.io import loadmat

def load(codas, folder):
    raw = defaultdict(list)
    for r in csv.DictReader(open(codas, encoding="utf-8-sig")):
        if r["Whale"] == "1": n = int(r["nClicks"]); raw[r["REC"][:6]].append((float(r["TsTo"]), n, float(r["Duration"]), np.array([float(r[f"ICI{k}"]) for k in range(1, n)])))
    bad = set(); tags = sorted(raw)
    for i, a in enumerate(tags):   # one coda listed for two wearers of one date
        for b in tags[i + 1:]:
            if a[2:5] != b[2:5]: continue
            m = [(x[0] - y[0], (a, j), (b, k)) for j, x in enumerate(raw[a]) for k, y in enumerate(raw[b]) if x[1] == y[1] and x[1] > 2 and np.all(np.abs(x[3][:4] - y[3][:4]) < .001)]
            for o, p, q in m:
                if sum(abs(o - z[0]) < 1 for z in m) > 1: bad |= {p, q}
    out = {}; skipped = []
    for t in tags:
        f = glob.glob(os.path.join(folder, f"sw??_{t[2:]}prh10.mat"))
        if not f: skipped.append(t); continue
        d = loadmat(f[0], squeeze_me=True, variable_names=["p", "pitch", "fs"]); assert d["fs"] == 10
        p = np.nan_to_num(np.asarray(d["p"], float)); pitch = np.degrees(np.asarray(d["pitch"], float)); deep = np.flatnonzero(p > 20); lo, hi = deep[0], deep[-1]; rows = []
        for j, (s, n, dur, g) in enumerate(raw[t]):
            i, e = round(s * 10), round((s + dur) * 10)
            if (t, j) in bad or n != 5 or min(g[:2] / g.sum()) <= .3 or i - 300 < lo or i > hi: continue
            sp = lambda sec: (p[i] - p[i - sec * 10]) / sec
            nxt = (p[e + 300] - p[e]) / 30 if e + 300 <= hi else np.nan
            rows.append((s, np.log(dur), (p[i - 10] - p[i - 60]) / 5, np.nanmean(pitch[i - 50:i]), sp(5), sp(15), sp(30), np.log(max(p[i], 0) + 1), nxt, s + dur))
        if rows: out[t] = np.array(sorted(rows))
    print(f"tags with depth {len(tags) - len(skipped)}, without {len(skipped)}; codas dropped as listed for two wearers {len(bad)}; own 1+1+3 kept {sum(map(len, out.values()))} on {len(out)} tags")
    return out

def side(v, gentle=False):
    s = np.where(v[:, 2] > .2, 0, np.where(v[:, 2] < -.2, 1, -1))
    if gentle: s[(v[:, 2] >= .5) & (v[:, 3] <= -20)] = -1
    return s

def diff(y, s): a, b = y[s == 1], y[s == 0]; return a.mean() - b.mean() if len(a) > 2 and len(b) > 2 else np.nan

def by_date(D):
    g = defaultdict(list)
    for t, x in D.items():
        if x == x: g[t[2:5]].append(x)
    return {d: float(np.mean(v)) for d, v in g.items()}

def part_a(T, gentle, n=4999):
    S = {t: side(v, gentle) for t, v in T.items()}; tag = {t: diff(v[:, 1], S[t]) for t, v in T.items()}; tag = {t: x for t, x in tag.items() if x == x}; D = by_date(tag)
    if not D: print("  no tag has 3 codas on both sides"); return
    m = np.mean(list(D.values())); r = np.random.default_rng(1); z = []
    for _ in range(n): q = by_date({t: diff(T[t][:, 1], np.roll(S[t], r.integers(1, len(S[t])))) for t in tag}); z.append(np.mean(list(q.values())) if q else 0)
    for t in tag: v, s = T[t], S[t]; print(f"  {t}: sinking {np.exp(v[s == 0, 1].mean()):.2f} s ({(s == 0).sum()}), rising {np.exp(v[s == 1, 1].mean()):.2f} s ({(s == 1).sum()}), {np.exp(tag[t]) - 1:+.0%}")
    print(f"  mean of {len(D)} dates {np.exp(m) - 1:+.0%}, longer while rising on {sum(x > 0 for x in D.values())} of {len(D)}, two-sided p {(1 + sum(abs(x) >= abs(m) - 1e-12 for x in z)) / (n + 1):.4f}")

def part_b(T, n=999):
    X = {}
    for t, v in T.items():
        keep, last = [], -1e9
        for j, r in enumerate(v):
            if r[0] - last >= 30 and np.isfinite(r).all(): keep.append(j); last = r[9]
        if keep: X[t] = v[keep]
    cnt = defaultdict(int); [cnt.__setitem__(t[2:5], cnt[t[2:5]] + len(v)) for t, v in X.items()]; dates = sorted(d for d in cnt if cnt[d] >= 5); X = {t: v for t, v in X.items() if t[2:5] in dates}
    print("  decisions by date", {d: cnt[d] for d in dates})
    if len(dates) < 5: print("  NO VERDICT, fewer than 5 dates"); return
    A = np.vstack(list(X.values())); d = np.concatenate([[t[2:5]] * len(v) for t, v in X.items()]); B = np.column_stack([np.ones(len(A)), A[:, [4, 5, 6, 3, 7]]]); y = A[:, 8]
    w = np.array([1 / cnt[k] for k in d]) ** .5
    def err(M):
        e = {}
        for k in dates: tr = d != k; c = np.linalg.lstsq(M[tr] * w[tr, None], y[tr] * w[tr], rcond=None)[0]; e[k] = np.abs(M[~tr] @ c - y[~tr]).mean()
        return e
    base = err(B); full = err(np.column_stack([B, A[:, 1]])); mean = lambda e: np.mean(list(e.values())); per = np.mean([np.abs(A[d == k, 5] - y[d == k]).mean() for k in dates]); gain = 1 - mean(full) / mean(base); r = np.random.default_rng(2)
    z = [1 - mean(err(np.column_stack([B, np.concatenate([np.roll(v[:, 1], r.integers(len(v))) for v in X.values()])]))) / mean(base) for _ in range(n)]
    p = (1 + sum(x >= gain - 1e-12 for x in z)) / (n + 1); won = sum(full[k] < base[k] for k in dates)
    print(f"  mean absolute error, m/s: movement {mean(base):.4f}, with duration {mean(full):.4f} ({gain:+.1%}), last 15 s carried on {per:.4f}; better on {won} of {len(dates)} dates, p {p:.3f}")
    print("  gain by date", {k: f"{1 - full[k] / base[k]:+.0%}" for k in dates}); print("  " + ("SHOWN" if gain >= .05 and won >= .75 * len(dates) and p <= .05 and mean(full) < per else "NOT SHOWN"))

if __name__ == "__main__":
    T = load(*sys.argv[1:3])
    print("A. own 1+1+3, sinking above 0.2 m/s against rising"); part_a(T, False)
    print("A2. the same without steep descents"); part_a(T, True)
    print("B. the next 30 s"); part_b(T)
