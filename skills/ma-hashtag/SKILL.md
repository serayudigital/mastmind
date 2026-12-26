---
name: ma-hashtag
description: Hashtag craft as the discovery road: choosing, CamelCase, following tags, tending a tag without owning it. Use for discovery and community tags.
---

# ma-hashtag

With no central algorithm, hashtags are how strangers find you and how a topic holds a room. People follow tags; a tended tag is a place, and places have manners.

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

- The topic and the tags readers already use
- Counts: which of your tagged posts earned replies
- Tags you follow and what they actually contain

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. List candidate tags from your own replies and neighbours, not from generators.
2. Check each tag's timeline by hand: who posts, how often, what is normal there.
3. Write tags CamelCase so screen readers can read them.
4. Choose two or three per post; place them at the end unless the tag is the subject.
5. Tend one tag if you start one: welcome, boost, and never police beyond courtesy.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The chosen tags with the evidence for each
- Placement and count rule for this account
- Tags to drop, with counts

## Example

#KilnLog earned replies from three other instances last month; #Pottery is the wide road; #Ceramics overlaps both. Rule: KilnLog plus one wide tag, CamelCase, at the end.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A wall of tags is spam in a timeline with no algorithm to forgive it.
- Lowercase compound tags exclude screen-reader neighbours.
- Inventing a tag nobody follows is a room with no door.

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
