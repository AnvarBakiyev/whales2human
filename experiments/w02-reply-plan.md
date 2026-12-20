# W02 · Do other whales answer descent calls differently? · plan (before computing)

**Calls.** Tag-wearer calls (`Whale == 1`, REC on one of the 20 deployments, at least five clicks, no copy attributed to another carrier). Each call is typed by the frozen rule in `w02-calltype-plan.md`. Two classes:
- **descent-regular:** a regular call with speed ≥ 0.5 m/s and pitch ≤ −20°;
- **level-long-short:** a long-short call with |speed| < 0.3 m/s and |pitch| < 20°.

Other calls are not used.

**Reply.** A call by another whale (`Whale ≠ 1`) in the same recording file that starts within 0–10 s after the end of the tag wearer's call (`TsTo + Duration`).

**Background.** The rate at which other whales start calls, per 10 s, over the windows from 60 to 10 s before the call and from 20 to 70 s after it.

**Excess.** The reply indicator minus the background expectation, defined as 1 − exp(−background rate), computed per call.

**Test F.**
- **Statistic:** the mean within-tag difference in excess, descent-regular minus level-long-short, over tags with both classes. Null: permute the class within tag, 9,999 times, two-sided.
- **Decision:**
  - Replies differ if p < 0.05.
  - Fewer than 10 calls in either class, or fewer than 3 tags with both: counts only.
- **Also report:** the raw reply rates, the background rates, and how often a reply repeats the same call type (frozen rule) for each class.

**Competing explanations.**
- At depth, whales spread out and are heard less. The background term corrects for this only partly.
- The tag wearer's own calls mask others.
- A "reply" may be a call that would have happened anyway.
