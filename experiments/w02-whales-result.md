# W02 · Does every whale switch call type in descent? · result

Plan: `w02-whales-plan.md`, committed before computing.

**Units and clans: not testable.** No public source maps these deployments to social units or clans. We checked S01, the S06 Mendeley record and Jacobs et al. 2024, including Table S1, which gives codas by depth only. As a proxy, a deployment stands for a whale and a recording date for a group.

| Deployment | Date (yy-day) | Regular in descent | Regular when level | Verdict |
|---|---|---:|---:|---|
| sw061b | 15-061 | 4/23 | 3/27 | does not switch |
| sw085a | 15-085 | 4/6 | 2/32 | switches |
| sw090a | 15-090 | 2/7 | 0/20 | does not switch |
| sw090b | 15-090 | 3/5 | 0/3 | switches |
| sw091a | 15-091 | 3/7 | 0/3 | switches |
| sw100b | 15-100 | 4/6 | 1/4 | switches |
| sw119a | 14-119 | 2/3 | 0/7 | switches |
| sw119b | 14-119 | 2/3 | 0/4 | switches |

Ten more deployments had too few calls in one state to assess. Among the descending calls of those deployments, regular calls dominate, for example sw091b 7/9, sw106a 4/4 and sw097a 3/3.

**Decision.** 6 of the 8 assessable deployments switch (75%). One date, 2 March 2015, has no switcher: sw061b, the only deployment that day, does not switch. **The switch is not general across whales by the planned rule.**

## Reading

Most whales switch to the regular call type when they descend, but not all. sw061b is the clear exception: across 23 descending calls it seldom used the regular type. It is also one of the two whales whose slow-but-steep descents made the binary W02 test look informative.

This raises an open question rather than settling one: whether sw061b belongs to a different unit or clan, or whether individuals differ in this habit. Unit labels from the Dominica Sperm Whale Project would decide it.

```bash
python3 -I experiments/w02_whales.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
