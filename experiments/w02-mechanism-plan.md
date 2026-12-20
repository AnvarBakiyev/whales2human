# W02 · What makes the opening fast during descent? · plan (before computing)

**Data.** The same 20 deployments, the same call filters and the same depth, speed and pitch definitions as in `w02-lead-plan.md`. A tag-wearer call counts if it has at least five clicks and at least 10 s of coverage before the first click.

- **Descending calls:** speed ≥ 0.5 m/s and pitch ≤ −20°.
- **Level calls:** |speed| < 0.3 m/s and |pitch| < 20°.
- Per tag, keep calls at least 30 s apart.

## Test A · dose–response inside descent

- **Calls:** descending calls only.
- **Statistic:** within-tag slopes of log span on descent speed (per 1 m/s) and on pitch (per 10°), with tag means removed from both variables. Null: permute the predictor within tag, 9,999 times.
- **Decision:** the opening tracks the body if the speed slope is negative with p < 0.05 (faster descent, shorter opening), or the pitch slope is positive with p < 0.05 (steeper nose-down, shorter opening).

## Test B · tempo or pattern?

For each call, take the first four gaps g1–g4.
- **Tempo:** log of their sum.
- **Pattern:** the shares g_k / sum.

Compare descending with level calls within tag.

- **Tempo shift:** the mean within-tag difference in log tempo, descending minus level.
- **Pattern shift:** the within-tag distance between mean pattern vectors (L1), descending vs level.
- **Null:** permute the descending/level label within tag, 9,999 times.
- **Decision:**
  - A tempo change needs p < 0.05.
  - A pattern change needs p < 0.05.
  - Tempo only means the whale "plays faster", which points to a physiological or motor cause.
  - A pattern change means a different call type, which is closer to choice.
  - Both can hold.

**Competing explanation.** Call types differ in both tempo and pattern, so a type switch can look like a tempo change. Test B reports both statistics so this can be read off.
