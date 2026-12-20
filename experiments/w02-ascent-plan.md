# W02 · Reunion calls on ascent; the named coda types · plan (before computing)

## H15 · Are ascent calls answered more (regrouping after foraging)?

- **Method:** as in `w02-reply-plan.md` (reply within 10 s of the call's end, background from the surrounding windows, excess = reply − (1 − exp(−background))). The classes are new:
  - **ascent:** any tag-wearer call with speed ≤ −0.5 m/s and pitch ≥ +20°;
  - **level:** any tag-wearer call with |speed| < 0.3 and |pitch| < 20°, at less than 50 m.
  - Call type is ignored.
- **Statistic:** the within-tag excess, ascent minus level, over tags with both. Null: permute the class within tag, 9,999 times, two-sided.
- **Decision:** "ascent calls are answered more" if the difference is above 0 and p < 0.05. Fewer than 10 ascent calls or fewer than 3 tags: counts only.

## H16 · Are the two types the named Dominica codas 5R and 1+1+3?

- **Calls:** tag-wearer calls typed regular or long-short (frozen rule), in any state.
- **Report:** the click-count distribution of each type.
- **Prediction:** the modal click count is 5 for both types, and at least 70% of each type has exactly 5 clicks. A 5-click regular call matches 5R. A 5-click long-short call (two long gaps, then two short) matches 1+1+3, the EC1 identity coda.
- **Decision:** "the types are 5R and 1+1+3" if both conditions hold. Also report the share of 5R and 1+1+3 among other whales' calls, as a consistency check.
