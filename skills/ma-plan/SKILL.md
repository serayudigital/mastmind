---
name: ma-plan
description: Build a Mastodon plan sized to real hours: pillars, rhythm, hashtags to serve, instance duties, stop list. Use for weekly or monthly planning.
---

# ma-plan

A plan here is a rhythm neighbours can predict and a team can keep: posts, replies, boosts and courtesy, sized to the hours that actually exist.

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

- Hours per week, honestly
- Pillars from brand memory
- Counts from your own recent posts

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Count last month by hand: posts, replies, boosts, follows, by type.
2. Set a rhythm the local timeline can absorb: fewer, better, predictable.
3. Assign each pillar its hashtags and its CW/alt habits.
4. Budget reply and boost time as work, not leftovers.
5. Write the stop list: what this account will not do for growth.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The weekly rhythm with post, reply and boost slots
- Pillar-to-hashtag map
- Stop list, signed by the team

## Example

Tue and Fri: kiln log post, #Pottery. Daily: 15 minutes of replies before any posting. Sunday: boost three neighbours, no own post. Stop: no hashtag walls, no follow-for-follow, ever.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A plan sized to wished hours collapses by week two.
- Posting slots without reply slots builds a billboard.
- Chasing every trending tag leaves the pillars behind.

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
