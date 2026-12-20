# W02 · Does the opening come before the dive, and is it physics? · result

Plan: `w02-lead-plan.md`, committed before computing. Data: 53 level calls (|pitch| < 20°, |speed| < 0.3 m/s, kept calls at least 120 s apart per tag) on 12 of the 20 tags, from 9 dates.

## Test 1 · does a fast opening lead the descent?

| Level call | Dive onset within 120 s (≥ 20 m deeper) |
|---|---|
| fast opening | 0 / 12 |
| slower opening | 4 / 41 |

The difference is −0.098, and the within-tag permutation gives p = 1.0. **The opening does not lead the dive.** No level whale that made a fast opening began a descent in the next two minutes. Fast openings appear once the whale is already descending, as W02 and the unused-tag test found.

## Test 2 · does depth set the rhythm when the whale is level?

| Within-tag slope of log span | value | two-sided p |
|---|---|---|
| on depth, per 100 m | +0.688 (deeper is slower) | 0.083 |
| on pitch, per 10° | −0.196 | 0.076 |

**Depth does not shape the opening by the planned rule.** The trend points the other way: deeper is slower. Within the level range there is a weak hint of a pitch effect. Pressure alone does not explain fast openings.

## Reading, across the W02 follow-ups

1. The fast opening marks long excursions on the original 45 and on eight unused tags (12/13).
2. It adds nothing to the caller's movement: no robust gain on the old tags, and a worse forecast on the new ones.
3. It does not come before the descent: 0/12 level fast calls were followed by a dive.
4. Depth does not explain it in level whales.

The fast opening is a feature of calls made during descent, not an announcement that comes before one. Whether it is motor, postural or social cannot be separated here. The pitch hint and a listener response test (#14, #30) are the remaining routes.

Limits: 53 level calls, 12 fast. Level calls are a minority of tag-wearer calls.

```bash
python3 -I experiments/w02_lead.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
