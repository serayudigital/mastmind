---
name: ma-cw
description: Decide and write content warnings as courtesy: what gets folded, and the summary line that tells the truth. Use for spoilers, heavy topics, politics, long threads, eye contact.
---

# ma-cw

A content warning is a door with a label, not a lock. Readers choose to open it. The summary must say what is inside plainly enough to choose, without spoiling or baiting.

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

- The draft or topic that may need folding
- Local instance norms, as read in the rules
- Who the post could ambush in a timeline

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Name the reason to fold: spoiler, grief, politics, length, flashing image, eye contact.
2. Check the home instance norms; when in doubt, fold. Courtesy is cheap.
3. Write the CW summary as a plain label: topic plus shape, no cliffhanger.
4. Keep hashtags and the reply invitation outside or inside deliberately; tags outside help discovery, and can also ambush. Choose.
5. Score the whole draft with the CW line first; the CW is the first line readers see.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The CW summary line, exact words
- The folded post, complete behind it
- The reason, named, so the habit stays consistent

## Example

CW: kiln accident photos, cracked ware, no injuries

The third shelf went at cone 6. Photos inside, log below for anyone firing the same clay.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A CW that baits ('you will not believe this') breaks the courtesy it claims.
- Folding everything teaches readers your CW means nothing.
- Never folding heavy material in a small local timeline is a choice neighbours remember.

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
