---
name: ma-profile
description: Audit the profile as the front door: avatar, header, bio, fields, pinned posts, verified links. Use when strangers land and do not follow.
---

# ma-profile

A stranger decides from the profile in seconds: who, what they get, whether this instance neighbour is real. Pinned posts and verified fields do the proving.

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

- Current profile, as a stranger sees it
- Brand memory identity and positioning
- Counts: profile visits are not shown; follows after posts are your evidence

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Read the profile cold: avatar at small size, header, bio first line.
2. Bio states who, what followers get, rhythm, and CW/alt habits.
3. Fields carry verified links where claimed; remove claims that cannot verify.
4. Pin an introduction and the best thread; unpin the stale campaign.
5. Check the full handle reads correctly across federation.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Profile audit with fixes in order
- Rewritten bio and fields, exact words
- Pinned post plan

## Example

Bio: 'Pottery studio firing cone 6 on Fridays. Kiln logs, glaze faults, free log sheet. CW for accident photos, alt text always. #Pottery #KilnLog'

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A bio of hashtags says nothing a stranger can decide on.
- Verified fields pointing at dead pages prove the opposite.
- Pinned posts from a finished campaign make the account look abandoned.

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
