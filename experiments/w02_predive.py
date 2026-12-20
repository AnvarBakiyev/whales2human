"""Does the group coordinate before a dive? (plan: w02-predive-plan.md)"""
import argparse
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_depth as wd  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402
import w02_switch as wsw  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(11); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers = {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
    pairs, base_types, rates = [], {}, []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, _ = nt.depth_series(a.tags / (name + "prh10.mat"))
        mine = [c for c in rows if c["Whale"] == "1" and c["REC"][:6] == tag and int(c["nClicks"]) >= 5
                and len(carriers.get(round(float(c["TsTo"]), 1), ())) == 1]
        oth = [c for c in rows if c["Whale"] != "1" and c["REC"][:6] == tag and int(c["nClicks"]) >= 5]
        for onset, _, _ in wsw.dives(depth):
            t0 = onset / 10
            if onset < 6000: continue
            win = lambda t: "pre" if t0 - 120 <= t < t0 else "base" if t0 - 600 <= t < t0 - 120 else None
            wr = {"pre": 0, "base": 0}; orr = {"pre": 0, "base": 0}
            for c in mine:
                w = win(float(c["TsTo"]))
                if w: wr[w] += 1
            for o in oth:
                w = win(float(o["TsTo"]))
                if w: orr[w] += 1; base_types.setdefault((tag, w), []).append(wd.kind_span(o)[0])
            rates.append({k: math.log((v["pre"] / 2 + .5) / (v["base"] / 8 + .5)) for k, v in (("wearer", wr), ("others", orr))})
            for c in mine:
                t = float(c["TsTo"]); w = win(t)
                if not w: continue
                end = t + float(c["Duration"])
                nx = sorted((o for o in oth if o["REC"] == c["REC"] and .5 <= float(o["TsTo"]) - end <= 10), key=lambda o: float(o["TsTo"]))
                if nx: pairs.append({"tag": tag, "w": w, "wk": wd.kind_span(c)[0], "ok": wd.kind_span(nx[0])[0]})

    def excess(pp):
        by = {}
        for x in pp:
            b = base_types[(x["tag"], x["w"])]
            by.setdefault(x["tag"], {}).setdefault(x["w"], []).append((x["wk"] == x["ok"]) - b.count(x["wk"]) / len(b))
        d = [sum(v["pre"]) / len(v["pre"]) - sum(v["base"]) / len(v["base"])
             for v in by.values() if len(v.get("pre", [])) >= 5 and len(v.get("base", [])) >= 5]
        return (sum(d) / len(d) if d else float("nan")), len(d)
    obs, n = excess(pairs)
    print("H13. pairs pre %d, base %d" % (sum(x["w"] == "pre" for x in pairs), sum(x["w"] == "base" for x in pairs)))
    if n == 0:
        print("H13. no tag has 5 pairs in both windows: counts only")
    else:
        null = [excess(wd.shuffle_within(pairs, "w", rnd))[0] for _ in range(P)]
        pv = wd.perm_p(obs, null)
        print("H13. matching excess, pre minus base: %+.3f over %d tags, p = %.4f -> %s"
              % (obs, n, pv, "matching rises before the dive" if obs > 0 and pv < .05 else "not shown"))
    print("H14. dives with 10 min before onset: %d" % len(rates))
    for who in ("wearer", "others"):
        v = [r[who] for r in rates]; m = sum(v) / len(v)
        null = [sum(x * rnd.choice((-1, 1)) for x in v) / len(v) for _ in range(P)]
        pv = wd.perm_p(m, null)
        print("H14. %-6s mean log rate ratio pre/base %+.3f (x%.2f), p = %.4f -> %s"
              % (who, m, math.exp(m), pv, "calling rises before the dive" if m > 0 and pv < .05 else "not shown"))


if __name__ == "__main__":
    main()
