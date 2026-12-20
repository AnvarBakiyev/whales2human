# W02 · Do companions match the descending wearer's call? · result

Plan: `w02-sync-plan.md`, committed before computing.

## H11 · type matching beyond base rates

| Wearer state | Pairs | Same type | Expected from base rates | Shuffled within tag | p | Verdict |
|---|---:|---:|---:|---:|---:|---|
| steep descent | 179 | 0.47 | 0.48 | 0.48 | 0.75 | not shown |
| level | 314 | 0.66 | 0.57 | 0.59 | 0.0003 | companions match type |

## H12 · tempo matching in descent

42 regular–regular pairs. Mean |log span difference| is 0.146, against 0.164 when the wearer call is drawn from another dive. p = 0.055. **Not shown** by the planned threshold. The planned skeptic check is therefore not run.

## Reading

Two modes separate cleanly:
- **Near the surface, level:** a companion's next call matches the wearer's type more often than the local mix predicts. This is consistent with the published finding that sperm whales match codas in exchanges.
- **In descent:** companions use the regular type at the high rate found in H8, but they do not match the wearer's call beyond that base rate, and tempo matching is not shown.

So the group switch in descent is parallel behaviour, not an exchange. Each whale makes the descent call while the group dives, and they are not answering each other. This fits the reply result (`w02-reply-result.md`, no extra reply to descent calls) and the lack of a leader (H10).

```bash
python3 -I experiments/w02_sync.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
