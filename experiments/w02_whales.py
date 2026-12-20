"""Does every whale switch call type in descent? (plan: w02-whales-plan.md)"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w02_calltype as ct  # noqa: E402
import w02_lead as wl  # noqa: E402
import w02_mechanism as wm  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dialogues", type=Path, required=True); ap.add_argument("--tags", type=Path, required=True)
    a = ap.parse_args()
    rows = wm.calls(a.dialogues, a.tags)
    date = {"sw" + n[5:]: n[2:4] + "-" + n[5:8] for n in wl.TAGS}
    res = []
    for t in sorted({r["tag"] for r in rows}):
        d = [r for r in rows if r["tag"] == t and r["state"] == "desc"]; l = [r for r in rows if r["tag"] == t and r["state"] == "level"]
        rd = sum(ct.kind(r["shares"]) == "regular" for r in d); rl = sum(ct.kind(r["shares"]) == "regular" for r in l)
        ok = len(d) >= 3 and len(l) >= 3
        sw = ok and rd / len(d) - rl / len(l) >= .3
        res.append((t, date[t], ok, sw))
        print("%s  day %s  descent regular %2d/%2d  level regular %2d/%3d  %s"
              % (t, date[t], rd, len(d), rl, len(l), ("switches" if sw else "does not switch") if ok else "not assessable"))
    asb = [r for r in res if r[2]]
    if len(asb) < 6:
        print("Fewer than 6 assessable deployments: counts only"); return
    share = sum(r[3] for r in asb) / len(asb)
    dates = {r[1] for r in asb}; dates_ok = all(any(r[3] for r in asb if r[1] == d) for d in dates)
    print("Assessable %d; switching %d (%.0f%%); dates %d, each with a switcher: %s -> %s"
          % (len(asb), sum(r[3] for r in asb), 100 * share, len(dates), dates_ok,
             "switch is general across whales" if share >= .75 and dates_ok else "not general"))


if __name__ == "__main__":
    main()
