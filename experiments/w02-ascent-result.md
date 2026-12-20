# W02 · Reunion calls on ascent; the named coda types · result

Plan: `w02-ascent-plan.md`, committed before computing.

## H15 · Are ascent calls answered more?

| Tag wearer's call | n | another whale within 10 s | expected by background |
|---|---:|---:|---:|
| steep ascent | 131 | 0.79 | 0.51 |
| level, < 50 m | 503 | 0.72 | 0.55 |

The within-tag excess, ascent minus level, is **+0.35 over 4 tags, p = 0.016.** The planned rule is met: **ascent calls are answered more.**

Caveat: only 4 tags have calls in both classes, so this rests on few whales and needs replication. Descent calls show no such excess (`w02-reply-result.md`). The pattern fits regrouping: going down, whales make a shared call without exchanges; coming up, their calls get answers.

## H16 · Are the two types the named codas?

| Type (frozen rule) | n | with 5 clicks | other click counts |
|---|---:|---:|---|
| long-short | 783 | 731 (0.93) | mostly 6 |
| regular | 255 | 171 (0.67) | 8 and 9 clicks: 35 |

The long-short type is the 5-click 1+1+3 pattern, the EC1 identity coda, in 93% of calls. The regular type is 5R in 67% of calls, just under the planned 70%, and the rest includes longer regular codas of 8–9 clicks. **By the planned rule, "both are 5-click types" is not met.**

Among other whales' 5-click calls, 0.66 are long-short and 0.16 regular.

## Reading

The surface call of these whales is mostly 1+1+3. The descent call is mostly 5R, with some longer regular codas.

The switch found here is therefore largely a switch from the clan's identity coda at the surface to regular codas in descent. This links W02 to the known Dominica coda repertoire. It adds a context, steep group descent, in which 5R-type codas replace 1+1+3.

```bash
python3 -I experiments/w02_ascent.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
