---
name: ma-human
description: The AI-fingerprint pass: posts and replies written like the person behind the account. Use on any draft that sounds generated.
---

# ma-human

Neighbours can hear a template. This pass removes the fingerprints: slop phrases, announcement grammar, rhythm that no person speaking would produce.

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

- The draft, exact words
- Voice file from brand memory
- What the person would actually say out loud

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Run tools/detector.py and tools/humanizer.py; read every flag.
2. Cut slop phrases and warm-up grammar; start on the thing itself.
3. Vary sentence length the way speech does; keep one imperfect, true detail.
4. Read aloud. If you would not say it to a neighbour, rewrite it.
5. Re-score; human does not mean unscored.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The rewritten draft
- What was cut and why
- Detector result after the pass

## Example

Before: 'Excited to share our latest firing update with the community!'
After: 'Third shelf cracked again. Log is updated, sheet is free, Friday as usual.'

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Humanising a scam or bait draft is refused; the tool says so too.
- Adding typos on purpose is a costume, not a voice.
- Removing every number to sound casual removes the proof.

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
