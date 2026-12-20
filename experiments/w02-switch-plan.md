# W02 · When does the call-type switch happen in a dive? · plan (before computing)

**Dives.** On all 20 deployments, coverage ends at the last sample deeper than 10 m.
- A **surface visit** is 50 consecutive samples at 10 m or shallower.
- A **dive** starts at the end of a surface visit and lasts until the next visit, provided its maximum depth is at least 100 m.
- **Onset** is the first sample after the visit that is deeper than 20 m.
- **Bottom** is the first sample that reaches 90% of the dive's maximum depth.

**Calls.** Tag-wearer calls with at least five clicks and no copy attributed to another carrier, whose first click falls from 60 s before onset to bottom. Each call is typed with the frozen rule from `w02-calltype-plan.md` (regular, long-short or other). For each call record:
- time since onset;
- depth and descent speed at the first click;
- pitch over the 5 s before the first click.

**Test E · order.** In each dive that has at least one regular and one long-short call in the window, compare the median onset-relative time of the long-short calls with that of the regular calls.
- **Prediction:** long-short calls come first.
- **Statistic:** a sign test over these dives.
- **Decision:** "long-short calls come first, then the switch" holds if the share of dives with long-short calls first is at least 0.7 and the one-sided binomial p < 0.05. With fewer than 6 such dives: counts only.

**Description, no decision.**
- The time and depth of the first regular call relative to onset.
- The pitch and speed at that call.
- How many dives with calls contain no regular call at all.
