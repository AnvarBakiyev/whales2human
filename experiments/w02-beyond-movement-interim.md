# W02 interim result · binary decisions only

Run per Amendment 1 of `w02-beyond-movement-plan.md`, on the 45 excursions in `dive-events.csv`. No sensor data used.

| | value |
|---|---|
| Brier, `descending` | 0.0341 |
| Brier, `descending` + `fast` | 0.0186 |
| gain | 0.0155 (threshold 0.01) |
| dates with a gain | 7 / 7 (threshold 5) |
| within-tag permutation of `fast`, 9,999 | p = 0.0001 (threshold 0.05) |

By the pre-registered rule the interim test passes. It is fragile:

- **All the added signal sits in three excursions.** Among not-yet-descending callers, fast openings went away 2/3 and slow ones 0/23. Among descending callers, fast 17/17 and slow 2/2, so the opening tells nothing there.
- **The two informative excursions come from two whales on two dates** (sw061b on 2 March 2015, sw090b on 31 March 2015).
- **Dropping 31 March 2015 takes the gain to 0.0096, under the threshold.** Gains with each date dropped: 0.0173, 0.0175, 0.0168, 0.0110, 0.0188, 0.0199, 0.0096.
- **Gains on dates without a disagreement come from sharper probabilities,** because `fast` and `descending` agree in 40 of 45 cases. That is not new information on hard cases.

Competing explanation: those two callers were already descending, just below the binary 0.9 m/s cut. Continuous descent speed would absorb the opening. The continuous test of the main plan decides this and stays primary. Run when the S06 files are available.

Pipeline: Extella languages `w2h` → `w2h_rules`, `w2h_fit`, `w2h_attack` → `w2h_tag`. The plan body was written by Phi-4 and passed the language's checks after one rejection (W2H-1). Same numbers on device and on a local mirror.
