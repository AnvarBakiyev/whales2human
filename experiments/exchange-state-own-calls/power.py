"""Could part B have seen a link? Durations are rotated along each tag, then a known push is added to the next 30 s. Written after the score.
python3 power.py CODAS.csv S06_DIR"""
import contextlib, io, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from own_calls import load, part_b
def one(a):
    path, push, seed = a; r = np.random.default_rng(seed); f = io.StringIO()
    with contextlib.redirect_stdout(f):
        T = load(*path)
        for v in T.values(): v[:, 1] = np.roll(v[:, 1], r.integers(len(v)))
        m, s = np.mean(np.concatenate([v[:, 1] for v in T.values()])), np.std(np.concatenate([v[:, 1] for v in T.values()]))
        for v in T.values(): v[:, 8] += push * (v[:, 1] - m) / s
        part_b(T, 99)
    return "NOT SHOWN" not in f.getvalue()
if __name__ == "__main__":
    with ProcessPoolExecutor(5) as p:
        for push in (0, .05, .1, .15, .2, .3): x = list(p.map(one, [(sys.argv[1:3], push, k) for k in range(60)])); print(f"push {push:.2f} m/s for one SD of ln duration: SHOWN in {np.mean(x):.0%} of 60 worlds", flush=True)
