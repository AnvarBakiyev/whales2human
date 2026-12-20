"""Frozen call-type rule on unused calls, and leave-one-tag-out (plan: w02-calltype-plan.md)."""
import argparse
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_lead as wl  # noqa: E402
import w02_mechanism as wmech  # noqa: E402
import w02_new_tags as nt  # noqa: E402


def kind(shares):
    if all(.2 <= x <= .3 for x in shares): return "regular"
    if shares[0] > .3 and shares[1] > .3: return "long-short"
    return "other"


def unused_calls(dialogues, tags):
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
        last = -1e9
        for n, c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"])
            if round((t - 10) * 10) < 4 or round(t * 10) >= len(depth): continue
            speed = (depth[round((t - 1) * 10)] - depth[round((t - 6) * 10)]) / 5
            p = float(np.nanmean(pitch[round((t - 5) * 10):round(t * 10)]))
            if (speed >= .5 and p <= -20) or (abs(speed) < .3 and abs(p) < 20): continue   # used before
            if t - last < 30: continue
            last = t
            g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
            out.append({"tag": tag, "speed": float(speed), "kind": kind([x / s for x in g])})
    return out


def speed_diff(rows, labels):
    by = {}
    for r, l in zip(rows, labels): by.setdefault(r["tag"], {}).setdefault(l, []).append(r["speed"])
    d = [sum(v["regular"]) / len(v["regular"]) - sum(v["long-short"]) / len(v["long-short"])
         for v in by.values() if v.get("regular") and v.get("long-short")]
    return (sum(d) / len(d) if d else float("nan")), len(d)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(4)
    u = unused_calls(a.dialogues, a.tags)
    cnt = {k: sum(r["kind"] == k for r in u) for k in ("regular", "long-short", "other")}
    print("Test C. Unused calls:", len(u), cnt)
    for lo, hi, lab in ((-9, -.3, "ascending (< -0.3 m/s)"), (-.3, .3, "near level speed"), (.3, .5, "slow descent 0.3-0.5"), (.5, 9, "descent >= 0.5")):
        sub = [r for r in u if lo <= r["speed"] < hi]
        print("  %-24s n=%3d  regular %3d  long-short %3d" % (lab, len(sub), sum(r["kind"] == "regular" for r in sub), sum(r["kind"] == "long-short" for r in sub)))
    if min(cnt["regular"], cnt["long-short"]) < 10:
        print("  fewer than 10 of a type: counts only")
    else:
        sub = [r for r in u if r["kind"] != "other"]; labels = [r["kind"] for r in sub]
        obs, ntag = speed_diff(sub, labels)
        null = [speed_diff(sub, wl.shuffled([dict(r, lab=l) for r, l in zip(sub, labels)], "lab", rnd))[0] for _ in range(a.permutations)]
        pv = (1 + sum(x >= obs - 1e-12 for x in null)) / (1 + a.permutations)
        print("  speed regular minus long-short: %+.3f m/s over %d tags, one-sided p = %.4f -> %s"
              % (obs, ntag, pv, "rule transfers" if obs > 0 and pv < .05 else "rule does not transfer"))
    rows = wmech.calls(a.dialogues, a.tags)
    tags = sorted({r["tag"] for r in rows}); wins = 0; accs = []
    for t in tags:
        tr = [r for r in rows if r["tag"] != t]; te = [r for r in rows if r["tag"] == t]
        mean = {s: [sum(r["shares"][i] for r in tr if r["state"] == s) / max(1, sum(r["state"] == s for r in tr)) for i in range(4)] for s in ("desc", "level")}
        maj = max(("desc", "level"), key=lambda s: sum(r["state"] == s for r in tr))
        pred = [min(mean, key=lambda s: sum((x - y) ** 2 for x, y in zip(r["shares"], mean[s]))) for r in te]
        acc = sum(p == r["state"] for p, r in zip(pred, te)) / len(te); base = sum(r["state"] == maj for r in te) / len(te)
        accs.append((acc, base)); wins += acc - base >= .10
    ma = sum(x for x, _ in accs) / len(accs); mb = sum(y for _, y in accs) / len(accs)
    print("Test D. Leave one tag out: accuracy %.3f vs majority %.3f; tags beating it by >= 0.10: %d/%d -> %s"
          % (ma, mb, wins, len(tags), "pattern carries the state" if ma - mb >= .10 and wins >= 8 else "not shown"))


if __name__ == "__main__":
    main()
