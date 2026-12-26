---
name: ma-offer
description: Make an offer as an honest invitation: disclosure inside the post, free line kept, instance norms respected. Use for products, commissions, events, fundraisers.
---

# ma-offer

Offers travel by boost into rooms that never agreed to be sold to. Disclosure inside the post, a kept free line, and respect for instance advertising norms are what make an offer neighbourly.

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

- The offer, price or effort, honestly
- What stays free forever
- Instance rules on advertising and self-promotion

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Check instance rules first; some servers limit or forbid advertising.
2. State the offer plainly: what, for whom, price, where the link goes.
3. Disclosure inside the post text, where federation cannot strip it.
4. Keep the free rhythm whole in the same week; offers are additional.
5. Score --type offer; undisclosed sponsored content fails validation outright.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The offer post, exact words, disclosure inside
- Free-line check for the week
- Support and refund path, named

## Example

Our firing log workbook is for sale, priced on the page, and the free sheet stays free. Disclosure: this is our own product. Questions welcome here; refunds by reply, no forms. #Pottery

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Boosting your own offer repeatedly floods the local timeline.
- Disclosure in a follow-up post does not travel with the boost.
- Scarcity theatre ('only today') breaks trust neighbours can screenshot.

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
