# W02 · Does the opening come before the dive, and is it physics? · plan (before computing)

**Data.** All 20 S06 deployments used so far: 12 W02 tags and 8 unused tags, with S01 tag-wearer calls of at least five clicks. Calls with a copy attributed to another carrier are excluded. Coverage ends at the last sample deeper than 10 m. Depth is the W02 filtered pressure. Speed is depth[t−1 s] − depth[t−6 s], divided by 5. Pitch is the mean over the 5 s before the first click.

**Level calls.** |pitch| < 20°, |speed| < 0.3 m/s, at least 130 s of coverage after the fifth click. Per tag, keep only calls at least 120 s after the previous kept call.

## Test 1 · does a fast opening lead the descent?

- **Event:** a level call.
- **Outcome:** dive onset, meaning depth 120 s after the fifth click exceeds depth at the fifth click by at least 20 m.
- **Comparison:** the onset rate after `fast` level calls (span < 0.5 s) vs after slower level calls.
- **Statistic:** the difference in rates. Null: permute `fast` within tag, 9,999 times.
- **Decision.**
  - The opening leads the dive if the difference is at least +0.15 and p < 0.05, with at least 5 fast and 5 slow level calls.
  - The opening does not lead the dive if the difference is below +0.15 or p ≥ 0.05.
  - Fewer than 5 in either group: report counts, no decision.
- **Competing explanation:** fast level calls occur only right before an already-planned dive in a way posture does not show yet. A positive result cannot separate a signal from early motor preparation.

## Test 2 · does depth set the rhythm when the whale is level?

- **Event:** the same level calls.
- **Statistic:** the within-tag slope of log span on depth (per 100 m), with each tag's mean removed from both variables. Null: permute depth within tag, 9,999 times.
- **Decision:** depth shapes the opening if p < 0.05 and the slope is negative, meaning deeper is faster. Also report the same slope for pitch.
- **Competing explanation:** whales at depth are foraging and use faster codas for social reasons, not because of pressure. This test can show an association with depth, not its cause.
