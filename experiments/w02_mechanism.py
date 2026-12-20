"""What makes the opening fast during descent? (plan: w02-mechanism-plan.md)"""
import argparse
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402


def calls(dialogues, tags):
    import numpy as np
    with dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(enumerate(csv.DictReader(s), start=2))
    carriers = {}
    for n, c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    out = []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(tags / (name + "prh10.mat"))
        last = {"desc": -1e9, "level": -1e9}
        for n, c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"])
            if round((t - 10) * 10) < 4 or round(t * 10) >= len(depth): continue
            speed = (depth[round((t - 1) * 10)] - depth[round((t - 6) * 10)]) / 5
            p = float(np.nanmean(pitch[round((t - 5) * 10):round(t * 10)]))
            state = "desc" if speed >= .5 and p <= -20 else "level" if abs(speed) < .3 and abs(p) < 20 else None
            if state is None or t - last[state] < 30: continue
            last[state] = t
            g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
            out.append({"tag": tag, "state": state, "speed": float(speed), "pitch": p, "log_span": math.log(s),
                        "shares": [x / s for x in g]})
    return out


def tag_mean_diff(rows, labels, key):
    by = {}
    for r, l in zip(rows, labels): by.setdefault(r["tag"], {"desc": [], "level": []})[l].append(key(r))
    diffs = []
    for v in by.values():
        if v["desc"] and v["level"]:
            a, b = v["desc"], v["level"]
            if isinstance(a[0], list):
                ma = [sum(x[i] for x in a) / len(a) for i in range(4)]; mb = [sum(x[i] for x in b) / len(b) for i in range(4)]
                diffs.append(sum(abs(x - y) for x, y in zip(ma, mb)))
            else:
                diffs.append(sum(a) / len(a) - sum(b) / len(b))
    return sum(diffs) / len(diffs), len(diffs)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(2)
    rows = calls(a.dialogues, a.tags)
    desc = [r for r in rows if r["state"] == "desc"]
    print("Calls: %d descending, %d level" % (len(desc), len(rows) - len(desc)))
    for col, unit, sign in (("speed", 1, -1), ("pitch", 10, 1)):
        b = wl.slope(desc, col)
        null = [wl.slope(desc, col, wl.shuffled(desc, col, rnd)) for _ in range(a.permutations)]
        pv = (1 + sum(abs(x) >= abs(b) - 1e-12 for x in null)) / (1 + a.permutations)
        print("Test A. Within-tag slope of log span on %s: %+.3f per %d, two-sided p = %.4f%s"
              % (col, b * unit, unit, pv, " -> opening tracks the body" if b * sign > 0 and pv < .05 else ""))
    labels = [r["state"] for r in rows]
    for name, key in (("tempo (log span, descending - level)", lambda r: r["log_span"]),
                      ("pattern (L1 distance of gap shares)", lambda r: r["shares"])):
        obs, ntag = tag_mean_diff(rows, labels, key)
        null = [tag_mean_diff(rows, wl.shuffled([dict(r, lab=l) for r, l in zip(rows, labels)], "lab", rnd), key)[0]
                for _ in range(a.permutations)]
        pv = (1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (1 + a.permutations)
        print("Test B. %s: %+.3f over %d tags with both states, p = %.4f" % (name, obs, ntag, pv))


if __name__ == "__main__":
    main()
