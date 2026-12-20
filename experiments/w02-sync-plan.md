# W02 · Do companions match the descending wearer's call? · plan (before computing)

**Pairs.** A tag-wearer call (at least five clicks, no copy attributed to another carrier) followed by the first other-whale call (`Whale ≠ 1`, at least five clicks) in the same recording file that starts 0.5–10 s after the wearer call ends. The wearer's state is taken at its call: steep descent or level, as in `w02-mechanism-plan.md`.

## H11 · type matching beyond base rates

- **Statistic:** the share of pairs in which the companion's type equals the wearer's type (frozen rule: regular, long-short, other).
- **Expected share:** computed per tag and state, from the type mix of all other-whale calls within ±60 s of that tag's calls in that state.
- **Excess** = observed share − expected share. Pooled within tag over pairs.
- **Null:** shuffle the companion call among pairs within the same tag and state, 9,999 times. One-sided: matching > null.
- **Decision:** "companions match type" in a state if p < 0.05. Report descent and level separately.

## H12 · tempo matching in descent

- **Pairs:** both calls regular, wearer in steep descent.
- **Statistic:** the mean |log span(companion) − log span(wearer)|.
- **Null:** replace the wearer call with a random regular steep-descent call by the same wearer from a different dive (permutation within tag, 9,999 times). One-sided: real pairs closer than the null.
- **Decision:** "companions match tempo" if p < 0.05 with at least 15 pairs. Otherwise: counts only.

**Skeptic check, fixed now.** If H12 passes, repeat it with companion calls that start at least 3 s after the wearer's call ends, so that echoes and overlaps are excluded.
