"""Do other whales answer descent calls differently? (plan: w02-reply-plan.md)"""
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


def gaps_kind(c):
    g = [float(c["ICI%d" % k]) for k in range(1, 5)]; s = sum(g)
    return ct.kind([x / s for x in g])


def main():
    import numpy as np
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(5)
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, by_file = {}, {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
        by_file.setdefault(c["REC"], []).append(c)
    out = []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        for c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            speed = (depth[i - 10] - depth[i - 60]) / 5; p = float(np.nanmean(pitch[i - 50:i])); k = gaps_kind(c)
            if k == "regular" and speed >= .5 and p <= -20: cls = "descent-regular"
            elif k == "long-short" and abs(speed) < .3 and abs(p) < 20: cls = "level-long-short"
            else: continue
            end = t + float(c["Duration"])
            others = [o for o in by_file[c["REC"]] if o["Whale"] != "1"]
            starts = [float(o["TsTo"]) for o in others]
            reply = [o for o in others if 0 <= float(o["TsTo"]) - end <= 10]
            bg = sum(t - 60 <= x < t - 10 or end + 20 <= x < end + 70 for x in starts) / 10   # per 10 s over 100 s
            out.append({"tag": tag, "cls": cls, "reply": int(bool(reply)), "bg": bg,
                        "excess": int(bool(reply)) - (1 - math.exp(-bg)),
                        "same": int(bool(reply) and gaps_kind(reply[0]) == k) if int(reply[0]["nClicks"]) >= 5 else None} if reply else
                       {"tag": tag, "cls": cls, "reply": 0, "bg": bg, "excess": -(1 - math.exp(-bg)), "same": None})
    for cl in ("descent-regular", "level-long-short"):
        s = [r for r in out if r["cls"] == cl]
        if not s: print(cl, "none"); continue
        same = [r["same"] for r in s if r["same"] is not None]
        print("%-17s n=%3d  reply within 10 s %3d (%.2f)  background per 10 s %.2f  same type among replies %d/%d"
              % (cl, len(s), sum(r["reply"] for r in s), sum(r["reply"] for r in s) / len(s),
                 sum(r["bg"] for r in s) / len(s), sum(same), len(same)))

    def diff(labels):
        by = {}
        for r, l in zip(out, labels): by.setdefault(r["tag"], {}).setdefault(l, []).append(r["excess"])
        d = [sum(v["descent-regular"]) / len(v["descent-regular"]) - sum(v["level-long-short"]) / len(v["level-long-short"])
             for v in by.values() if v.get("descent-regular") and v.get("level-long-short")]
        return (sum(d) / len(d) if d else float("nan")), len(d)
    labels = [r["cls"] for r in out]
    n1 = labels.count("descent-regular"); n2 = labels.count("level-long-short"); obs, ntag = diff(labels)
    if min(n1, n2) < 10 or ntag < 3:
        print("Test F: counts only (n %d / %d, tags with both %d)" % (n1, n2, ntag)); return
    null = [diff(wl.shuffled([dict(r, lab=l) for r, l in zip(out, labels)], "lab", rnd))[0] for _ in range(a.permutations)]
    pv = (1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (1 + a.permutations)
    print("Test F. Excess reply, descent-regular minus level-long-short: %+.3f over %d tags, two-sided p = %.4f -> %s"
          % (obs, ntag, pv, "replies differ" if pv < .05 else "no difference shown"))


if __name__ == "__main__":
    main()
