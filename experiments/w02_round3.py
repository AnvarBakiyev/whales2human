"""Regular share vs dive depth; who switches first (plan: w02-round3-plan.md)."""
import argparse
import csv
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_depth as wd  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402
import w02_switch as wsw  # noqa: E402


def main():
    import numpy as np
    from scipy.stats import binomtest
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(9); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, wearer_t = {}, {}
    for c in rows:
        if c["Whale"] == "1":
            carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
            wearer_t.setdefault(c["REC"][:6], []).append(float(c["TsTo"]))
    share_rows, lags = [], []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        info = []
        for c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            i = round(float(c["TsTo"]) * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i]))
            info.append((i, sp, p, float(depth[i]), wd.kind_span(c)[0]))
        comp = []
        for c in rows:
            if c["Whale"] == "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            t = float(c["TsTo"])
            if any(abs(t - w) < 3 for w in wearer_t.get(tag, [])): continue
            if wd.kind_span(c)[0] == "regular": comp.append(round(t * 10))
        for onset, bottom, mx in wsw.dives(depth):
            d = [x for x in info if onset <= x[0] <= bottom and x[1] >= .5 and x[2] <= -20]
            if len(d) >= 2:
                share_rows.append({"tag": tag, "maxd": mx, "share": sum(x[4] == "regular" for x in d) / len(d),
                                   "cd": sum(x[3] for x in d) / len(d)})
            w = [x[0] for x in info if onset - 600 <= x[0] <= bottom and x[4] == "regular"]
            o = [t for t in comp if onset - 600 <= t <= bottom]
            if w and o: lags.append((min(o) - min(w)) / 10)

    def sp(rr, z=None):
        r = [dict(x, ls=x["share"]) for x in rr]
        return wd.demeaned_spearman(r, "ls", "maxd", z)
    obs = sp(share_rows); null = [sp(wd.shuffle_within(share_rows, "maxd", rnd)) for _ in range(P)]
    pv = wd.perm_p(obs, null)
    print("H9b. dives %d; within-tag Spearman(regular share in descent, max depth) = %+.3f, p = %.4f -> %s"
          % (len(share_rows), obs, pv, "type mix carries dive depth" if obs > 0 and pv < .05 else "not shown"))
    o2 = sp(share_rows, "cd"); n2 = [sp(wd.shuffle_within(share_rows, "maxd", rnd), "cd") for _ in range(P)]
    print("H9b. partial on depth at the calls: %+.3f, p = %.4f" % (o2, wd.perm_p(o2, n2)))
    neg = sum(x < 0 for x in lags); pos = sum(x > 0 for x in lags); n = neg + pos
    print("H10. dives with both: %d; companions first %d, wearer first %d; median lag (companion - wearer) %.1f s"
          % (len(lags), neg, pos, statistics.median(lags) if lags else float("nan")))
    if n < 8: print("H10. fewer than 8 dives: counts only"); return
    p = binomtest(neg, n, .5).pvalue
    v = "companions lead" if neg / n >= .7 and p < .05 else "wearer leads" if pos / n >= .7 and p < .05 else "no leader shown"
    print("H10. sign test p = %.4f -> %s" % (p, v))


if __name__ == "__main__":
    main()
