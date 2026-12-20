"""Frozen W02 rules on eight tag deployments W02 never used (plan: w02-new-tags-plan.md)."""
import argparse
import csv
import datetime
import math
import random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import dive  # noqa: E402
import w02_movement as wm  # noqa: E402

NEW = ["sw14_114a", "sw15_091a", "sw15_091b", "sw15_097a", "sw15_100a", "sw15_100b", "sw16_115b", "sw16_133a"]


def depth_series(path):
    import numpy as np
    from scipy.io import loadmat
    from scipy.ndimage import median_filter
    d = loadmat(str(path), squeeze_me=True, variable_names=["p", "fs", "pitch"])
    assert d["fs"] == 10
    raw = np.asarray(d["p"], float); raw[0] = raw[1]
    depth = np.roll(median_filter(raw, 5, mode="nearest"), 2); depth[:4] = np.nan
    # Amendment 1: coverage ends at the last sample deeper than 10 m.
    deep = np.where(np.nan_to_num(depth) > 10)[0]
    end = int(deep[-1]) + 1 if len(deep) else 0
    return depth[:end], np.degrees(np.asarray(d["pitch"], float)[:end])


def build(dialogues, tags):
    import numpy as np
    with dialogues.open(encoding="utf-8-sig", newline="") as s:
        calls = list(enumerate(csv.DictReader(s), start=2))
    carriers = {}
    for n, c in calls:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    events, skipped = [], {"duplicate": 0, "shallow_or_short": 0}
    for name in NEW:
        yy, tag = name[2:4], "sw" + name[5:]
        date = (datetime.date(2000 + int(yy), 1, 1) + datetime.timedelta(int(tag[2:5]) - 1)).isoformat()
        depth, pitch = depth_series(tags / (name + "prh10.mat"))
        near = depth <= 10
        visit = np.convolve(near.astype(int), np.ones(50, int), "valid") == 50
        taken_until = -1
        for n, c in calls:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: skipped["duplicate"] += 1; continue
            t = float(c["TsTo"]); g = [float(c["ICI%d" % k]) for k in range(1, 5)]; span = sum(g)
            fifth = math.floor(10 * (t + span))
            if fifth <= taken_until: continue          # still inside an excursion already used
            if not (fifth + 12050 <= len(depth) and depth[fifth] > 10 and round((t - 6) * 10) >= 4):
                skipped["shallow_or_short"] += 1; continue
            later = visit[fifth:]
            nxt = int(np.argmax(later)) if later.any() else len(later)
            taken_until = fifth + nxt                  # one event per excursion: next one starts after a surface visit
            pre = slice(round((t - 5) * 10), round(t * 10))
            speed = (depth[round((t - 1) * 10)] - depth[round((t - 6) * 10)]) / 5
            events.append({"date": date, "tag": tag, "row": n, "fast": int(span < .5), "descending": int(speed >= .9),
                           "away": int(not visit[fifth:fifth + 12000].any()), "descent_speed": float(speed),
                           "depth_at_fifth": float(depth[fifth]), "pitch_pre": float(np.nanmean(pitch[pre])),
                           "log_span": math.log(span)})
    return events, skipped


def old_tags():
    return sorted({"sw%s_%s" % (r["date"][2:4], r["tag"][2:]) for r in wm.events()})


def main():
    import numpy as np
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dialogues", type=Path, required=True); p.add_argument("--tags", type=Path, required=True)
    p.add_argument("--permutations", type=int, default=9999)
    a = p.parse_args()
    global NEW
    new_names = NEW
    NEW = old_tags(); old, sk_old = build(a.dialogues, a.tags)
    ref = {(int(r["dialogue_row"]), r["fast"], r["descending"], r["away"]) for r in wm.events()}
    print("Old tags, this selection:", len(old), "events; same row and flags as the released 45:",
          len({(e["row"], e["fast"], e["descending"], e["away"]) for e in old} & ref))
    NEW = new_names; new, skipped = build(a.dialogues, a.tags)
    print("New events:", len(new), "| skipped:", skipped)
    if len(new) < 10:
        print("Fewer than 10 events: counts only, no decision."); return
    print("Part 1 (frozen binary rules)"); dive.report([dict(r) for r in new])
    M = ["descent_speed", "depth_at_fifth", "pitch_pre"]
    print("Old tags for fitting:", len(old), "events | skipped:", sk_old)
    def fit(cols):
        X = np.array([[r[c] for c in cols] for r in old], float); y = np.array([r["away"] for r in old], float)
        return wm.logit(X, y)
    def brier(rows, cols, f):
        X = np.array([[r[c] for c in cols] for r in rows], float); y = np.array([r["away"] for r in rows], float)
        return float(np.mean((f(X) - y) ** 2))
    fm, fs = fit(M), fit(M + ["log_span"])
    bm, bs = brier(new, M, fm), brier(new, M + ["log_span"], fs)
    null = [bm - brier(wm.permuted(new, "log_span", s), M + ["log_span"], fs) for s in range(a.permutations)]
    pval = (1 + sum(x >= bm - bs - 1e-12 for x in null)) / (1 + a.permutations)
    print("Part 2 (models frozen on the old tags, same selection): Brier M %.4f, M+S %.4f, gain %.4f%s"
          % (bm, bs, bm - bs, ", within-tag permutation p = %.4f" % pval if bm > bs else " (no gain, permutation not needed)"))
    acc = sum(r["fast"] == r["away"] for r in new) / len(new)
    print("Decision: part 1 %s (fast correct %.0f%%); part 2 %s"
          % ("holds" if acc >= .7 else "fails", 100 * acc, "opening adds" if bm - bs >= .01 and pval < .05 else "no added information shown"))


if __name__ == "__main__":
    main()
