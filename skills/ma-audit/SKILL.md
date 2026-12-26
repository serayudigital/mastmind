---
name: ma-audit
description: Audit the whole Mastodon presence from your own counts and eyes: profile, rhythm, courtesy, hashtags, instance fit. Use quarterly or before a plan change.
---

# ma-audit

An audit reads the account the way neighbours experience it: profile, last month of posts, courtesy habits, and whether the instance still fits.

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

- Last month of posts with your counts
- Brand memory, all eleven files
- Instance rules as currently written

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Count by hand: posts, replies, boosts, CW and alt-text compliance.
2. Read the profile cold and the local timeline as a neighbour.
3. Check hashtag performance by replies earned, not favourites alone.
4. Judge instance fit again: rules, culture, federation posture, sustainability.
5. Name three fixes in order; an audit with thirty findings changes nothing.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Audit findings with counts
- Three fixes, owned and dated
- What to stop doing

## Example

Last month: 9 posts, 41 replies, 18 boosts. Alt text on 8 of 9 images; the miss was boosted least. #KilnLog replies came from four instances. Fix first: alt text checklist before posting.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Auditing favourites while ignoring replies measures applause, not conversation.
- Comparing counts to a big instance's accounts invents a benchmark.
- Findings without owners are a diary entry.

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
