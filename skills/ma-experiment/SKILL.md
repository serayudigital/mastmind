---
name: ma-experiment
description: Design one-variable experiments judged on your own baseline: hashtag, CW, rhythm, format. Use when a change is worth testing properly.
---

# ma-experiment

An experiment here is one change, a baseline you counted, and a decision rule written before the results arrive. Anything else is a mood with a spreadsheet.

## Before you write

Read the brand memory this skill depends on. An unfilled file is
full of `{{placeholders}}` and is treated as unset, never
guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask
the one batched round from `ma-core` instead of writing around
the gap.

## Inputs

- The one variable to change
- Baseline counts from your own posts
- How long the test runs and what decides it

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. State the hypothesis in one sentence a neighbour would understand.
2. Count the baseline first; no baseline, no experiment.
3. Change one variable; keep rhythm, tags and courtesy constant otherwise.
4. Run long enough for the local timeline's weekly weather to average out.
5. Decide by the written rule, publish the result to the team either way.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Experiment card: variable, baseline, duration, decision rule
- Result with counts
- Keep, revert, or retest, with reason

## Example

Variable: CW on long threads. Baseline: 1.2 replies per thread, n=8. Test: four Friday threads folded. Keep if replies hold and unfollows do not rise; counted by hand each Monday.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Changing tags, rhythm and format at once teaches nothing.
- Deciding by the best single post is cherry-picking with extra steps.
- Experiments on courtesy norms need neighbour consent, not just counts.

## What this skill does not do

- It does not post, boost, schedule or automate anything. It
  produces drafts and scores; the user posts under their own
  account, through their instance.
- It does not scrape Mastodon or read private or
  followers-only material as data. Research works from what
  the user collects by hand in rooms they belong to.
- It does not predict favourites, boosts or growth, and it
  does not promise a result. Scores estimate quality against
  written criteria.

## Files

```
shared/brand-memory/                     identity, voice, audience first
shared/guidelines/platform-facts.md      instances, federation, CW, hashtags
shared/templates/output-receipt.md       the block to print
tools/content_scorer.py                  the seven-dimension score
tools/caption_linter.py                  length, alt text, hashtags, disclosure
```
