# W02 · What makes the opening fast during descent? · result

Plan: `w02-mechanism-plan.md`, committed before computing. 88 descending and 120 level tag-wearer calls on the 20 deployments; 12 tags have both states.

## Test A · dose–response inside descent (planned)

| Within-tag slope of log span | value | two-sided p |
|---|---|---|
| on descent speed, per 1 m/s | −0.747 | 0.0042 |
| on pitch, per 10° | +0.171 | 0.0004 |

**The opening tracks the body.** A faster descent and a steeper nose-down posture go with a shorter opening, step by step and within the same whale.

## Test B · tempo or pattern? (planned)

| Descending minus level, within tag | value | p |
|---|---|---|
| tempo, log of the first four gaps | −1.040 (about 0.35×) | 0.0001 |
| pattern, L1 distance of gap shares | 0.215 | 0.0001 |

Both change.

## Exploratory check, after seeing Test B: tempo inside one pattern

| Pattern | descending | level | tempo difference | p |
|---|---:|---:|---:|---:|
| regular (each gap 20–30% of the four) | 42 | 7 | −0.239 (4 tags) | 0.87 |
| two long, two short (g1 and g2 above 30%) | 10 | 102 | −0.195 (2 tags) | 0.069 |

Within a fixed pattern the tempo shift is small and not significant. What separates the states is which pattern is used:
- regular calls are mostly made during descent (42 of 49);
- calls with two long and two short gaps are mostly made by level whales (102 of 112).

**Reading.** The W02 "fast opening" is mostly a change of call type, not one call type spoken faster. Level whales make slow two-long-two-short calls, and descending whales make fast regular ones. Among descending whales, steeper and faster descents go with shorter openings (Test A).

This is the association between call type and dive phase that [F04](../theories/failed/dive-state.md) tested. F04's holdout missed its planned cutoff (p = 0.0265 against 0.01). Here the same direction appears on 20 deployments, as a within-tag comparison of opening patterns rather than of coda labels. It is not a replacement holdout for F04: the pattern split is exploratory, and the cells are small (7 level regular calls, 2 tags for the second pattern).

**Next tests:**
- Pre-register the pattern split and score it on held-out dates.
- Check against annotated coda types: Sharma et al. type labels, if available.
- Ask whether the switch to regular calls comes with the start of foraging clicks, a motor or echolocation link, or with social context.

```bash
python3 -I experiments/w02_mechanism.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
