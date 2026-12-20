# W02 · Pressure, companions, dive depth, and who switches first · result

Plans:
- `w02-depth-plan.md` (H7–H9);
- `w02-depth-skeptic-plan.md` (S1–S7, written after the H7–H9 headline numbers, before the checks);
- `w02-round3-plan.md` (H9b, H10).

All were committed before their own computation. A first H7–H9 run used 2,999 permutations instead of the planned 9,999; the numbers below are from the planned 9,999 run, and every decision is the same.

## H7 · Does depth shorten a call? No. The effect, if any, runs the other way.

| Calls | n | within-tag slope of log span per 100 m | tags | p |
|---|---:|---:|---:|---:|
| long-short, any state | 174 | +0.228 | 5 | 0.039 |
| regular, steep descent | 63 | +0.136 | 6 | 0.077 |

The planned rule asks for slopes below 0 to call this pressure, so **pressure does not shorten calls.** Long-short calls get longer at depth (p = 0.039, 5 tags). This is the opposite of the pressure idea, and with 5 tags it is weak. The short descent opening is therefore not a pressure effect.

## H8 · Do companions use the regular type while the tag wearer descends? Yes, and this survives every check.

| Other whales' calls within 60 s of a tag-wearer call | n | regular |
|---|---:|---:|
| wearer in steep descent | 338 | 142 (0.42) |
| wearer level | 653 | 70 (0.11) |

- Within tag, descent minus level: **+0.41 over 8 tags, p = 0.0001.** The planned rule ("companions switch too") is met.
- **S1:** dropping companion calls within 3 s of any wearer call gives +0.53 (4 tags, p = 0.0001).
- **S2:** while the wearer ascends, only 4 of 171 companion calls are regular, ascent minus level −0.25.
- **S3:** every leave-one-tag-out run keeps the difference at or above 0.2 (8/8).

**Reading.** Whales heard near a descending tag wearer use the regular type too, and they do not use it while the wearer ascends. The most likely reading is that group members dive together and all make the descent call. The regular type is then a call of a group descent, not only of one animal's posture. We cannot see the companions' own movement, so "they are descending too" is an inference.

## H9 · Shorter calls in early descent, deeper dive? Statistically yes; the mechanism is unclear.

- Within-tag Spearman correlation of the mean log span of steep-descent calls with the dive's maximum depth: **−0.78, 34 dives, p = 0.003.** It holds after partialling descent speed (−0.79, p = 0.002).
- **Survives:**
  - S5, partialling depth at the calls: −0.68, p = 0.007;
  - S6, leave one tag out: negative in 17/17 runs;
  - S7, first 120 s after onset only: −0.78, p = 0.004.
- **Fails:**
  - S4, regular calls only: 0.00, 29 dives, p = 1.0;
  - H9b, regular share in descent against maximum depth: +0.49, p = 0.15, partial +0.23.

**Reading.** The link does not come from tempo within a call type. It does not come cleanly from the share of regular calls either. It must come from the mix of types and spans together. A link that the planned decomposition cannot explain is a warning sign. **Treat H9 as unexplained and fragile, not as evidence that the call announces dive depth.**

## H10 · Who switches first?

16 dives have a first regular call from both the wearer and a companion. Companions were first in 9, the wearer in 7. Median lag (companion − wearer): −9 s. Sign test p = 0.80. **No leader shown.**

```bash
python3 -I experiments/w02_depth.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
python3 -I experiments/w02_depth_skeptic.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
python3 -I experiments/w02_round3.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
