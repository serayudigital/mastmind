---
name: ma-fediverse
description: Federation literacy: how posts travel, timelines, visibility, defederation and what reach honestly means. Use when reach, visibility or a server dispute confuses the team.
---

# ma-fediverse

Federation is many servers agreeing to talk. Your post's reach is the sum of those agreements, your instance's posture, and neighbours boosting you across the gaps.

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

- The confusion or decision at hand
- Home instance and its federation posture
- The post or audience in question

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Map the path: home timeline, local, federated, hashtag followers, boosts.
2. Check visibility per post type and what each actually promises.
3. Name where defederation or limits cut the path, from the instance's own statements.
4. Decide the honest action: boost exchange, hashtag, reply in their room, or accept the border.
5. Write the reach claim the team may make, in words that stay true.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The reach map for this account, in plain words
- Visibility guidance per post type
- Claims the team must stop making

## Example

Our posts reach followers everywhere federation allows, the local timeline at home, and #Pottery followers on servers that talk to ours. Two large servers limit ours, so boosts from neighbours there matter more than tags.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Promising 'the fediverse will see it' is a claim nobody can cash.
- Followers-only is a trust promise between servers, not encryption.
- Arguing with a blocklist in public rarely reopens a border.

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
