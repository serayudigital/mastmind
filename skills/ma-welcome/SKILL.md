---
name: ma-welcome
description: Onboard newcomers to your instance or niche: introduction posts, first follows, first hashtags, first norms. Use when people arrive from elsewhere or a migration wave.
---

# ma-welcome

Newcomers arrive mid-conversation in rooms with unwritten rules. A good welcome hands them the map: who to follow, which tags to watch, what courtesy looks like here.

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

- Who is arriving and from where
- The room's norms and rituals
- Accounts and tags worth a first follow, with consent

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Write the welcome post for the local timeline: where they are, what is normal here.
2. Suggest an introduction post shape: who, what, one photo with alt text, hashtags.
3. Offer a short follow list of neighbours who agreed to be listed.
4. Name the courtesy norms plainly: CW, alt text, CamelCase tags.
5. Reply to introductions personally for the first weeks; that is the onboarding.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Welcome post, ready for the local timeline
- Introduction shape newcomers can copy
- Follow suggestions with consent noted

## Example

New to this instance? Welcome. Post an introduction with #Introduction, a photo with alt text if you like, and the tags you care about. We CW heavy topics and accident photos here, and we boost newcomers on Fridays.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- A follow list of people who never agreed is a list nobody consented to.
- Dumping every norm at once buries the two that matter first.
- Welcoming once and never replying again is a sign, not a host.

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
