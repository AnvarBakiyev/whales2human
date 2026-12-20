# W02 · Call type and dive phase · result

Plan: `w02-calltype-plan.md`, committed before computing. The rule is frozen: **regular** means each of the first four gaps is 20–30% of their sum; **long-short** means the first two gaps are each above 30%. No deployment was unseen, so the tests reuse the same whales.

## Test C · frozen rule on calls never used before

100 calls: 4 regular, 81 long-short, 15 other.

| Caller's vertical speed | n | regular | long-short |
|---|---:|---:|---:|
| ascending, < −0.3 m/s | 41 | 1 | 36 |
| near level speed, but pitched | 47 | 3 | 35 |
| slow descent, 0.3–0.5 m/s | 10 | 0 | 9 |
| descent ≥ 0.5 m/s, not steep | 2 | 0 | 1 |

There are fewer than 10 regular calls, so **no decision is made, as planned.** As a description:
- long-short calls dominate every state outside steep descent, including ascent and slow descent;
- regular calls were almost absent away from steep descent.

## Test D · leave one tag out on the descending and level calls

| Tags | accuracy | majority baseline | tags beating it by ≥ 0.10 |
|---|---:|---:|---:|
| 12 with both states (planned) | 0.793 | 0.568 | 8 / 12 |
| all 18 with either state | 0.862 | 0.379 | 14 / 18 |

**The planned criterion is met at its threshold, 8 of 12.** The gap pattern of a call identifies steep descent versus level on whales the classifier never saw. The plan text said 12 tags. The first run used all 18; both are shown.

## Reading

The fast W02 opening is mainly the regular call type. That type is made in steep descent, and seldom in ascent, at slow descent speeds or when the whale is level. In those other states the long-short type dominates. The link carries across whales (Test D). Test C had too few regular calls outside steep descent to test transfer, which is itself consistent with the rule.

This supports the F04 idea (call type tracks dive phase) with a sharper form: a switch specific to steep descent. It does not show who, if anyone, uses the switch as information.

```bash
python3 -I experiments/w02_calltype.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
