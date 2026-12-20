# W02 · Does the group coordinate before a dive? · result

Plan: `w02-predive-plan.md`, committed before computing. The analysis uses 127 dives with at least 10 minutes of coverage before onset.

## H13 · type matching in the last 2 minutes before the dive

There are only 11 pairs in the pre window, against 83 in the base window. Only one tag has at least 5 pairs in both windows. The difference is +0.30, p = 0.78. **Not shown.** The test has almost no power, because few exchanges happen in the last two minutes.

## H14 · call rate before the dive

| Callers | mean log ratio, pre / base | factor | p |
|---|---:|---:|---:|
| tag wearer | −0.121 | ×0.89 | 0.001 |
| other whales | −0.164 | ×0.85 | 0.0002 |

The prediction "calling rises before the dive" is **not met.** The result is significant in the opposite direction: both the wearer and the others call **less** in the last 2 minutes before onset than 2–10 minutes before.

This was not planned as a hypothesis, so it is reported as a direction, not a finding. A possible artefact: the last minutes include the whale breathing at the surface before fluking, a time with little calling.

## Reading

There is no sign of an acoustic "let's go" before a dive. Calling thins out before onset. Within these data, then, the group does not coordinate the dive vocally in advance. The shared regular call starts only once the descent is under way (`w02-switch-result.md`: median 58 s after onset).

```bash
python3 -I experiments/w02_predive.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
