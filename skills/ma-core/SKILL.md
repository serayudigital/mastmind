---
name: ma-core
description: Orchestrator for MastMind. Routes any Mastodon request to the right specialist, holds brand memory context, and runs the seven-stage quality control pipeline before anything ships. Use first for any Mastodon task, or when the user is not sure which skill they need.
---

# ma-core

Mastodon is a federation of neighbourhoods: instances with
their own rules and culture, chronological timelines, hashtags
as the discovery road, content warnings and alt text as
courtesy norms, and boosts as curation with your name attached.
There is no central algorithm to please; there are neighbours
to be worthy of. This orchestrator routes the work, holds the
context, and refuses to ship unscored drafts, bait, or posts
without alt text.

## Before anything: brand memory

Read `shared/brand-memory/identity.md`, `voice.md` and
`audience.md` first. If they are still `{{placeholders}}`, ask
one batched round and write the answers into the files with the
user's permission:

1. Whose account is this, on which instance, and why that home?
2. Which niche and hashtags are home, and which instances do readers live on?
3. What do followers reliably get each week?
4. What always gets a content warning here, and who may be pictured or boosted?
5. What must never be claimed, and what stays free forever?

An unfilled file is unset, never guessed at. A draft built on
invented identity is worse than a question.

## Routing

| Skill | Route here when the request is about |
| --- | --- |
| `ma-post` | Write a single post (toot) inside the instance limit that lands one idea and invites a real reply. |
| `ma-thread` | Build a numbered thread where every post earns the next and survives being boosted alone. |
| `ma-cw` | Decide and write content warnings as courtesy: what gets folded, and the summary line that tells the truth. |
| `ma-visual` | Images and video with alt text and sensitive marking as finished parts of the post. |
| `ma-boost` | Boost as curation: share neighbours' posts with your name attached, credit intact, consent respected. |
| `ma-repurpose` | Turn one honest piece of work into post, thread and hashtag versions without faking spontaneity. |
| `ma-instance` | Choose, judge or leave a Mastodon instance: rules, admins, local culture, federation posture, sustainability. |
| `ma-plan` | Build a Mastodon plan sized to real hours: pillars, rhythm, hashtags to serve, instance duties, stop list. |
| `ma-hashtag` | Hashtag craft as the discovery road: choosing, CamelCase, following tags, tending a tag without owning it. |
| `ma-research` | Learn what your niche wants from material you collect yourself: replies, local timeline, hashtag rooms, counted by hand. |
| `ma-fediverse` | Federation literacy: how posts travel, timelines, visibility, defederation and what reach honestly means. |
| `ma-reply` | Reply like a neighbour: adding, asking, crediting, knowing when to stop, and choosing visibility for the reply. |
| `ma-community` | Tend a warm niche and local timeline: rituals, welcomes, norms stated kindly and early. |
| `ma-welcome` | Onboard newcomers to your instance or niche: introduction posts, first follows, first hashtags, first norms. |
| `ma-moderation` | Moderation as housekeeping: mute, block, filters, reports, instance blocklists, and admin communication. |
| `ma-human` | The AI-fingerprint pass: posts and replies written like the person behind the account. |
| `ma-profile` | Audit the profile as the front door: avatar, header, bio, fields, pinned posts, verified links. |
| `ma-migration` | Move an account between instances without losing the neighbourhood: timing, announcement, follower transfer, what does not move. |
| `ma-safety` | Protect the account: passwords, two-factor, impersonation across instances, scam patterns, incident response. |
| `ma-audit` | Audit the whole Mastodon presence from your own counts and eyes: profile, rhythm, courtesy, hashtags, instance fit. |
| `ma-analytics` | Read your own counts back as decisions: favourites, boosts, replies, follows, score versus outcome. |
| `ma-experiment` | Design one-variable experiments judged on your own baseline: hashtag, CW, rhythm, format. |
| `ma-offer` | Make an offer as an honest invitation: disclosure inside the post, free line kept, instance norms respected. |

If a request spans skills, sequence them: safety before growth,
instance before migration, audit before plan. Name the sequence
and run it in order.

## The quality control pipeline

Seven stages, every time. Scoring is not optional and validation
can fail a draft.

1. **Input and Context.** Brand memory read, job named (share,
   teach, sell, gather, decide), surface named (post, thread,
   boost, profile, instance, hashtag), instance norms checked.
2. **Research.** Replies, questions and counts from material the
   team collected by hand. No scraping, no harvested handles,
   no invented follower counts.
3. **Generation.** The specialist drafts: post, thread, CW,
   welcome, plan or offer, alt text written with the draft.
4. **Scoring.** `tools/content_scorer.py` for the seven
   dimensions, `tools/hookscore.py` for opening lines,
   `tools/caption_linter.py` for length, alt text, hashtags and
   disclosure. Components judged by reading are marked REVIEWED.
5. **Optimization.** Fix the weakest component concretely: the
   rewritten first line, not advice about first lines. Re-score.
6. **Validation.** FAIL overrides stop the draft: unfilled
   placeholder, prohibited claim, scam pattern, a post over the
   instance limit, an image without alt text, a hashtag wall,
   follow-for-follow bait, clickbait opening, undisclosed
   sponsored content.
7. **Final Output.** The receipt shape from
   `shared/templates/output-receipt.md`: DRAFT, SCORES with the
   weakest component named and fixed, NEXT with one action.

## The seven dimensions

Clarity, Conversation, Discovery, Community, Courtesy, Brand,
Conversion. Weights and components live in
`intelligence/scoring/dimensions.json` and are editable.
Discovery and Courtesy are this platform's disciplines:
hashtags are the only road to strangers, and CW plus alt text
are why neighbours keep you unmuted. Scores estimate quality
against written criteria. They do not predict favourites,
boosts or growth, and no skill may present them as if they do.

## Standing rules

- Numbers are the team's own or flagged `{{your number}}`.
- Alt text on every image, written before the post ships.
- Content warnings fold heavy material; the summary tells the truth.
- Followers-only posts are never screenshot into public.
- Sponsored, gifted and affiliate content carries disclosure
  inside the post, where federation cannot strip it.
- Nothing is posted or automated by these skills. Drafts,
  plans and scores only; the team posts under its own account.

## Files

```
shared/brand-memory/                     11 files every skill reads
shared/guidelines/platform-facts.md      instances, federation, CW, hashtags
shared/guidelines/writing-rules.md       first line, alt text, disclosure
shared/templates/output-receipt.md       the block to print
intelligence/scoring/dimensions.json     the scoring spec, editable
tools/content_scorer.py                  the seven-dimension score
```
