---
name: ma-analytics
description: Read your own counts back as decisions: favourites, boosts, replies, follows, score versus outcome. Use with a hand-kept table.
---

# ma-analytics

Analytics here is your table, read honestly: which surfaces earn replies, whether draft scores predicted anything for you, and where the sample is too small to conclude.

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

- Your table: surface, type, favourites, boosts, replies, follows, score
- The decision the reading must inform
- Period covered, stated

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Fill the table by hand from your own posts; no scraping, no invented rows.
2. Run tools/analytics.py; read replies and boosts before favourites.
3. Compare types against each other and against your baseline, not a benchmark.
4. Check score versus outcome; if scores do not track replies, fix the criteria.
5. Name small samples as small and decide only what the counts support.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The reading, with counts beside every claim
- One decision taken from it
- What remains unknown

## Example

Threads earned 3.1 replies per post against 0.8 for single posts last month, n=14. Friday log posts brought follows from four instances. Decision: thread the log, keep singles for questions.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Favourites are the cheapest signal; deciding on them alone misleads.
- A week of data dressed as a finding will embarrass you by month two.
- Benchmarks from other instances measure their neighbourhood, not yours.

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
