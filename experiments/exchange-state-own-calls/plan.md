# T-1895, own calls only: does the wearer's own `1+1+3` go with the way it moves, and does it say what comes next?

Written 24 December 2026, before the scores below were computed. Exploratory: all dates are spent.

**Already known to us, so part A is a check and not a test.** #1895 is merged and was recomputed three times. Our own agent had met the same contrast on the wearers' own codas at a cut of -0.114 m/s (+0.146 s on 3 tags, +0.230 s on 4 others). Not looked at: the cut used here, the ratio by date, deep descents left out, and everything in part B.

**Data.** S01 coda table (wearer = 1), S06 depth and pitch. No code of #1895 is used. `1+1+3`: five clicks, first and second gap each above 0.3 of the whole. A coda listed for two wearers of one date is dropped (same clicks, gaps within 1 ms, one clock offset shared by two pairs). Time before the first and after the last moment deeper than 20 m is dropped.

**Part A.** Speed from 6 s to 1 s before the coda, so before the call. Sinking above +0.2 m/s, rising below -0.2. Per tag with 3 or more codas on each side: difference of mean ln duration, rising minus sinking. Tags of one date are averaged, dates weigh alike. Chance: movement labels rotated along the tag, 4,999 times, two-sided.
Reported besides: sinking without steep descents (0.5 m/s or more with pitch -20 degrees or lower).

**Part B, new.** Does the wearer's own duration say how it moves in the next 30 s, beyond what its movement already says? Decisions: ends of own `1+1+3`, at least 30 s apart on a tag. Target: mean vertical speed from 0 to 30 s after the end. Base: speed over the last 5, 15 and 30 s before the coda, pitch over the last 5 s, ln(depth + 1), least squares. Full: base and ln duration. Each date is forecast from the others, dates weigh alike, score is mean absolute error. Persistence (last 15 s carried on) is shown beside it.
- SHOWN only if the full model lowers the error by 5% or more, on at least three quarters of the dates, with p <= .05 (duration rotated along the tag, 999 times), and also beats persistence.
- Otherwise NOT SHOWN. Dates with fewer than 5 decisions are left out. Fewer than 5 dates: NO VERDICT.
