# W02 · Call type and dive phase · frozen rule (plan, before computing)

The exploratory split in `w02-mechanism-result.md` is now frozen:
- **regular:** each of g1–g4 is 20–30% of their sum;
- **long-short:** g1 and g2 are each more than 30% of the sum;
- **other:** everything else.

There is no unseen deployment. All 20 tags were seen. The tests below use calls the earlier analyses never touched, plus a leave-one-tag-out check. These are new calls from the same whales, not new whales.

## Test C · frozen rule on unused calls

- **Calls:** tag-wearer calls with at least five clicks, no copy attributed to another carrier, and at least 10 s of earlier coverage. Exclude every call that met the descending or level definition of the mechanism plan, whether or not it was kept after thinning. Per tag, keep calls at least 30 s apart.
- **Prediction:**
  - the share of regular calls rises with descent speed: within-tag logistic slope above 0 (equivalently, a within-tag mean speed difference, regular minus long-short, above 0);
  - the share of long-short calls is highest at |speed| < 0.3.
- **Statistic:** the mean within-tag difference in descent speed, regular minus long-short calls. Null: permute the type label within tag, 9,999 times.
- **Decision:**
  - The rule transfers if the difference is above 0 and p < 0.05, using tags that have both types.
  - With fewer than 10 calls of either type: counts only.

## Test D · leave one tag out on the descending and level calls

- **Classifier:** gap shares → descending or level, nearest class mean, fitted on the other tags.
- **Score:** accuracy on the left-out tag, averaged over tags, against the majority class of the training tags.
- **Decision:** the pattern carries the state across whales if mean accuracy beats the majority baseline by at least 0.10 on at least 8 of 12 tags.
