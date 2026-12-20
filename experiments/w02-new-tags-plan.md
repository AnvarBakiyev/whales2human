# W02 on tags it never used · plan (written before reading these tag files)

**Question.** Do W02 and its follow-up hold on tag deployments outside the 45 excursions? Two parts:
1. Does a fast five-click opening forecast a 20-minute excursion?
2. Does the opening add anything beyond the caller's continuous movement?

**Data not yet examined.** S06 deployments sw14_114a, sw15_091a, sw15_091b, sw15_097a, sw15_100a, sw15_100b, sw16_115b and sw16_133a, with their tag-wearer rows in S01. F04 used the 2015 dialogue dates from 1 April onward for a different outcome: coda type by dive phase. Neither this outcome nor these depth files have been inspected for this question.

**Events.** Built by the same rules as `dive.py`:
- the first eligible tag-wearer call per excursion;
- the tag deeper than 10 m at the fifth click;
- a return means five continuous seconds at 10 m or shallower;
- at least 20 minutes plus five seconds of future coverage.

These deployments have no release flags. Coverage ends at the first 10-minute stretch where depth varies by less than 0.5 m within 2 m of the surface, which marks a floating tag. That rule is fixed now.

**Frozen rules, no refitting on new data.**
- A. `fast` (first-to-fifth span < 0.5 s) → away. Compare with B, `descending` (speed ≥ 0.9 m/s) → away, and with the within-tag expectation as in W02.
- C. Logistic models fitted on the 45 W02 excursions only: movement M (descent speed, depth at the fifth click, pitch) and M + log span. They are scored once on the new events.

**Score and decision.**
- Part 1 holds if A is correct on at least 70% of new events and beats the within-tag expectation.
- Part 2: the opening adds information only if the Brier score of M + S is lower than that of M by at least 0.01 on the new events, and a within-tag permutation of span gives p < 0.05 (9,999 permutations).
- Fewer than 10 eligible events: report the counts and make no decision.

**Strongest competing explanation.** Whales that are already diving also click fast.

**What counts against.** A below 70%, or M + S no better than M.

## Amendment 1 (before any result on the new tags)

`dive.py` checks only the released 45 events. The selection rule exists only as prose, and a reimplementation of that prose matched only 23 of the 45. Two reasons:
- The release rule above also cut surface rests. Sperm whales log motionless near the surface for long stretches.
- Within an excursion, W02 often keeps a later call than the first one. It may be excluding calls that overlap another whale, but this is not documented.

Changed rules, fixed now:
- **Release.** Coverage ends at the last sample deeper than 10 m. After that, the tag never dives again.
- **Selection, one rule for old and new tags.** Take the first tag-wearer call with at least five clicks, deeper than 10 m at the fifth click, with 20 min + 5 s of coverage and no copy attributed to another carrier. The next event comes from the next excursion, after a 50-sample visit at 10 m or shallower.
- **Models.** M and M + S are fitted on the old 12 tags selected by this same rule, not on the released 45 events. Part 1 is scored on the new tags with the same frozen binary cuts.
- Agreement with the released 45 events is reported. The result is a test of the W02 rules under this selection, not of the exact W02 sample.
