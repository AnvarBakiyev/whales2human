# W02 · Does the group coordinate before a dive? · plan (before computing)

**Dives and onset:** as in `w02-switch-plan.md`. Only dives with at least 10 minutes of coverage before onset are used.

**Windows:**
- **pre:** 120 s before onset to onset;
- **base:** 600 s to 120 s before onset.

## H13 · type matching before the dive

- **Pairs:** as in `w02-sync-plan.md`. A tag-wearer call followed by the first other-whale call 0.5–10 s after it ends. Here the pairs are taken in either window, not by state.
- **Excess:** same-type share minus the same-type share expected from the other whales' type mix in that window and tag.
- **Statistic:** within-tag excess, pre minus base, averaged over tags with at least 5 pairs in both windows. Null: permute window labels within tag, 9,999 times, two-sided.
- **Decision:** "matching rises before the dive" if the difference is above 0 and p < 0.05.

## H14 · call rate before the dive

- **Rate:** calls per minute, counted separately for the tag wearer and for other whales, in each window of each dive.
- **Statistic:** the mean over dives of log((pre + 0.5) / (base + 0.5)). Null: sign-flip per dive, 9,999 times, two-sided.
- **Decision:** "calling rises before the dive" if the mean is above 0 and p < 0.05, separately for the wearer and for the others.
