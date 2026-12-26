---
name: ma-community
description: Tend a warm niche and local timeline: rituals, welcomes, norms stated kindly and early. Use for community care on your instance and tags.
---

# ma-community

Communities here are rooms with regulars. Rituals give regulars a rhythm; stated norms give newcomers a door; both are tended, not launched.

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

- The room: instance local timeline or hashtag
- Regulars and newcomers, as observed
- Norms currently unstated but enforced

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Name the room's existing rituals before inventing new ones.
2. State norms kindly and early: CW habits, alt text, tag manners, in a pinned post.
3. Run one ritual at a rhythm you can keep: a Friday log, a Monday question.
4. Welcome newcomers by replying to their introduction with one real connection.
5. Count participation by hand; a ritual nobody joins is a monologue with a schedule.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The ritual, its rhythm and its host duties
- Norms post, ready to pin
- Welcome reply shape, personalised per person

## Example

Friday Kiln Log: post your week's firing, one photo with alt text, #KilnLog. New here? Reply with your clay and cone; someone will answer. CW for accident photos, please.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Launching rituals you cannot host weekly teaches the room to ignore you.
- Norms enforced but never stated read as a clique.
- Welcoming with a copy-paste paragraph is a form letter, not a welcome.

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
