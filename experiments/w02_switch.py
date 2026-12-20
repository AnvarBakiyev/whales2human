"""When does the call-type switch happen in a dive? (plan: w02-switch-plan.md)"""
import argparse
import csv
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_calltype as ct  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402


def dives(depth):
    import numpy as np
    near = np.nan_to_num(depth, nan=0) <= 10
    visit = np.convolve(near.astype(int), np.ones(50, int), "valid") == 50
    ends = [i + 50 for i in range(1, len(visit)) if visit[i - 1] and not visit[i]]
    out = []
    for e in ends:
        nxt = np.argmax(visit[e:]) if visit[e:].any() else len(depth) - e
        seg = depth[e:e + nxt]
        if len(seg) == 0 or np.nanmax(seg) < 100: continue
        onset = e + int(np.argmax(seg > 20)); bottom = e + int(np.argmax(seg >= .9 * np.nanmax(seg)))
        out.append((onset, bottom, float(np.nanmax(seg))))
    return out


def main():
    import numpy as np
    from scipy.stats import binomtest
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    a = ap.parse_args()
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(enumerate(csv.DictReader(s), start=2))
    carriers = {}
    for n, c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    per_dive, firsts, no_regular, total = [], [], 0, 0
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        mine = [c for n, c in rows if c["Whale"] == "1" and c["REC"][:6] == tag and int(c["nClicks"]) >= 5
                and len(carriers.get(round(float(c["TsTo"]), 1), ())) == 1]
        for onset, bottom, mx in dives(depth):
            cs = []
            for c in mine:
                i = round(float(c["TsTo"]) * 10)
                if not (onset - 600 <= i <= bottom) or i - 60 < 4: continue
                g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
                cs.append({"t": (i - onset) / 10, "kind": ct.kind([x / s for x in g]), "depth": float(depth[i]),
                           "speed": float((depth[i - 10] - depth[i - 60]) / 5), "pitch": float(np.nanmean(pitch[i - 50:i]))})
            if not cs: continue
            total += 1
            reg = [c for c in cs if c["kind"] == "regular"]; ls = [c for c in cs if c["kind"] == "long-short"]
            if not reg: no_regular += 1
            else: firsts.append(min(reg, key=lambda c: c["t"]))
            if reg and ls:
                per_dive.append(statistics.median(c["t"] for c in ls) < statistics.median(c["t"] for c in reg))
    print("Dives (max >= 100 m) with calls in the window: %d; without any regular call: %d" % (total, no_regular))
    print("Test E. Dives with both types: %d; long-short first in %d" % (len(per_dive), sum(per_dive)))
    if len(per_dive) < 6:
        print("  fewer than 6 dives: counts only")
    else:
        k = sum(per_dive); p = binomtest(k, len(per_dive), .5, alternative="greater").pvalue
        print("  share %.2f, one-sided binomial p = %.4f -> %s" % (k / len(per_dive), p,
              "long-short first, then the switch" if k / len(per_dive) >= .7 and p < .05 else "order not shown"))
    if firsts:
        q = lambda key: "median %.1f [%.1f, %.1f]" % (statistics.median(f[key] for f in firsts),
                                                     min(f[key] for f in firsts), max(f[key] for f in firsts))
        print("First regular call (n=%d): time from onset s %s; depth m %s; speed m/s %s; pitch deg %s"
              % (len(firsts), q("t"), q("depth"), q("speed"), q("pitch")))


if __name__ == "__main__":
    main()
