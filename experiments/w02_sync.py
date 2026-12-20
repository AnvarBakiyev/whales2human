"""Do companions match the descending wearer's call? (plan: w02-sync-plan.md)"""
import argparse
import bisect
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_depth as wd  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402
import w02_switch as wsw  # noqa: E402


def main():
    import numpy as np
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(10); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, by_file = {}, {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
        by_file.setdefault(c["REC"], []).append(c)
    pairs, base, regdesc = [], {}, {}
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        onsets = sorted(o for o, _, _ in wsw.dives(depth))
        for c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i]))
            st = "desc" if sp >= .5 and p <= -20 else "level" if abs(sp) < .3 and abs(p) < 20 else None
            if not st: continue
            k, ls = wd.kind_span(c); dive = bisect.bisect_right(onsets, i + 600)
            if st == "desc" and k == "regular": regdesc.setdefault(tag, []).append((dive, ls))
            end = t + float(c["Duration"])
            oth = [o for o in by_file[c["REC"]] if o["Whale"] != "1" and int(o["nClicks"]) >= 5]
            for o in oth:
                if abs(float(o["TsTo"]) - t) <= 60: base.setdefault((tag, st), []).append(wd.kind_span(o)[0])
            nxt = sorted((o for o in oth if .5 <= float(o["TsTo"]) - end <= 10), key=lambda o: float(o["TsTo"]))
            if nxt:
                ok, ols = wd.kind_span(nxt[0])
                pairs.append({"tag": tag, "st": st, "wk": k, "ok": ok, "wls": ls, "ols": ols, "dive": dive,
                              "gap": float(nxt[0]["TsTo"]) - end})

    for st in ("desc", "level"):
        pp = [x for x in pairs if x["st"] == st]
        exp = 0.0
        for x in pp:
            b = base[(x["tag"], st)]; exp += b.count(x["wk"]) / len(b)
        exp /= max(1, len(pp)); obs = sum(x["wk"] == x["ok"] for x in pp) / max(1, len(pp))

        def shuf():
            by = {}
            for i, x in enumerate(pp): by.setdefault(x["tag"], []).append(i)
            ok = [x["ok"] for x in pp]
            for idx in by.values():
                v = [ok[i] for i in idx]; rnd.shuffle(v)
                for i, q in zip(idx, v): ok[i] = q
            return sum(x["wk"] == q for x, q in zip(pp, ok)) / len(pp)
        null = [shuf() for _ in range(P)]
        pv = (1 + sum(n >= obs - 1e-12 for n in null)) / (1 + P)
        print("H11. %-5s pairs %3d  same type %.2f  expected from base rates %.2f  shuffled mean %.2f  p = %.4f -> %s"
              % (st, len(pp), obs, exp, sum(null) / P, pv, "companions match type" if pv < .05 else "not shown"))

    for lab, mingap in (("H12.", .5), ("H12 skeptic (gap >= 3 s):", 3)):
        pp = [x for x in pairs if x["st"] == "desc" and x["wk"] == "regular" and x["ok"] == "regular" and x["gap"] >= mingap]
        if len(pp) < 15: print(lab, "pairs %d: counts only" % len(pp)); continue
        obs = sum(abs(x["ols"] - x["wls"]) for x in pp) / len(pp)
        null = []
        for _ in range(P):
            tot = 0.0
            for x in pp:
                alt = [ls for d, ls in regdesc[x["tag"]] if d != x["dive"]]
                tot += abs(x["ols"] - (rnd.choice(alt) if alt else x["wls"]))
            null.append(tot / len(pp))
        pv = (1 + sum(n <= obs + 1e-12 for n in null)) / (1 + P)
        print("%s pairs %d  mean |log span diff| %.3f  null %.3f  p = %.4f -> %s"
              % (lab, len(pp), obs, sum(null) / P, pv, "companions match tempo" if pv < .05 else "not shown"))
        if pv >= .05: break


if __name__ == "__main__":
    main()
