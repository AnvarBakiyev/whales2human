# W02 on eight tag deployments it never used · result

Plan: `w02-new-tags-plan.md`, with Amendment 1 committed before any result on these tags.

Data: S06 deployments sw14_114a, sw15_091a/b, sw15_097a, sw15_100a/b, sw16_115b, sw16_133a. Their SHA-256 hashes match the Mendeley file API. Tag-wearer rows come from S01.

The same selection rule is applied to the old tags as to the new ones. It finds 51 events on the old tags. 39 of them match a released W02 event in row and all three flags, so 39 of the 45 released events are recovered. The released selection cannot be fully rebuilt from its prose description.

## Part 1 · frozen binary rules on new events

13 events, 4 dates, 6 tags (the other 2 tags had no eligible call).

| | count |
|---|---|
| fast → away | 9 / 9 |
| slower → away | 1 / 4 |
| sound correct | 12 / 13 |
| descent ≥ 0.9 m/s correct | 11 / 13 |
| within-tag expectation | 9.17 |
| within-tag assignments reaching 12 | 1 / 12 |

**Part 1 holds by the planned rule:** 92% correct, which beats the expectation. The fast opening still marks a long excursion on deployments W02 never used. The sample is small: only 4 dates, and the exact within-tag check gives 1 / 12.

## Part 2 · does the opening add to movement?

Logistic models fitted on the 51 old-tag events, then scored once on the 13 new events.

| | Brier |
|---|---|
| movement M (descent speed, depth, pitch) | 0.0063 |
| M + log span | 0.0166 |

Adding the opening makes the forecast worse (gain −0.0103). **No added information shown.**

## Reading

- On new deployments the opening and the dive go together, as W02 reported.
- Once the caller's movement is known, the opening adds nothing: movement alone predicts the new excursions almost perfectly.
- This matches the reanalysis of the original 45 (`w02-beyond-movement-result.md`). The fast opening is best read as something that comes with diving, not as information beyond it.
- Limits: 13 events, 4 dates. Selection follows our documented rule, not the unreleased W02 code.

Command:

```bash
python3 -I experiments/w02_new_tags.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```

## SHA-256 of the eight files

```
f01720a148eed19fbffafa9a29f5d683de84a584b377b4bb96771f73d7bb6d51  S06/sw14_114aprh10.mat
f8a49612a76605918ee1876c7d5b16911c81ad5a3e2c3ced080f019aa879d82e  S06/sw15_091aprh10.mat
b7baa5cc481c90b2492d3cb0ade81c56fd33735ef0a8d885e965e5388c059853  S06/sw15_091bprh10.mat
10bc24d323132cfc7db2fbde61b60b9dd98e6ec460ed84d7e96b86cac378aac5  S06/sw15_097aprh10.mat
7e86b54c24c9d9d19a9d8ab12951967abaf66274f92c1cb2a211cdc46cc46792  S06/sw15_100aprh10.mat
4d379bf111dc7341e2115b9fc4dc101b877f0358a546630e89f8c696a008467b  S06/sw15_100bprh10.mat
e15234d27247d4f55229e7116210c88b654761db105df60cff16fb31ef0fe274  S06/sw16_115bprh10.mat
06f68cfe256c7cb2e5f8cc4cab128b8bb4d399bf58aebb8ddd2094a639066261  S06/sw16_133aprh10.mat
```
