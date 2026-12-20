# W02 · Do other whales answer descent calls differently? · result

Plan: `w02-reply-plan.md`, committed before computing.

| Tag wearer's call | n | another whale starts within 10 s | others' background rate per 10 s | expected by background | reply of the same type |
|---|---:|---:|---:|---:|---:|
| regular, in descent | 193 | 85 (0.44) | 0.26 | 0.23 | 43 / 73 (0.59) |
| long-short, level | 406 | 274 (0.67) | 1.08 | 0.66 | 177 / 239 (0.74) |

**Test F (planned).** The within-tag excess reply, descent-regular minus level-long-short, is −0.050 over 10 tags. The two-sided permutation p is 0.26. **No difference shown.**

## Reading

Within the same whales, another whale is no more likely to start a call right after a descent call than its background rate predicts, compared with calls made while level.

The pooled table looks different: descent calls are followed by a reply 0.44 of the time, against about 0.23 expected from background. That pooled excess does not survive the within-tag comparison, so it most likely reflects which tags contribute which calls. It is not a response to the call type.

Within these limits, the descent call type gets no special answer. This fits the earlier results: the regular call goes with the act of descending, and these data show no sign that it works as a message.

Limits:
- Replies are only timing coincidences on the tag recorder.
- Masking by the tag wearer's own calls and distance at depth are only partly handled by the background term.
- 10 tags have both classes.

Related listener work: #2, #14, #30, #75.

```bash
python3 -I experiments/w02_reply.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```
