"""Does the five-click opening add to the caller's continuous movement? (W02 follow-up)

Pre-registered in w02-beyond-movement-plan.md. Without --tags, runs the interim test on the
binary decisions in dive-events.csv. With --dialogues and --tags (S01, S06), runs the main test.
"""
import argparse
import csv
import hashlib
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLAGS = {"sw061b": 26830, "sw078a": 35600, "sw085a": 34260, "sw090b": 32485, "sw106a": 30655,
         "sw106b": 32175, "sw114b": 23390, "sw119a": 33470, "sw119b": 31620}


def events():
    with (HERE / "dive-events.csv").open(newline="") as s:
        return [dict(r, fast=int(r["fast"]), descending=int(r["descending"]), away=int(r["away"]))
                for r in csv.DictReader(s)]


def sensor_features(rows, dialogues, tags):
    """Same depth filter and timing as dive.py; features at the fifth click."""
    import numpy as np
    from scipy.io import loadmat
    from scipy.ndimage import median_filter
    if hashlib.sha256(dialogues.read_bytes()).hexdigest() != (
            "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"):
        raise ValueError("This reproduction uses row numbers from the release in SOURCES.md")
    with dialogues.open(encoding="utf-8-sig", newline="") as s:
        calls = dict(enumerate(csv.DictReader(s), start=2))
    cache = {}
    for r in rows:
        tag = r["tag"]
        if tag not in cache:
            d = loadmat(str(tags / ("sw%s_%sprh10.mat" % (r["date"][2:4], tag[2:]))), squeeze_me=True,
                        variable_names=["p", "fs", "pitch", "roll"])
            cut = 10 * (FLAGS[tag] - 30) if tag in FLAGS else None
            raw = np.asarray(d["p"], float)[:cut]; raw[0] = raw[1]
            depth = np.roll(median_filter(raw, 5, mode="nearest"), 2); depth[:4] = np.nan
            cache[tag] = depth, np.degrees(np.asarray(d["pitch"], float)[:cut]), np.degrees(np.asarray(d["roll"], float)[:cut])
        depth, pitch, roll = cache[tag]
        c = calls[int(r["dialogue_row"])]
        assert c["Whale"] == "1" and c["REC"][:6] == tag, r
        t = float(c["TsTo"]); span = sum(float(c["ICI%d" % k]) for k in range(1, 5))
        at = lambda s: float(depth[round(s * 10)])
        pre = slice(round((t - 5) * 10), round(t * 10))
        r.update(log_span=math.log(span), descent_speed=(at(t - 1) - at(t - 6)) / 5,
                 descent_speed_early=(at(t - 11) - at(t - 16)) / 5,
                 depth_at_fifth=float(depth[math.floor(10 * (t + span))]),
                 pitch_pre=float(np.nanmean(pitch[pre])), roll_pre=float(np.nanmean(roll[pre])))
    return rows


def logit(X, y, lam=1.0):
    import numpy as np
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = np.c_[np.ones(len(X)), (X - mu) / sd]; w = np.zeros(Z.shape[1])
    R = lam * np.eye(Z.shape[1]); R[0, 0] = 0
    for _ in range(50):
        p = 1 / (1 + np.exp(-Z @ w))
        w -= np.linalg.solve(Z.T @ (Z * (p * (1 - p))[:, None]) + R, Z.T @ (p - y) + R @ w)
    return lambda Xn: 1 / (1 + np.exp(-np.c_[np.ones(len(Xn)), (Xn - mu) / sd] @ w))


def brier(rows, cols):
    """Leave one date out; mean Brier per date, equal weight per date."""
    import numpy as np
    X = np.array([[r[c] for c in cols] for r in rows], float); y = np.array([r["away"] for r in rows], float)
    g = np.array([r["date"] for r in rows]); per = {}
    for d in sorted(set(g)):
        te = g == d
        per[d] = float(np.mean((logit(X[~te], y[~te])(X[te]) - y[te]) ** 2))
    return sum(per.values()) / len(per), per


def permuted(rows, col, seed):
    rnd, out, by = random.Random(seed), [dict(r) for r in rows], {}
    for i, r in enumerate(out): by.setdefault(r["tag"], []).append(i)
    for idx in by.values():
        vals = [out[i][col] for i in idx]; rnd.shuffle(vals)
        for i, v in zip(idx, vals): out[i][col] = v
    return out


def test(rows, move, sound, n_perm):
    m, pm = brier(rows, move); ms, pms = brier(rows, move + [sound])
    null = [m - brier(permuted(rows, sound, s), move + [sound])[0] for s in range(n_perm)]
    return {"brier_movement": m, "brier_with_sound": ms, "gain": m - ms,
            "dates_gain": sum(pm[d] - pms[d] > 0 for d in pm),
            "per_date_gain": {d: pm[d] - pms[d] for d in pm},
            "perm_p": (1 + sum(x >= m - ms - 1e-12 for x in null)) / (1 + n_perm)}


def report(name, res, rows, move, sound):
    ok = res["gain"] >= 0.01 and res["dates_gain"] >= 5 and res["perm_p"] < 0.05
    print("%s: Brier %.4f -> %.4f, gain %.4f on %d/7 dates, within-tag permutation p = %.4f -> %s"
          % (name, res["brier_movement"], res["brier_with_sound"], res["gain"], res["dates_gain"],
             res["perm_p"], "passes the pre-registered rule" if ok else "fails the pre-registered rule"))
    print("  gain per date:", ", ".join("%s %.4f" % kv for kv in res["per_date_gain"].items()))
    drop = {d: brier([r for r in rows if r["date"] != d], move)[0] - brier([r for r in rows if r["date"] != d], move + [sound])[0]
            for d in sorted({r["date"] for r in rows})}
    print("  gain with one date dropped:", ", ".join("%s %.4f" % kv for kv in drop.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dialogues", type=Path)
    parser.add_argument("--tags", type=Path)
    parser.add_argument("--permutations", type=int, default=9999)
    a = parser.parse_args()
    rows = events()
    report("Interim, binary decisions", test(rows, ["descending"], "fast", a.permutations), rows, ["descending"], "fast")
    if a.tags:
        rows = sensor_features(rows, a.dialogues, a.tags)
        assert all((r["descent_speed"] >= 0.9) == bool(r["descending"]) for r in rows), "W02 flags not reproduced"
        move = ["descent_speed", "depth_at_fifth", "pitch_pre"]
        report("Main, continuous movement", test(rows, move, "log_span", a.permutations), rows, move, "log_span")
        for label, alt in (("roll for pitch", ["descent_speed", "depth_at_fifth", "roll_pre"]),
                           ("speed 10-15 s earlier", ["descent_speed_early", "depth_at_fifth", "pitch_pre"])):
            print("  attack, %s: gain %.4f" % (label, brier(rows, alt)[0] - brier(rows, alt + ["log_span"])[0]))


if __name__ == "__main__":
    main()
