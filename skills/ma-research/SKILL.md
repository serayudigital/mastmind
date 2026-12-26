---
name: ma-research
description: Learn what your niche wants from material you collect yourself: replies, local timeline, hashtag rooms, counted by hand. Use before planning or posting into a new niche.
---

# ma-research

Research here is listening in public rooms you belong to, counted honestly. No scraping, no harvested handles, no reading followers-only posts as data.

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

- The question the research must answer
- Rooms you belong to: local timeline, tags, neighbours
- Your own counts so far

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Write the question narrowly enough to count an answer.
2. Collect by hand for a set period: questions asked, posts boosted, norms enforced.
3. Count, date the observation, and name the sample size as it is.
4. Separate what neighbours said from what you wished they said.
5. Turn findings into one plan change, not a personality transplant.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Findings with counts and dates
- What the sample cannot support, stated
- One concrete change to try

## Example

Two weeks in #Pottery, counted by hand: 31 posts, 12 questions, 9 about glaze faults. Our log posts answer the fault questions. Next: a Friday fault clinic thread.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Scraping a timeline breaks the trust the research needs.
- One loud week is weather, not climate.
- Counting only posts that agree with you is marketing, not research.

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
