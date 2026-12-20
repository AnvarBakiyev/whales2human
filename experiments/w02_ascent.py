"""Reunion calls on ascent; the named coda types (plan: w02-ascent-plan.md)."""
import argparse
import collections
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_depth as wd  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_new_tags as nt  # noqa: E402


def main():
    import numpy as np
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    ap.add_argument("--permutations", type=int, default=9999)
    a = ap.parse_args(); rnd = random.Random(12); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, by_file = {}, {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
        by_file.setdefault(c["REC"], []).append(c)
    out, clicks = [], {"regular": [], "long-short": []}
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        for c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            k = wd.kind_span(c)[0]
            if k in clicks: clicks[k].append(int(c["nClicks"]))
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i]))
            cls = "ascent" if sp <= -.5 and p >= 20 else "level" if abs(sp) < .3 and abs(p) < 20 and depth[i] < 50 else None
            if not cls: continue
            end = t + float(c["Duration"])
            starts = [float(o["TsTo"]) for o in by_file[c["REC"]] if o["Whale"] != "1"]
            rep = any(0 <= x - end <= 10 for x in starts)
            bg = sum(t - 60 <= x < t - 10 or end + 20 <= x < end + 70 for x in starts) / 10
            out.append({"tag": tag, "cls": cls, "rep": rep, "bg": bg, "ex": rep - (1 - math.exp(-bg))})
    for cl in ("ascent", "level"):
        s = [r for r in out if r["cls"] == cl]
        print("H15. %-6s n=%4d  reply %.2f  expected by background %.2f"
              % (cl, len(s), sum(r["rep"] for r in s) / max(1, len(s)), sum(1 - math.exp(-r["bg"]) for r in s) / max(1, len(s))))

    def diff(rr):
        by = {}
        for r in rr: by.setdefault(r["tag"], {}).setdefault(r["cls"], []).append(r["ex"])
        d = [sum(v["ascent"]) / len(v["ascent"]) - sum(v["level"]) / len(v["level"]) for v in by.values() if v.get("ascent") and v.get("level")]
        return (sum(d) / len(d) if d else float("nan")), len(d)
    obs, n = diff(out); na = sum(r["cls"] == "ascent" for r in out)
    if na < 10 or n < 3:
        print("H15. counts only (ascent %d, tags %d)" % (na, n))
    else:
        null = [diff(wd.shuffle_within(out, "cls", rnd))[0] for _ in range(P)]
        pv = wd.perm_p(obs, null)
        print("H15. excess reply, ascent minus level: %+.3f over %d tags, p = %.4f -> %s"
              % (obs, n, pv, "ascent calls are answered more" if obs > 0 and pv < .05 else "not shown"))
    ok = True
    for k, v in clicks.items():
        cnt = collections.Counter(v); mode = cnt.most_common(1)[0][0]; five = cnt[5] / len(v)
        ok &= mode == 5 and five >= .7
        print("H16. %-10s n=%4d  clicks %s  share with 5 clicks %.2f" % (k, len(v), dict(sorted(cnt.items())[:6]), five))
    print("H16. ->", "the types are 5R and 1+1+3" if ok else "not both 5-click types")
    oth = [wd.kind_span(o)[0] for o in rows if o["Whale"] != "1" and int(o["nClicks"]) == 5]
    print("H16. other whales' 5-click calls: %d; regular %.2f, long-short %.2f"
          % (len(oth), oth.count("regular") / len(oth), oth.count("long-short") / len(oth)))


if __name__ == "__main__":
    main()
