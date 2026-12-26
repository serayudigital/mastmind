---
name: ma-migration
description: Move an account between instances without losing the neighbourhood: timing, announcement, follower transfer, what does not move. Use before any instance move.
---

# ma-migration

Migration carries followers when both servers cooperate; posts, lists and history stay behind. Planned like a house move, it keeps the neighbourhood. Rushed, it strands people.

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

- Reason for moving and destination instance, judged by ma-instance
- Current followers, lists, filters, pinned material to recreate
- Any deadlines: instance closing, rule changes

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Judge the destination first; moving twice in a season burns trust.
2. Export followers, lists, blocks and filters; save pinned posts and profile fields.
3. Announce early on the old account: where, when, why, in plain words. Pin it.
4. Create the new account, set the alias, then trigger the move; verify followers arrive.
5. Post from the new home the same week, reply to old neighbours, keep the old profile pointing forward.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Migration checklist with dates and owners
- Announcement post, exact words
- What will not move, stated honestly to followers

## Example

We are moving this account to a pottery instance next Friday. Followers should transfer automatically; posts will not. The kiln log continues there, same Fridays. This profile will point to the new home.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Announcing after the move strands everyone who missed it.
- Promising posts will transfer is false; say what stays.
- Moving to escape a moderation decision follows you in reputation.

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
