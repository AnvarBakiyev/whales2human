"""Skeptic checks on H8 and H9 (plan: w02-depth-skeptic-plan.md)."""
import argparse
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
    ap.add_argument("--permutations", type=int, default=9999); ap.add_argument("--debug", action="store_true")
    a = ap.parse_args(); rnd = random.Random(8); P = a.permutations
    with a.dialogues.open(encoding="utf-8-sig", newline="") as s:
        rows = list(csv.DictReader(s))
    carriers, by_file = {}, {}
    for c in rows:
        if c["Whale"] == "1": carriers.setdefault(round(float(c["TsTo"]), 1), set()).add(c["REC"][:6])
        by_file.setdefault(c["REC"], []).append(c)
    wearer_t = {}
    for c in rows:
        if c["Whale"] == "1": wearer_t.setdefault(c["REC"], []).append(float(c["TsTo"]))
    states, dives = [], []
    for name in wl.TAGS:
        tag = "sw" + name[5:]
        depth, pitch = nt.depth_series(a.tags / (name + "prh10.mat"))
        info = []
        for c in rows:
            if c["Whale"] != "1" or c["REC"][:6] != tag or int(c["nClicks"]) < 5: continue
            if len(carriers.get(round(float(c["TsTo"]), 1), ())) > 1: continue
            t = float(c["TsTo"]); i = round(t * 10)
            if i - 60 < 4 or i >= len(depth): continue
            sp = float((depth[i - 10] - depth[i - 60]) / 5); p = float(np.nanmean(pitch[i - 50:i]))
            k, ls = wd.kind_span(c); info.append((i, sp, p, float(depth[i]), k, ls))
            st = ("desc" if sp >= .5 and p <= -20 else "asc" if sp <= -.5 and p >= 20 else
                  "level" if abs(sp) < .3 and abs(p) < 20 else None)
            if st: states.append((c["REC"], t, st, tag))
        for onset, bottom, mx in wsw.dives(depth):
            sp = float((depth[bottom] - depth[onset]) / max(1, (bottom - onset) / 10))
            sel = [x for x in info if onset <= x[0] <= bottom and x[1] >= .5 and x[2] <= -20]
            dives.append({"tag": tag, "maxd": mx, "speed": sp, "onset": onset, "sel": sel})

    def others(gap, use):
        best = {}
        for rec, t, st, tag in states:
            if st not in use: continue
            for o in by_file[rec]:
                if o["Whale"] == "1" or int(o["nClicks"]) < 5: continue
                to = float(o["TsTo"])
                if abs(to - t) > 60: continue
                if gap and any(abs(to - w) < gap for w in wearer_t.get(rec, [])): continue
                if id(o) not in best or abs(to - t) < best[id(o)][0]:
                    best[id(o)] = (abs(to - t), {"tag": tag, "st": st, "reg": wd.kind_span(o)[0] == "regular"})
        return [v[1] for v in best.values()]

    def odiff(rr, s1):
        by = {}
        for r in rr: by.setdefault(r["tag"], {}).setdefault(r["st"], []).append(r["reg"])
        d = {t: sum(v[s1]) / len(v[s1]) - sum(v["level"]) / len(v["level"])
             for t, v in by.items() if len(v.get(s1, [])) >= 3 and len(v.get("level", [])) >= 3}
        return (sum(d.values()) / len(d) if d else float("nan")), d

    rr = others(3, ("desc", "level")); obs, d = odiff(rr, "desc")
    null = [odiff(wd.shuffle_within(rr, "st", rnd), "desc")[0] for _ in range(P)]
    print("S1. others >= 3 s from any wearer call: n %d; descent minus level %+.3f over %d tags, p = %.4f"
          % (len(rr), obs, len(d), wd.perm_p(obs, null)))
    ra = others(0, ("asc", "level")); oa, da = odiff(ra, "asc")
    na = sum(r["st"] == "asc" for r in ra)
    print("S2. wearer ascent: others' calls %d, regular %d; ascent minus level %+.3f over %d tags"
          % (na, sum(r["reg"] for r in ra if r["st"] == "asc"), oa, len(da)))
    r0 = others(0, ("desc", "level")); _, d0 = odiff(r0, "desc")
    keep = sum((sum(v for t, v in d0.items() if t != x) / (len(d0) - 1)) >= .2 for x in d0)
    print("S3. leave one tag out: %d/%d runs keep descent minus level >= 0.2" % (keep, len(d0)))

    def dive_rows(filt):
        out = []
        for dv in dives:
            s = [x for x in dv["sel"] if filt(x, dv)]
            if s: out.append({"tag": dv["tag"], "maxd": dv["maxd"], "speed": dv["speed"],
                              "ls": sum(x[5] for x in s) / len(s), "cd": sum(x[3] for x in s) / len(s)})
        return out

    def test(lab, rr, z=None):
        obs = wd.demeaned_spearman(rr, "ls", "maxd", z)
        null = [wd.demeaned_spearman(wd.shuffle_within(rr, "maxd", rnd), "ls", "maxd", z) for _ in range(P)]
        print("%s dives %d: %+.3f, p = %.4f" % (lab, len(rr), obs, wd.perm_p(obs, null)))
        return obs
    r4 = dive_rows(lambda x, dv: x[4] == "regular")
    if a.debug: print(sorted((r["tag"], round(r["ls"], 3), round(r["maxd"])) for r in r4))
    test("S4. regular calls only:", r4)
    test("S5. partial on depth at the calls:", dive_rows(lambda x, dv: True), "cd")
    allr = dive_rows(lambda x, dv: True); tags = sorted({r["tag"] for r in allr})
    signs = [wd.demeaned_spearman([r for r in allr if r["tag"] != t], "ls", "maxd") for t in tags]
    print("S6. leave one tag out: negative in %d/%d runs (max %+.3f)" % (sum(s < 0 for s in signs), len(signs), max(signs)))
    test("S7. first 120 s after onset:", dive_rows(lambda x, dv: x[0] - dv["onset"] <= 1200))


if __name__ == "__main__":
    main()
