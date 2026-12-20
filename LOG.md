# Experiment log

[Open work](https://github.com/DenisSergeevitch/whales2human/pulls) · [Current theories](theories/current/) · [Failed theories](theories/failed/) · [Sources](SOURCES.md)

**The question we are trying to settle** is whether a call predicts a recipient's change in behavior beyond what was already happening. The best starting point is [T01](theories/current/dive-intention.md). The caller's movement is a strong rival explanation. A new recording with a clearly identified listener would change what we can conclude.

## Open tracks

| ID | Take this on | Evidence that would move it forward | Owner and PR |
| --- | --- | --- | --- |
| T01 | [Dive intentions](theories/current/dive-intention.md) | A new encounter with two identifiable whales and movement recorded before the cue | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T01) |
| T02 | [A shared change of rhythm](theories/current/shared-rhythm.md) | An independently assigned pair where the earlier rhythm predicts the change before either new call | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T02) |
| T03 | [Where a call ends](theories/current/endings.md) | An independently annotated recording that separates a real ending from an annotation boundary | Unclaimed · [check PRs](https://github.com/DenisSergeevitch/whales2human/pulls?q=is%3Apr+is%3Aopen+T03) |

Before a PR merges, the draft PR is the live ownership record. Put the track ID at the start of its title. Two contributors may deliberately test the same claim independently. Link the related work and say how the samples differ.

## Launch

20 December 2026 · [@DenisSergeevitch](https://github.com/DenisSergeevitch) · Initial import, before public PRs. These are selected analyses of previously published materials. The named source teams collected the data. The reanalysis and any errors in it are ours.

| ID | Question and record | Observation and comparison | Decision | Sources |
| --- | --- | --- | --- | --- |
| W01 | [Can we hear the ending coming?](discoveries/closing.md) | Pacific matched sample 123/129 vs 105.17 expected | Transferred as a timing forecast | S01–S05 |
| W02 | [Does the caller stay down?](discoveries/dive.md) | 42/45 vs 26.24 within-tag expectation, prior motion 43/45 | Caller association only | S01, S06 |
| W03 | [Can both voices wait for click two?](discoveries/paired-starts.md) | 3/4 joint changes within 250 ms vs 0.98 expected | Temporal constraint, association exploratory | S01, S04 |
| W04 | [Does a sharp acceleration predict a longer ending?](discoveries/fourth-click.md) | Matched Caribbean 48/99 vs 12 expected, Pacific 5/19 vs 4 | Context-dependent association | S01–S05, S07 |
| F01 | [Does a rapid repeat invite an immediate reply?](theories/failed/rapid-invitation.md) | 9/132 rhythm breaks vs 6/87 after ordinary clicks | No consistent excess | S08–S10 |
| F02 | [Does the new rhythm start a descent?](theories/failed/descent-command.md) | Both apparent responders had already tilted downward | Late cue cannot establish initiation | S01, S06 |
| F03 | [Does a long gap mean exactly one click remains?](theories/failed/one-click-left.md) | In 129 matched Pacific cases 38 exact hits vs 73.17 expected | Abandon the exact-count version | S01–S05 |
| F04 | [Does the dive-state result carry to six later dates?](theories/failed/dive-state.md) | 0.201 bits vs 0.075 from shuffled episodes, p = 0.0265 | Missed the planned 0.01 cutoff | S01, S06 |

The [launch source ledger](SOURCES.md#use-log) records provenance. An ID refers to a question or result, never to an individual whale.

## Contributions

Add one dated row per PR. Use the actual PR link and owner. Preserve earlier rows and link corrections from both the old and new entries. If a track continues, update the owner and the next test above.

| Date | ID | Owner | PR | Prediction or change | Evidence and comparison | Decision and next step | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-20 | [Agent workflow](.agents/skills/autoresearch/SKILL.md) | @DenisSergeevitch | Direct maintainer update | Bundle autoresearch and replace the soft cover | The starter delegates scientific decisions and one PR to the contributor's agent. The lossless cover has two image pixels per display pixel. | No finding changed. The three research tracks remain open. | [S11](SOURCES.md#s11-cover), [S12](SOURCES.md#s12-autoresearch) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | Does the five-click opening add to the caller's continuous movement in forecasting a 20-minute excursion? | Pre-registered rule passed (Brier 0.0309 → 0.0108, 5/7 dates, p = 0.0004), but one two-excursion date carries the gain; without 2014-04-16 the gain is 0.0029. The interim binary gain came from two nose-down callers below 0.9 m/s. [Plan](experiments/w02-beyond-movement-plan.md), [result](experiments/w02-beyond-movement-result.md) | Qualify W02: no robust added information from the opening. A test needs new tagged excursions with slow-descending callers. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | Do the W02 rules hold on eight tag deployments W02 never used? | Frozen rules: fast correct 12/13 (9/9 and 1/4) vs 9.17 expected; descent 11/13. Models frozen on old tags: movement Brier 0.0063, adding the opening 0.0166. Selection reproduces 39/45 released events. [Plan](experiments/w02-new-tags-plan.md), [result](experiments/w02-new-tags-result.md) | The association transfers; the opening adds no information beyond movement. Publish the W02 selection code so the exact sample can be rebuilt. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | Does a fast opening lead the descent; does depth set the rhythm in level whales? | Level calls: dive onset within 120 s after fast 0/12 vs slower 4/41 (p = 1.0). Within-tag slope of log span on depth +0.69 per 100 m, p = 0.083. [Plan](experiments/w02-lead-plan.md), [result](experiments/w02-lead-result.md) | The opening accompanies descent rather than announcing it; pressure does not explain it. Next: the pitch hint and listener tests. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md), [F04](theories/failed/dive-state.md) | @OWNER | PR pending | What makes the opening fast during descent? | Within descent, log span falls with speed (−0.75 per m/s, p = 0.004) and steeper pitch (p = 0.0004). Descending vs level: tempo −1.04 and pattern shift, both p = 0.0001. Within one pattern the tempo shift is not significant (exploratory). [Plan](experiments/w02-mechanism-plan.md), [result](experiments/w02-mechanism-result.md) | The W02 opening is mainly a call-type switch linked to dive phase, the F04 association. Next: pre-register the pattern split on held-out dates. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md), [F04](theories/failed/dive-state.md) | @OWNER | PR pending | Does a frozen call-type rule mark steep descent? | Leave one tag out: accuracy 0.79 vs 0.57 majority, 8/12 tags (meets the planned threshold). Unused calls: regular 4/100, long-short dominates ascent, level and slow descent; too few regular calls to decide transfer. [Plan](experiments/w02-calltype-plan.md), [result](experiments/w02-calltype-result.md) | The W02 opening is the regular call type of steep descent. Next: does the switch come before or after foraging clicks begin, and do other whales respond to it? | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | When in a dive does the regular call type begin? | 29/34 dives have regular calls during descent; the first comes a median 58 s after onset, at 83 m, 1.2 m/s, pitch −80°. Only 3 dives have both types (long-short first in 3), too few for the planned order test. [Plan](experiments/w02-switch-plan.md), [result](experiments/w02-switch-result.md) | The switch follows the posture of an established descent. Next: does anyone respond to it? | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | Do other whales answer descent calls differently? | Within-tag excess reply (vs background), descent-regular minus level-long-short: −0.05 over 10 tags, p = 0.26. Pooled descent replies 0.44 vs 0.23 expected do not survive the within-tag comparison. [Plan](experiments/w02-reply-plan.md), [result](experiments/w02-reply-result.md) | No special answer to the descent call type. The opening reads as a by-product of diving. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
| 2026-12-20 | [W02](discoveries/dive.md) | @OWNER | PR pending | Does every whale switch call type in descent? | No public unit or clan labels for these tags. By deployment: 6/8 assessable switch (≥ 0.3 more regular in descent); sw061b (2 March 2015) does not (4/23 vs 3/27). Planned rule not met. [Plan](experiments/w02-whales-plan.md), [result](experiments/w02-whales-result.md) | Most but not all whales switch. Request unit labels from DSWP to test units and clans. | [S01](SOURCES.md#s01-dominica-dialogues), [S06](SOURCES.md#s06-depth-and-posture) |
