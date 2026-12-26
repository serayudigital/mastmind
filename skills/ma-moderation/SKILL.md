---
name: ma-moderation
description: Moderation as housekeeping: mute, block, filters, reports, instance blocklists, and admin communication. Use for safety decisions and disputes.
---

# ma-moderation

Moderation here is layered: your filters, your instance admins, and federation borders. Calm, documented, proportionate beats loud and improvised, every time.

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

- The behaviour at issue, with links and dates
- Instance rules and report path
- Who else is affected

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Separate annoyance from harm; mute and filter the first, report the second.
2. Use word filters for topics you cannot carry; that is courtesy to yourself.
3. Report with links, context and the rule broken; admins act on evidence.
4. For instance-level questions, read the admins' stated posture before arguing a blocklist.
5. Document decisions privately; announce only what neighbours need to know.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- The action chosen: filter, mute, block, report, or escalate
- The report text when reporting, evidence first
- What to tell the community, if anything

## Example

Report: three replies from this account today linking a crypto scheme, links attached, rule 2 (spam). We have blocked locally and filtered the domain. No public post needed; neighbours are not being targeted.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Public callouts escalate what a quiet report would end.
- Blocklisting arguments conducted by screenshot rarely change admins' minds.
- Moderating by mood teaches the room that rules are weather.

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
