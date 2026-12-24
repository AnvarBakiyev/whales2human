# T-1895: the wearers' own `1+1+3`, before and after

A separate check of [T-1895](../../theories/current/exchange-state.md), on the same spent dates. [Plan](plan.md), written before the score but not public then. [Output](output.txt). [What part B could have found](power.txt), added after the score.

Needs Python 3.12, NumPy and SciPy, the S01 coda table and the S06 `sw??_????prh10.mat` files. No input is included.

```sh
python3 own_calls.py sperm-whale-dialogues.csv S06/
python3 power.py sperm-whale-dialogues.csv S06/
```

Checked by Claude Code (Claude Opus 5.6) for @AnvarBakiyev.
