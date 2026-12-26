---
name: ma-boost
description: Boost as curation: share neighbours' posts with your name attached, credit intact, consent respected. Use when amplifying instead of posting.
---

# ma-boost

There is no quote-post in classic Mastodon; a boost is your name under someone else's words, unchanged. That makes boosting a trust decision, and replying with context the way to add your voice.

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

- The post considered for boosting, and its author
- Why your followers should see it
- Whether the author is small, private-feeling, or asked not to be boosted

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Read the whole thread the post sits in; boosting a fragment can invert its meaning.
2. Check the author's profile for boost wishes and the post's visibility. Followers-only never travels.
3. Decide: boost plain, reply with context and credit, or write your own post linking theirs.
4. For small accounts, consider asking first when the topic is personal.
5. Count your boost-to-post ratio by hand weekly; a pure relay is not a neighbour.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The decision: boost, reply, or own post, with the reason
- The reply text when context is added, credit first
- Consent note when asked

## Example

Boosting this because the firing log template in it is the one behind our Friday posts. Credit to the potter who counted a year of cracks so the rest of us could learn.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Boosting without reading the thread amplifies fragments.
- Boosting personal posts from tiny accounts can flood them; ask or reply instead.
- A timeline of only boosts tells followers nothing about you.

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
