"""Does a fast opening lead the descent, and does depth set the rhythm? (plan: w02-lead-plan.md)"""
import argparse
import csv
import datetime
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_new_tags as nt  # noqa: E402

TAGS = nt.old_tags() + nt.NEW


def level_calls(dialogues, tags):
    import numpy as np
    with dialogues.open(encoding="utf-8-sig", newline="") as s:
        calls = list(enumerate(csv.DictReader(s), start=2))
    carriers = {}
    for n, c in calls:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    out = []
    for name in TAGS:
        yy, tag = name[2:4], "sw" + name[5:]
        date = (datetime.date(2000 + int(yy), 1, 1) + datetime.timedelta(int(tag[2:5]) - 1)).isoformat()
        depth, pitch = nt.depth_series(tags / (name + "prh10.mat"))
        last = -1e9
        for n, c in calls:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"]); span = sum(float(c["ICI%d" % k]) for k in range(1, 5))
            fifth = math.floor(10 * (t + span))
            if round((t - 6) * 10) < 4 or fifth + 1300 > len(depth): continue
            speed = (depth[round((t - 1) * 10)] - depth[round((t - 6) * 10)]) / 5
            p = float(np.nanmean(pitch[round((t - 5) * 10):round(t * 10)]))
            if not (abs(p) < 20 and abs(speed) < 0.3) or t - last < 120: continue
            last = t
            out.append({"date": date, "tag": tag, "fast": int(span < .5), "log_span": math.log(span),
                        "depth": float(depth[fifth]), "pitch": p,
                        "onset": int(depth[fifth + 1200] - depth[fifth] >= 20)})
    return out


def shuffled(rows, col, rnd):
    by = {}
    for i, r in enumerate(rows): by.setdefault(r["tag"], []).append(i)
    vals = [r[col] for r in rows]
    for idx in by.values():
        v = [vals[i] for i in idx]; rnd.shuffle(v)
        for i, x in zip(idx, v): vals[i] = x
    return vals


def rate_diff(rows, fast):
    f = [r["onset"] for r, x in zip(rows, fast) if x]; s = [r["onset"] for r, x in zip(rows, fast) if not x]
    return sum(f) / len(f) - sum(s) / len(s)


def slope(rows, xcol, xs=None):
    xs = xs or [r[xcol] for r in rows]
    by = {}
    for r, x in zip(rows, xs): by.setdefault(r["tag"], []).append((x, r["log_span"]))
    num = den = 0.0
    for v in by.values():
        mx = sum(a for a, _ in v) / len(v); my = sum(b for _, b in v) / len(v)
        num += sum((a - mx) * (b - my) for a, b in v); den += sum((a - mx) ** 2 for a, _ in v)
    return num / den


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dialogues", type=Path, required=True); p.add_argument("--tags", type=Path, required=True)
    p.add_argument("--permutations", type=int, default=9999)
    a = p.parse_args(); rnd = random.Random(1)
    rows = level_calls(a.dialogues, a.tags)
    fast = [r for r in rows if r["fast"]]; slow = [r for r in rows if not r["fast"]]
    print("Level calls: %d on %d tags, %d dates" % (len(rows), len({r["tag"] for r in rows}), len({r["date"] for r in rows})))
    print("Test 1. Dive onset within 120 s: fast %d/%d, slower %d/%d"
          % (sum(r["onset"] for r in fast), len(fast), sum(r["onset"] for r in slow), len(slow)))
    if min(len(fast), len(slow)) < 5:
        print("  Fewer than 5 in a group: no decision.")
    else:
        d = rate_diff(rows, [r["fast"] for r in rows])
        null = [rate_diff(rows, shuffled(rows, "fast", rnd)) for _ in range(a.permutations)]
        pv = (1 + sum(x >= d - 1e-12 for x in null)) / (1 + a.permutations)
        print("  difference %+.3f, within-tag permutation p = %.4f -> %s"
              % (d, pv, "opening leads the dive" if d >= .15 and pv < .05 else "opening does not lead the dive"))
    for col, unit in (("depth", 100), ("pitch", 10)):
        b = slope(rows, col)
        null = [slope(rows, col, shuffled(rows, col, rnd)) for _ in range(a.permutations)]
        pv = (1 + sum(abs(x) >= abs(b) - 1e-12 for x in null)) / (1 + a.permutations)
        print("Test 2. Within-tag slope of log span on %s: %+.3f per %d %s, two-sided p = %.4f"
              % (col, b * unit, unit, "m" if col == "depth" else "deg", pv)
              + (" -> deeper is faster" if col == "depth" and b < 0 and pv < .05 else ""))


if __name__ == "__main__":
    main()
