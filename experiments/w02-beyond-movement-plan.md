# Plan · Does the five-click opening add anything once the caller's movement is known?

Written before scoring. Owner: unassigned until review (Extella agent on Phi-4, prepared with Claude Code). Track: W02 follow-up.

## What I have already seen

The W02 page and `dive-events.csv`: 45 excursions, three binary decisions (`fast`, `descending`, `away`), sound 42/45, binary movement 43/45, 40 agreements, five disagreements on 2 and 31 March 2015. I have **not** looked at continuous depth, speed or pitch for these events. This is a re-analysis of the same 45 selected calls on development dates. It is not a replication.

## Question

At the fifth click of the tag wearer's first eligible call on an excursion, does the time from first to fifth click improve a forecast of a long excursion (no sustained visit to 10 m or shallower within 20 min) beyond a forecast from the wearer's own movement at that moment?

- Caller and recipient: the tag wearer is both. This asks whether the sound carries information beyond the animal's state. It cannot show that another whale uses it.
- Unit: excursion (45). Group: recording date (7). Outcome, eligibility and selection are W02's, unchanged.

## Predictors (available at prediction time)

- Movement model M: descent speed (W02's definition, change in filtered depth from 6 s to 1 s before the first click, m/s), depth at the fifth click (m), pitch averaged over the 5 s before the first click (degrees, from `pitch` in prh10).
- Sound model M+S: M plus log of the first-to-fifth click span.
- Also reported: S alone, and W02's two binary rules.

## Fit and score

- Logistic regression with a fixed L2 penalty (lambda 1.0 on standardized inputs), fitted on six dates and scored on the held-out date; every date held out once. Standardization uses training dates only.
- Score: Brier score averaged with equal weight per date. Gain = Brier(M) − Brier(M+S).

## Decision

- **Sound adds information** only if the gain is at least 0.01 AND it is positive on at least 5 of 7 dates AND fewer than 5% of 9,999 within-tag permutations of the span reach the observed gain.
- **No detectable added value** otherwise. Report it as a negative result.
- With 45 events this test has little power. A null means "not shown here", not "absent".

## Competing explanation

The animal is already heading down and calls fast because it is diving. Movement then explains both the sound and the outcome. A further check: among calls with descent speed ≥ 0.9 m/s, does fast or slow still separate long from short trips?

## Attacks planned before scoring

Leave out each date; swap pitch for roll; replace the 0.5 s cut with the continuous span (already the primary); permute span within tag; check whether descent speed was already high before the first click in every long trip.

## Amendment 1 · interim test on the released binary decisions (written before computing it)

The S06 sensor files could not be downloaded yet. Before any continuous feature is computed, run an interim test that uses only `dive-events.csv`.

- Movement model: `descending` (W02's binary rule, prior descent ≥ 0.9 m/s). Sound model: `descending` plus `fast`.
- Same fit, score and decision as above: leave one date out, equal-date Brier, gain ≥ 0.01 on at least 5 of 7 dates, within-tag permutation of `fast` with p < 0.05 (9,999 permutations).
- Also report the 2×2 table of `fast` × `away` inside each `descending` group.
- Expected: only five excursions disagree, so this test can hardly show added value. A null here does not settle the continuous test, which stays primary and is run when the files arrive.
