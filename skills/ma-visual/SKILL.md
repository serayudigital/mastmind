---
name: ma-visual
description: Images and video with alt text and sensitive marking as finished parts of the post. Use for any post carrying media.
---

# ma-visual

Alt text is a norm here, enforced by neighbours who will not boost a post without it. Describe what matters for someone who cannot see the image; mark sensitive media sensitive.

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

- The image or video, and what it must prove or show
- Who is pictured, with consent record
- Whether it needs sensitive marking or a CW

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Say what the image adds that words cannot. If nothing, post words.
2. Write alt text like a caption for a friend: subject, action, the detail that matters, text in the image transcribed.
3. Mark sensitive when the instance norm or the content asks for it; pair with a CW when needed.
4. Crop screenshots to remove other people's handles unless they consented.
5. Lint the draft; an image line without an Alt line fails validation.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The post with Image and Alt lines written out
- Sensitive marking decision, named
- Consent note for people pictured

## Example

Image: A kiln shelf with nine cracked mugs in a row.
Alt: Nine stoneware mugs on a kiln shelf, each cracked along the same seam, a handwritten log beside them reading 'third shelf, Friday'.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Alt text that says 'image of mugs' wastes the reader it serves.
- Decorative detail first, meaning last, is alt text written for the writer.
- A screenshot of a followers-only post is a betrayal with a crop.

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
