---
name: ma-reply
description: Reply like a neighbour: adding, asking, crediting, knowing when to stop, and choosing visibility for the reply. Use for conversation under others' posts.
---

# ma-reply

Replies are where this platform's trust is built, one small addition at a time. A good reply gives the original poster something: a count, a credit, a question worth answering.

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

- The post being replied to, read in full thread
- What you can genuinely add
- Visibility the reply deserves

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Read the thread first; reply to what was said, not the fragment you saw boosted.
2. Add one thing: experience, a counted number, a resource, a real question.
3. Credit people you mention; tag sparingly, because every tag is a notification.
4. Choose visibility: public to join the room, unlisted to keep it quiet, followers-only rarely.
5. Stop when the exchange is complete; the last word is not a prize.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The reply text, exact words
- Visibility chosen, with reason
- Who is tagged and why

## Example

Third shelf here too. A year of logs says it is the vent side, not the glaze. Happy to share the sheet if useful, and curious whether your kiln vents the same way.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Replying to a boosted fragment without the thread misfires in public.
- Tagging a crowd to borrow reach is notification spam.
- Correcting a stranger's small error at length is a performance, not help.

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
