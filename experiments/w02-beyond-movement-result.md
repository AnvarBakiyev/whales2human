# W02 main result · does the opening add to continuous movement

Pre-registered plan: `w02-beyond-movement-plan.md` (commit db70ad5, written before the sensor data was read). Data: 45 excursions in `dive-events.csv` and 12 S06 `prh10.mat` files, all SHA-256 matching `inputs.sha256`. Sensor features reproduce W02's binary flags exactly: `descending` 45/45, `fast` 45/45.

Models: movement M = descent speed, depth at the fifth click, pitch over 5 s before the first click. M+S adds log first-to-fifth-click span. L2 logistic regression, leave one date out, equal-date Brier.

| | value | threshold |
|---|---|---|
| Brier M | 0.0309 | |
| Brier M+S | 0.0108 | |
| gain | 0.0202 | ≥ 0.01 |
| dates with a gain | 5 / 7 | ≥ 5 |
| within-tag permutation, 9,999 | p = 0.0004 | < 0.05 |

**By the pre-registered rule the test passes. The attacks show the gain does not come from the cases that matter.**

- **One date carries the mean.** Gain per date: 2014-04-16 0.125; the other six −0.0003 to 0.006. 2014-04-16 has two excursions, both clear descents that went away (1.03 and 1.13 m/s). Equal-date weighting turns that small date into most of the mean. **Dropping 2014-04-16 leaves a gain of 0.0029, below the threshold.** Dropping any other date leaves 0.020 to 0.029.
- **The hard cases are explained by movement.** In the interim binary test the added value came from two callers below the 0.9 m/s cut that still went away (sw061b on 2 March 2015, sw090b on 31 March 2015). Their descent speeds were 0.68 and 0.86 m/s, but pitch was −83° and −74°: nose down, already diving. With continuous movement, sound adds nothing on those dates (gains −0.0003 and 0.006).
- Other attacks: roll in place of pitch gives a gain of 0.016, and descent speed 10–15 s earlier gives 0.013. Within descending callers, fast 17/17 away and slow 2/2 away.

Conclusion: no robust evidence that the opening adds information beyond the caller's movement. The formal pass rests on a two-excursion date. This agrees with W02's own caution that the opening and descent are hard to separate in these data.

Pipeline: Extella languages `w2h` → `w2h_rules`, `w2h_fit`, `w2h_attack` → `w2h_tag`, run as the W01 agent on the user's Mac (64 s). Identical numbers on a local mirror of the same parts.
