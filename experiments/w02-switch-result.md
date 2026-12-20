# W02 · When does the call-type switch happen in a dive? · result

Plan: `w02-switch-plan.md`, committed before computing. The analysis covers 34 dives deeper than 100 m that have tag-wearer calls between 60 s before onset and the bottom, on the 20 deployments.

## Test E · order inside one dive

Only 3 dives contain both a regular call and a long-short call in the descent window. In all 3, the long-short calls came first. There are fewer than 6 such dives, so **no decision is made, as planned.**

## Description

- **29 of 34 dives** have at least one regular call during descent; 5 have none.
- In the descent window long-short calls are rare. They belong to the surface and to ascent (see `w02-calltype-result.md`), not to the dive itself.

| First regular call of a dive (n = 29) | median | range |
|---|---:|---:|
| time after onset (first sample deeper than 20 m) | 58 s | 21–280 s |
| depth | 83 m | 35–366 m |
| descent speed | 1.2 m/s | 0.8–1.5 |
| pitch | −80° | −89° to −43° |

**Reading.** The regular calls begin about a minute into the descent. By then the whale is near vertical, nose down at about −80°, and moving at cruising descent speed, about 1.2 m/s, at roughly 80 m. That matches Test A: the steeper and faster the descent, the shorter the opening. Because the switch is tied to posture and comes after the dive is under way, the regular call most likely goes with the act of diving rather than announcing it. Data with echolocation onset would be needed to separate a motor link from a link to the start of foraging.

Limits:
- The order within a dive cannot be tested: only 3 dives contain both types.
- Onset at 20 m is a convention.
- Dives are taken from the 20 tags already analysed.

```bash
python3 -I experiments/w02_switch.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
