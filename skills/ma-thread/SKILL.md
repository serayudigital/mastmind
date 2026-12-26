---
name: ma-thread
description: Build a numbered thread where every post earns the next and survives being boosted alone. Use when one post cannot hold the idea honestly.
---

# ma-thread

Threads here are read in pieces: a boost lifts one post out of the chain and shows it to strangers. Each post must stand alone, and a long thread is folded behind a CW as courtesy to the local timeline.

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

- The whole idea and why it needs more than one post
- Material per post: counts, photos with consent, links
- Where the payoff lands, honestly

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Outline first: promise post, evidence posts, payoff post. Cut any post that only repeats.
2. Write post one as a complete small post with the promise and the count of posts (1/6).
3. Number every post. Each opens with its own concrete detail, not 'also'.
4. Fold a long thread behind a CW that tells the truth: 'long thread, kiln repair, photos'.
5. Alt text on every image; hashtags on the first and last post only.
6. Check sequence with tools/beats.py, score --type thread, fix the weakest post, ship.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Numbered posts, each inside the limit, each boostable alone
- CW line when the thread is long, alt text per image
- The payoff post, written to be replied to

## Example

1/4 The third shelf cracked again. Here is what a year of firing logs actually shows, counted by hand.

2/4 Glaze runs were not the cause. Every crack sat on the shelf nearest the vent...

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Unnumbered threads strand readers who arrive from a boost.
- Hashtags on every post turn a thread into a billboard.
- A payoff that only restates the promise teaches readers to skip you.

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
