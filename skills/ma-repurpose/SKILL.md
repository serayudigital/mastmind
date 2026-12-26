---
name: ma-repurpose
description: Turn one honest piece of work into post, thread and hashtag versions without faking spontaneity. Use when material exists in another form.
---

# ma-repurpose

Repurposing here means re-homing, not re-posting: the same work shaped for a chronological timeline, a hashtag road, and a local neighbourhood that has seen you before.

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

- The source piece: article, video, log, talk
- What is genuinely new since it first appeared
- Consent for people and images carried over

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Extract the one idea and the counted proof; leave the rest behind a link.
2. Write the post version first, then the thread version only if the material earns it.
3. Rewrite openings per surface; identical cross-posts read as automation.
4. Add alt text fresh; never inherit a caption as alt text.
5. Space versions across days and say plainly when something is a revisit.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Post version and, when earned, thread version
- What changed since the original, stated
- Hashtags per version, CamelCase, few

## Example

A year ago I posted this firing log as a photo. Counted again today: the third shelf still cracks first. Updated sheet inside, free as before. #Pottery

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Dumping a link with 'new post' is not repurposing, it is forwarding.
- Pretending an old piece is new breaks trust neighbours can check.
- Copying alt text from a caption serves nobody.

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
