<p align="center">
  <img src="assets/mastmind.png" alt="MastMind - Mastodon intelligence &amp; agent skills" width="100%">
</p>

# MastMind

**Mastodon intelligence & agent skills.**

A Mastodon toolkit that scores what it produces. Not a generator
that hands you a post - a set of skills that hand you a draft,
the scores that say where it is weak, and the one thing to fix
next. Built for a federation of neighbourhoods: instances with
their own rules and culture, chronological timelines, hashtags
as the discovery road, content warnings and alt text as
courtesy, and boosts as curation with your name attached.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another
prompt collection.

### Brand Memory

11 files in `shared/brand-memory/` hold whose account this is,
which instance is home and why, what always gets a content
warning, who may be pictured or boosted, what stays free, what
may never be claimed, and what your best and worst posts looked
like.

Every skill reads them. The result is that no skill ever asks
"whose account is this?" twice, and a post, a thread and a
welcome sound like the same neighbours. Consent and the CW
habit live in one place, so neither is improvised.

### The Intelligence Layer

Work is scored on **7 independent dimensions** - Clarity,
Conversation, Discovery, Community, Courtesy, Brand,
Conversion - each broken into weighted components. Discovery
and Courtesy are this platform's disciplines: hashtags are the
only road to strangers, and CW plus alt text are why neighbours
keep you unmuted. A post over the instance limit, an image
without alt text, a hashtag wall, sensitive material without a
content warning, follow-for-follow bait, a scam pattern, or
undisclosed sponsored content fails validation outright; it is
not averaged away.

Every score comes with the weakest component named, a concrete
fix for it, and a revised version of that one component. Not a
total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and
you can edit them. The score is only as good as the criteria
behind it.

Around that sit 5 more specs, one per layer -
`intelligence/hooks/`, `intelligence/retention/`,
`intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what the first line must carry,
why neighbours keep an account unmuted, how an account is found
without a central algorithm, which signals a team can observe
by hand, and how to read counts without inventing benchmarks.

### It reads your own numbers back

3 tools take the tables you fill in by hand and give them back as
a decision. `analytics.py` reads your history - surface, type,
favourites, boosts, replies, follows - and answers which
surfaces earn conversation, and whether higher draft scores
actually paid off **for you**. `swipe.py` ranks collected posts
by replies plus boosts per 100 favourites, with raw counts
beside every winner and small samples named as small.
`trend_analyzer.py` ranks topics, hashtags and formats you
observed against interest, growth, competition, pillar fit and
decay.

None has a benchmark in it, because there is no published
benchmark for a healthy account in your neighbourhood. They
compare your rows to each other and tell you when the sample is
too small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation,
Scoring, Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring
stage is not optional and the validation stage can fail a draft -
including a post over the limit, an image without alt text, a
hashtag wall, or undisclosed sponsored content.

---

## Install

```bash
/plugin marketplace add serayudigital/mastmind
/plugin install mastmind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/mastmind
```

Then set up your brand memory - ten minutes, and it is the
difference between drafts you post and drafts you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled
file is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `ma-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `ma-post` | Write a single post inside the instance limit that lands one idea and invites a real reply. |
| `ma-thread` | Build a numbered thread where every post earns the next and survives being boosted alone. |
| `ma-cw` | Decide and write content warnings as courtesy, with a summary that tells the truth. |
| `ma-visual` | Images and video with alt text and sensitive marking as finished parts of the post. |
| `ma-boost` | Boost as curation: share neighbours' posts with your name attached and credit intact. |
| `ma-repurpose` | Turn one honest piece of work into post and thread versions without faking spontaneity. |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `ma-instance` | Choose, judge or leave an instance: rules, admins, local culture, federation posture. |
| `ma-plan` | Build a plan sized to real hours: pillars, rhythm, hashtags to serve, stop list. |
| `ma-hashtag` | Hashtag craft as the discovery road: choosing, CamelCase, tending a tag. |
| `ma-research` | Learn what your niche wants from material you collect yourself, counted by hand. |
| `ma-fediverse` | Federation literacy: how posts travel, visibility, defederation, honest reach. |

### Engagement

| Skill | What it does |
| --- | --- |
| `ma-reply` | Reply like a neighbour: adding, asking, crediting, and knowing when to stop. |
| `ma-community` | Tend a warm niche and local timeline: rituals, welcomes, norms stated kindly. |
| `ma-welcome` | Onboard newcomers: introduction posts, first follows, first hashtags, first norms. |
| `ma-moderation` | Moderation as housekeeping: mute, block, filters, reports, instance blocklists. |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `ma-human` | The AI-fingerprint pass: posts and replies written like the person behind the account. |
| `ma-profile` | Audit the profile as the front door: avatar, header, bio, fields, pinned posts. |
| `ma-migration` | Move an account between instances without losing the neighbourhood. |
| `ma-safety` | Protect the account: two-factor, impersonation across instances, scam patterns. |
| `ma-audit` | Audit the whole Mastodon presence from your own counts and eyes. |
| `ma-analytics` | Read your own counts back as decisions: favourites, boosts, replies, follows. |
| `ma-experiment` | Design one-variable experiments judged on your own baseline. |
| `ma-offer` | Make an offer as an honest invitation, disclosure inside, free line kept. |

---

## The tools

All local, all Python, no network, no API key. They run on your
machine and the data never leaves it. 9 Python tools:

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type post --keywords "kiln,friday"

# opening lines, ranked for the first line
python3 tools/hookscore.py openers.txt --keywords "kiln friday"

# the draft checks: 500 characters, alt text, CW, hashtags, disclosure
python3 tools/caption_linter.py draft.txt --keywords "kiln friday"
python3 tools/caption_linter.py offer.txt --ad

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# thread sequence and ritual shape checks
python3 tools/beats.py thread.txt

# collected posts, ranked by conversation per 100 favourites
python3 tools/swipe.py captured.tsv

# your own history, read back
python3 tools/analytics.py history.tsv

# topics and hashtags you observed, ranked with decay
python3 tools/trend_analyzer.py observed.tsv
```

`content_scorer.py` exits non-zero when a draft trips a FAIL
override - an unfilled placeholder, a prohibited claim, a scam
pattern, a post over 500 characters, an image without alt text,
a hashtag wall, sensitive material without a content warning,
follow or boost bait, a clickbait opening, or sponsored content
without disclosure. That makes it usable as a gate, not just a
report.

---

## Tests

```bash
python tests/test_tools.py
```

Tests over the 9 tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill
names exists, every `intelligence/` layer has a spec, and the
FAIL overrides actually fail. No dependencies beyond the
standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates
  quality against written criteria. The tools are checklists with
  weights: they are good at killing bait and posts without alt
  text, and they cannot tell you which of two good threads wins.
  Nothing that reads text can, because that is decided by
  neighbours and the instances they live on.
- **It does not fabricate.** No invented follower, favourite or
  sales counts under your name. Not even as a placeholder that
  looks plausible. If a number is needed and you did not supply
  it, the draft ships with `{{your number}}` in it and a flag.
- **It does not scrape Mastodon.** No scraping, no harvested
  handles, no reading followers-only posts as data. The research
  skills work from replies, counts and notes you collect
  yourself, in rooms you belong to, with consent where needed.
- **It does not post or automate.** It produces drafts, plans
  and scores. You post under your own account, through your
  instance.
- **It does not bait.** No follow-for-follow, no hashtag
  stuffing, no engagement farming, no dunk screenshots. Growth
  here means neighbours who stay and reply.
- **It does not promise a result.** It measures, and it tells you
  what it measured.

---

## Repository layout

```
serayudigital/mastmind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + ma-core as the orchestrator
│   ├── ma-core/                 the orchestrator
│   ├── ma-post/    ma-thread/   ma-cw/       ma-visual/
│   ├── ma-instance/ ma-hashtag/ ma-boost/   ma-welcome/
│   ├── ma-reply/   ma-community/ ma-migration/ ma-safety/
│   └── ...                      one folder per skill, each with SKILL.md
├── shared/
│   ├── brand-memory/            11 files every skill reads
│   ├── guidelines/              platform facts and writing rules
│   ├── knowledge/               openings, profile rubric, slop lexicon
│   ├── templates/               brief, opening bank, output receipt
│   └── state/                   runtime output, not versioned
├── intelligence/
│   ├── scoring/                 the seven dimensions, editable
│   ├── hooks/  retention/  seo/
│   └── trends/  performance/    one spec per layer
├── tools/                       9 local Python tools
└── tests/                       standard library only
```

---

## License

MIT. See [LICENSE](LICENSE).

---

Developed by Serayu Digital

Smarter Agents. Better Social Media.
