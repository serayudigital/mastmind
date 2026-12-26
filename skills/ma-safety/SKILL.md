---
name: ma-safety
description: Protect the account: passwords, two-factor, impersonation across instances, scam patterns, incident response. Use for security setup and incidents.
---

# ma-safety

In a federated network, anyone can register a lookalike on another server. Defence is a findable real account, a money safety line followers can check, and calm incident steps.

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

- Current security state: password, two-factor, sessions
- Where the real account is provable: verified fields, pinned post
- Any incident: impersonation, scam messages, lockout

If a required input is missing, ask for it in one batched
question. Do not invent a number, a neighbour, a result or a
credential to fill the hole; ship `{{your number}}` and flag it
instead.

## Workflow

1. Turn on two-factor, unique password, review sessions and authorized apps.
2. Publish the money safety line in bio and a pinned post: what you never ask for.
3. For impersonation: report on both instances with links, warn followers once, plainly.
4. For scam messages: do not engage, report, filter the domain, warn by pattern name.
5. Document the incident privately with dates; review what it taught.

## Output

Return the MastMind shape from
`shared/templates/output-receipt.md`: DRAFT, SCORES with the
weakest component named and fixed, NEXT with the single next
action. For this skill the draft contains:

- Security checklist, done and pending
- Warning post when needed, exact words
- Incident record shape

## Example

Warning: an account on another server is copying our avatar and asking followers for login codes. We never ask for passwords or codes, ever. The real account is the one pinned in our bio. Reported to both instances.

The example shows shape, not numbers to copy. Any figure in a
real draft is the user's own or it is flagged.

## Traps

- Warning posts that repeat the scam link spread it.
- Paying or engaging a scammer to 'test' them is how accounts fall.
- Security advice without two-factor turned on is theatre.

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
