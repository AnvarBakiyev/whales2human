# W02 · Steep ascent, bottom, and the sw061b exception · result

Plan: `w02-posture-plan.md`, committed before computing.

| State | Calls | Regular |
|---|---:|---:|
| steep descent | 88 | 42 (0.48) |
| steep ascent | 29 | 0 (0.00) |
| bottom (≥ 200 m, near-level speed) | 0 | — |
| level near the surface | 118 | 7 (0.06) |

## H4 · descent or vertical posture?

The planned within-tag test had only 3 tags with at least 2 calls in both steep states. Descent minus ascent: +0.15, p = 0.16. **Unresolved by the planned rule.** The "vertical posture" reading needs a regular share of at least 0.3 in ascent, and that share is 0. Pooled, none of the 29 steep-ascent calls is regular, against 42 of 88 in steep descent. Descriptively, the regular type belongs to descent, not to being vertical. The tag wearers made no calls at the bottom.

## H6 · does posture explain sw061b?

| Steep-descent calls | n | median pitch | median speed |
|---|---:|---:|---:|
| sw061b | 23 | −77° | 1.04 m/s |
| other whales | 65 | −78° | 1.19 m/s |

Matched on posture (pitch ≤ −60°, speed ≥ 1.0 m/s): sw061b 4/12 regular (0.33), others 30/47 (0.64). **By the planned rule, the exception is individual or group-level, not posture.** sw061b dives like the others but uses the regular call about half as often.

```bash
python3 -I experiments/w02_posture.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
