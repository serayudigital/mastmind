---
name: ma-instance
description: Choose, judge or leave a Mastodon instance: rules, admins, local culture, federation posture, sustainability. Use before joining, moving, or recommending a server.
---

# ma-instance

Your instance is your home, your moderation and half your reach. Choosing one is choosing neighbours and a blocklist. This skill judges a server the way you would judge a street before moving in.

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

- Candidate instances, or the current home under review
- What the account needs: niche, language, size, rules
- Any history: incidents, defederations, funding model

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Read the instance rules and about page in full; note what is enforced, not just written.
2. Read the local timeline for a week of posts. Culture is what is normal there.
3. Check moderation posture: who admins are, how reports are handled, which servers are limited or blocked and why.
4. Check sustainability: funding, admin count, backup and export honesty.
5. Score the fit against brand memory; name the deal-breakers before the comforts.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- A judged shortlist with rules, culture and risks per instance
- The recommendation and the deal-breakers
- What to watch in the first month

## Example

Instance A: pottery niche, rules enforced, two admins, donation funded, local timeline busy at breakfast. Risk: small, so federated reach depends on boosts. Fit: strong, if we post like neighbours, not a shop window.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Choosing by size alone buys a crowd, not a neighbourhood.
- Rules nobody enforces are decoration; read the local timeline.
- A blocklist you never looked at decides your audience for you.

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
