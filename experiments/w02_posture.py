"""Steep ascent vs descent, bottom, and the sw061b exception (plan: w02-posture-plan.md)."""
import argparse
import csv
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_calltype as ct  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402


def state(depth, speed, p):
    if speed >= .5 and p <= -20: return "descent"
    if speed <= -.5 and p >= 20: return "ascent"
    if depth >= 200 and abs(speed) < .3: return "bottom"
    if abs(speed) < .3 and abs(p) < 20 and depth < 50: return "level"
    return None


def collect(dialogues, tags):
    import numpy as np
    with dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers = {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    out = []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(tags / (name + "prh10.mat"))
        last = {}
        for c in sorted((c for c in rows if c["Whale"] == "1" and c["REC"][:6] == tag), key=lambda c: float(c["TsTo"])):
            if int(c["nClicks"]) < 5 or len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i]))
            st = state(float(depth[i]), sp, p)
            if st is None or t - last.get(st, -1e9) < 30: continue
            last[st] = t
            g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
            out.append({"tag": tag, "state": st, "speed": sp, "pitch": p, "reg": ct.kind([x / s for x in g]) == "regular"})
    return out


def diff(rows, labels):
    by = {}
    for r, l in zip(rows, labels): by.setdefault(r["tag"], {}).setdefault(l, []).append(r["reg"])
    d = [sum(v["descent"]) / len(v["descent"]) - sum(v["ascent"]) / len(v["ascent"])
         for v in by.values() if len(v.get("descent", [])) >= 2 and len(v.get("ascent", [])) >= 2]
    return (sum(d) / len(d) if d else float("nan")), len(d)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(6)
    rows = collect(a.dialogues, a.tags)
    for st in ("descent", "ascent", "bottom", "level"):
        s = [r for r in rows if r["state"] == st]
        print("%-8s n=%3d  regular %3d (%.2f)" % (st, len(s), sum(r["reg"] for r in s), sum(r["reg"] for r in s) / max(1, len(s))))
    va = [r for r in rows if r["state"] in ("descent", "ascent")]; labels = [r["state"] for r in va]
    obs, ntag = diff(va, labels)
    null = [diff(va, wl.shuffled([dict(r, lab=l) for r, l in zip(va, labels)], "lab", rnd))[0] for _ in range(a.permutations)]
    pv = (1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (1 + a.permutations)
    asc = [r["reg"] for r in rows if r["state"] == "ascent"]; asc_share = sum(asc) / max(1, len(asc))
    verdict = ("specific to descent" if obs >= .3 and pv < .05 else
               "vertical posture" if obs < .1 and asc_share >= .3 else "unresolved")
    print("H4. Regular share, descent minus ascent: %+.3f over %d tags, two-sided p = %.4f -> %s" % (obs, ntag, pv, verdict))
    d = [r for r in rows if r["state"] == "descent"]
    for who, sel in (("sw061b", [r for r in d if r["tag"] == "sw061b"]), ("others", [r for r in d if r["tag"] != "sw061b"])):
        print("H6. %-6s descent calls %3d  median pitch %.1f  median speed %.2f" % (who, len(sel), statistics.median(r["pitch"] for r in sel), statistics.median(r["speed"] for r in sel)))
    m = [r for r in d if r["pitch"] <= -60 and r["speed"] >= 1.0]
    a1 = [r["reg"] for r in m if r["tag"] == "sw061b"]; a2 = [r["reg"] for r in m if r["tag"] != "sw061b"]
    s1 = sum(a1) / max(1, len(a1)); s2 = sum(a2) / max(1, len(a2))
    verdict = ("posture explains it" if a1 and abs(s1 - s2) <= .2 else
               "individual or group" if len(a1) >= 5 and s2 - s1 >= .3 else "unresolved")
    print("H6. Matched (pitch <= -60, speed >= 1.0): sw061b %d/%d (%.2f), others %d/%d (%.2f) -> %s"
          % (sum(a1), len(a1), s1, sum(a2), len(a2), s2, verdict))


if __name__ == "__main__":
    main()
