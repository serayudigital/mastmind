---
name: ma-post
description: Write a single post (toot) inside the instance limit that lands one idea and invites a real reply. Use for a standalone Mastodon post, not a thread.
---

# ma-post

One post, one idea, written for a chronological timeline where neighbours chose to be. The first line carries it; hashtags open the road to strangers; courtesy decides whether they stay.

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

- The one idea, in a sentence
- Proof or material: your counts, photo, link, with consent
- Reader: who, on which instances, following which tags
- CW or visibility needs, if any

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Read brand memory; name the job (share, teach, sell, gather) and the reader.
2. Draft the first line as the idea itself. No greeting, no announcement grammar.
3. Add the concrete detail only this account would include: a count, a name, a shelf.
4. Choose two or three CamelCase hashtags readers actually follow; put them at the end.
5. Decide CW and visibility on purpose. Write alt text before scoring, not after.
6. Score with tools/content_scorer.py --type post, fix the weakest component, lint, ship the receipt.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The exact post text, inside the instance limit
- Alt text under each image, CW line first when used
- Visibility named, with the reason

## Example

Kiln log, Friday: fired 40 mugs, 31 survived, 9 cracked on the third shelf. The log sheet is free if you fire too. What does your worst shelf look like?

#Pottery #KilnLog
Alt: A kiln shelf of cracked mugs beside a handwritten firing log.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Hashtag wall at the end reads as spam where no algorithm forgives it.
- A link with no context asks strangers to do your explaining.
- Posting public what belonged unlisted floods the local timeline.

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
