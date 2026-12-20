# W02 · Pressure, companions and dive depth · plan (before computing)

All calls: tag-wearer calls on the 20 deployments (at least five clicks, no copy attributed to another carrier, at least 6 s of earlier coverage). Type by the frozen rule. Span = sum of the first four gaps.

## H7 · Does depth itself shorten a call (pressure), with call type held fixed?

- **Calls:** long-short calls at any state and depth, thinned to one per 30 s per tag.
- **Statistic:** within-tag slope of log span on depth (per 100 m), averaged over tags with at least 5 calls spanning at least 50 m. Null: permute depth within tag, 9,999 times, two-sided.
- **Same test** on regular calls in steep descent (speed ≥ 0.5 m/s, pitch ≤ −20°).
- **Decision:** "pressure shortens calls" if both slopes are below 0 and the long-short p < 0.05. "No depth effect within type" if the long-short p ≥ 0.05.

## H8 · Do other whales use the regular type while the tag wearer descends?

- **Calls:** other whales' calls (`Whale ≠ 1`, at least five clicks) in the same recording file, starting within 60 s of a tag wearer's call in steep descent or level (definitions of `w02-mechanism-plan.md`). Each other-whale call is counted once, under the state of the nearest tag wearer's call.
- **Statistic:** within-tag difference in regular share, descent minus level, over tags with at least 3 others' calls in both states. Null: permute state within tag, 9,999 times, two-sided.
- **Decision:** "companions switch too" if the difference is at least 0.2 and p < 0.05.

## H9 · Does the call in early descent carry the depth of the coming dive?

- **Dives:** as in `w02-switch-plan.md`.
- **Per dive:** the mean log span of the tag wearer's calls in steep descent, from onset to bottom. Dives with at least one such call.
- **Statistic:** within-tag Spearman correlation between that mean and the dive's maximum depth, pooled after demeaning within tag. Null: permute maximum depth within tag, 9,999 times, two-sided.
- **Decision:** "the call carries dive depth" if p < 0.05. If so, check that it survives adding descent speed (partial correlation, same permutation).
