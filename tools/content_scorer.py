#!/usr/bin/env python3
"""The seven-dimension score for a Mastodon draft.

Dimensions and weights live in intelligence/scoring/dimensions.json
and are editable. Brand checks read the machine-readable lines in
shared/brand-memory/voice.md and prohibited-claims.md.

Draft convention: the first line is the first line a reader sees.
Thread posts are separated by a line containing only --- and each
post must fit 500 characters (the usual instance limit). Optional lines "Surface: thread",
"Niche: potters", "Link: url", "Image: description",
"Alt: alt text", "CW: summary", "Visibility: public" and
"Disclosure: ..." are read as those parts;
the rest is the body.

Scores estimate quality against written criteria. They do not
predict favourites, boosts, or growth.

Usage:
    python3 tools/content_scorer.py draft.txt --type post --keywords "kiln,friday"
    python3 tools/content_scorer.py draft.txt --json

Exit code: 1 when a FAIL override trips, 0 otherwise, 2 on no input.
That makes it usable as a gate, not just a report.
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DIMS = os.path.join(REPO, "intelligence", "scoring", "dimensions.json")
DEFAULT_BRAND = os.path.join(REPO, "shared", "brand-memory")
TYPES = ["post", "thread", "boost", "instance", "hashtag", "profile",
         "welcome", "offer", "generic"]
POST_LIMIT = 500

FIXES = {
    "first_line": "Open on the idea itself, no warm-up or announcement grammar.",
    "one_idea": "One idea per post; split the second idea into its own post.",
    "concrete": "Add concrete nouns and a counted number the team can stand behind.",
    "brevity_500": "Cut to inside 500 characters with room to breathe.",
    "reply_invite": "Invite one reply a reader can give from experience.",
    "reply_ease": "Make answering cost seconds: a choice, a number, a short story.",
    "generosity": "Give before asking: the log, the lesson, the credit.",
    "thread_coherence": "Make each thread post understandable quoted alone.",
    "hashtag_fit": "Use CamelCase hashtags readers actually follow.",
    "search_words": "Use the plain words readers search, in the first line.",
    "boost_context": "Boost and link with credit and context intact.",
    "hashtag_restraint": "A few hashtags, never a wall.",
    "instance_fit": "Write for the home instance culture and rules.",
    "credit": "Credit and consent people pictured or boosted.",
    "welcome": "Let a newcomer reply without feeling tested.",
    "federation_honesty": "Describe visibility and reach as they really are.",
    "cw_courtesy": "Fold heavy, spoiler or long material behind a clear CW.",
    "scam_defence": "Refuse password and app-password requests and warn by name.",
    "alt_text": "Describe every image; mark sensitive media sensitive.",
    "visibility_choice": "Choose public, unlisted or followers-only on purpose.",
        "voice": "Sound like the people in voice.md, not an announcement.",
    "recognizability": "Add the detail only this account would include.",
    "consistency": "Make profile, posts and pinned thread tell one story.",
    "restraint": "Value first; help even when nothing is being sold.",
    "offer_clarity": "Say what is offered, for whom, at what honest price or effort.",
    "free_line": "Keep the free rhythm whole; offers must be additional.",
    "path": "One clear next step, no dark patterns.",
    "support": "Name support and refund paths staffed by a reachable person.",
}

CLICKBAIT = ("you won't believe", "you wont believe", "this one trick",
             "mind blown", "shocking", "secret they",
             "what happened next", "wait for it", "huge announcement",
             "big things coming", "don't miss out", "dont miss out",
             "grab yours now", "thrilled to announce")
SCAM = ("send me the code", "send the code", "verification code",
        "login code", "send your password", "login code please",
        "send your login code", "verify your account here",
        "you have won", "claim your prize", "double your money",
        "double your crypto", "gift card payment", "seed phrase",
        "free followers")
BAIT = ("follow for follow", "f4f", "follow back", "favourite for favourite",
        "boost for boost", "boost me and I boost you",
        "tag 5 friends",
        "comment to enter", "follow everyone who")
WARMUP = ("hey guys", "hello everyone", "welcome back", "hi everyone",
          "so today", "thread:", "a thread", "excited to share")
ACTION_WORDS = ("reply", "choose", "pick", "vote", "answer", "check",
                "open", "tell me", "join", "save", "share yours",
                "what do you", "how do you")
DATE_WORDS = ("monday", "tuesday", "wednesday", "thursday", "friday",
              "saturday", "sunday", "tomorrow", "tonight", "today",
              "weekly", "every week")
CONCRETE = (r"\b(post|thread|instance|hashtag|boost|kiln|"
            r"studio|shelf|mug|glaze|firing|log|reply|friday|"
            r"morning|template|workbook)\b")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "partner post", "paid partnership",
              "our own product", "my own product")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code", "gifted by",
                  "buy now", "order now", "shop now")
NICHE_WORDS = ("potters", "niche", "instance", "hashtag", "newcomers",
               "neighbours", "neighbors", "community", "readers")
CONSENT_WORDS = ("consent", "agreed", "permission", "said yes",
                 "asked first", "can ask out", "removal")
SAFETY_WORDS = ("never ask", "login code", "only account",
                "report it", "content warning", "cw:", "alt text",
                "unlisted", "followers-only")


def read_input(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_brand(brand_dir):
    out = {"never": [], "prohibited": []}

    def grab(fname, label, key):
        path = os.path.join(brand_dir, fname)
        if not os.path.exists(path):
            return
        for line in open(path, encoding="utf-8"):
            if label in line:
                m = re.search(r"`([^`]*)`", line)
                if m and "{{" not in m.group(1):
                    out[key] = [x.strip().lower() for x in
                                m.group(1).split(",") if x.strip()]

    grab("voice.md", "Words I would never say out loud", "never")
    grab("prohibited-claims.md", "Prohibited phrases", "prohibited")
    return out


def parse_draft(text):
    lines = [l.rstrip() for l in text.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    meta = {"surface": "", "niche": "", "link": "", "image": "",
            "alt": "", "disclosure": "", "cw": "", "visibility": ""}
    body_lines = []
    for line in lines[1:]:
        m = re.match(r"(Surface|Niche|Link|Image|Alt|Disclosure|CW|Visibility):\s*(.*)",
                     line.strip(), re.I)
        if m:
            meta[m.group(1).lower()] = m.group(2).strip()
        else:
            body_lines.append(line)
    body = "\n".join(body_lines).strip()
    posts = [p.strip() for p in re.split(r"(?m)^---\s*$", text.strip())
             if p.strip()]
    return title, meta, body, posts


def clamp(x):
    return max(0.0, min(100.0, x))


def component_scores(title, meta, body, posts, full, keywords, brand):
    low = full.lower()
    tlow = title.lower()
    words = re.findall(r"[A-Za-z']+", full)
    hashtags = re.findall(r"#\w+", full)
    has_q = "?" in full
    has_num = bool(re.search(r"\d", full))
    concrete = len(re.findall(CONCRETE, low))
    kw_hits = sum(1 for k in keywords if k and k in low)
    def clean_len(p):
        return len(re.sub(
            r"(?im)^(Surface|Niche|Link|Image|Alt|Disclosure|CW|Visibility):.*$",
            "", p).strip())
    longest = max((clean_len(p) for p in posts), default=len(title))
    s = {}

    s["first_line"] = clamp(
        45 + (20 if 4 <= len(title.split()) <= 22 else 0)
        + (15 if concrete else 0) + (10 if has_num or has_q else 0)
        - (35 if any(w in tlow for w in WARMUP) else 0)
        - (40 if any(c in tlow for c in CLICKBAIT) else 0))
    s["one_idea"] = clamp(80 - max(0, len(words) - 90) * 0.4
                          - (20 if full.count("http") > 2 else 0))
    s["concrete"] = clamp(35 + concrete * 12 + (20 if has_num else 0)
                          + kw_hits * 8)
    s["brevity_500"] = clamp(100 - max(0, longest - 420) * 0.5)
    s["reply_invite"] = clamp(30 + (45 if has_q else 0)
                              + (20 if any(a in low for a in ACTION_WORDS) else 0))
    s["reply_ease"] = clamp(45 + (30 if has_q else 0)
                            + (15 if any(w in low for w in
                                         ("or", "choose", "pick")) else 0))
    s["generosity"] = clamp(45 + (25 if any(w in low for w in
                                            ("free", "log", "template",
                                             "credit", "thanks")) else 0)
                            + (15 if "http" in low else 0))
    s["thread_coherence"] = clamp(
        60 + (20 if len(posts) > 1 else 10)
        - sum(10 for p in posts if len(p.split()) < 4))
    s["hashtag_fit"] = clamp(40 + (35 if meta["niche"] or
                                any(w in low for w in NICHE_WORDS) else 0)
                          + kw_hits * 8)
    s["search_words"] = clamp(40 + kw_hits * 18 + concrete * 6)
    s["boost_context"] = clamp(50 + (25 if any(w in low for w in
                                               ("credit", "via", "from",
                                                "original")) else 0)
                               + (15 if "http" in low else 0))
    s["hashtag_restraint"] = clamp(95 - max(0, len(hashtags) - 3) * 18)
    camel = sum(1 for h in hashtags if re.search(r"[a-z][A-Z]", h))
    s["hashtag_fit"] = clamp(s["hashtag_fit"] + camel * 6 - max(0, len(hashtags) - 3) * 10)
    s["instance_fit"] = clamp(40 + (35 if meta["niche"] or
                                 any(w in low for w in NICHE_WORDS) else 0)
                           + concrete * 5)
    s["credit"] = clamp(45 + (35 if any(w in low for w in CONSENT_WORDS
                                        + ("credit",)) else 0))
    s["welcome"] = clamp(45 + (30 if any(w in low for w in
                                         ("welcome", "newcomer", "new here",
                                          "join")) else 0)
                         + (15 if has_q else 0))
    s["federation_honesty"] = clamp(
        55 + (25 if any(w in low for w in ("public", "unlisted", "followers-only",
                                           "federat", "instance")) else 0))
    s["cw_courtesy"] = clamp(
        55 + (35 if meta["cw"] or low.startswith("cw:") else 0)
        - (30 if any(w in low for w in ("spoiler", "sensitive:"))
           and not meta["cw"] and "cw:" not in low else 0))
    s["scam_defence"] = clamp(
        55 + (35 if "never ask" in low else 0)
        - (60 if any(x in low for x in SCAM)
           and "never ask" not in low else 0))
    s["alt_text"] = clamp(
        90 if meta["alt"] else 70 if not meta["image"] else 15)
    s["visibility_choice"] = clamp(
        55 + (35 if meta["visibility"] or any(w in low for w in
              ("unlisted", "followers-only", "public post")) else 0))
    never_hits = sum(1 for w in brand["never"] if w in low)
    s["voice"] = clamp(75 - never_hits * 25
                       - (20 if any(w in tlow for w in WARMUP) else 0))
    s["recognizability"] = clamp(40 + concrete * 10 + kw_hits * 8)
    s["consistency"] = clamp(60 + (20 if any(d in low for d in DATE_WORDS)
                                   else 0))
    s["restraint"] = clamp(70 - (25 if any(w in low for w in
                                           ("buy now", "limited time",
                                            "hurry")) else 0)
                           + (15 if "free" in low else 0))
    s["offer_clarity"] = clamp(
        40 + (25 if has_num else 0)
        + (20 if any(w in low for w in ("price", "priced", "free",
                                        "pages", "includes")) else 0))
    s["free_line"] = clamp(50 + (40 if "free" in low else 0))
    s["path"] = clamp(50 + (25 if "http" in low or meta["link"] else 0)
                      + (15 if any(a in low for a in ACTION_WORDS) else 0))
    s["support"] = clamp(45 + (35 if any(w in low for w in
                                         ("refund", "support", "reply here",
                                          "message us", "email")) else 0))
    return s


def fail_overrides(title, meta, body, posts, full, brand):
    low = full.lower()
    fails = []
    if "{{" in full and "}}" in full:
        fails.append("unfilled placeholder")
    for p in brand["prohibited"]:
        if p in low:
            fails.append("prohibited phrase: " + p)
    if any(x in low for x in SCAM) and "never ask" not in low:
        fails.append("scam pattern")
    if any(b in low for b in BAIT):
        fails.append("follow or boost bait")
    if any(c in title.lower() for c in CLICKBAIT):
        fails.append("clickbait opening")
    for i, p in enumerate(posts):
        clean = re.sub(r"(?im)^(Surface|Niche|Link|Image|Alt|Disclosure|CW|Visibility):.*$",
                       "", p).strip()
        if len(clean) > POST_LIMIT:
            fails.append("post %d over 500 characters (%d)"
                         % (i + 1, len(clean)))
    if meta["image"] and not meta["alt"]:
        fails.append("image without alt text")
    if len(re.findall(r"#\w+", full)) > 5:
        fails.append("hashtag wall (%d hashtags)" % len(re.findall(r"#\w+", full)))
    if ("spoiler" in low or "[sensitive]" in low) and not meta["cw"] and "cw:" not in low:
        fails.append("sensitive material without a content warning")
    sponsored = any(h in low for h in SPONSORED_HINT)
    disclosed = bool(meta["disclosure"]) or any(d in low for d in DISCLOSURE)
    if sponsored and not disclosed:
        fails.append("sponsored content without disclosure")
    return fails


def score(text, dtype, keywords, dims, brand):
    title, meta, body, posts = parse_draft(text)
    comp = component_scores(title, meta, body, posts, text, keywords, brand)
    fails = fail_overrides(title, meta, body, posts, text, brand)
    dim_out = []
    total = 0.0
    weakest = None
    for d in dims["dimensions"]:
        dscore = 0.0
        comps = []
        for c in d["components"]:
            val = comp.get(c["id"], 50.0)
            dscore += val * c["weight"] / 100.0
            comps.append({"id": c["id"], "score": round(val, 1),
                          "weight": c["weight"]})
            if weakest is None or val < weakest[1]:
                weakest = (c["id"], val, d["name"])
        total += dscore * d["weight"] / 100.0
        dim_out.append({"id": d["id"], "name": d["name"],
                        "weight": d["weight"], "score": round(dscore, 1),
                        "components": comps})
    band = ("FAIL" if fails else "STRONG" if total >= 80 else
            "SOLID" if total >= 65 else "WEAK" if total >= 50 else "POOR")
    return {"type": dtype, "total": round(total, 1), "band": band,
            "fails": fails, "dimensions": dim_out,
            "weakest": {"component": weakest[0],
                        "score": round(weakest[1], 1),
                        "dimension": weakest[2],
                        "fix": FIXES.get(weakest[0], "")}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft", nargs="?", default="-")
    ap.add_argument("--type", default="post", choices=TYPES)
    ap.add_argument("--keywords", default="")
    ap.add_argument("--dimensions", default=DEFAULT_DIMS)
    ap.add_argument("--brand-dir", default=DEFAULT_BRAND)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    text = read_input(args.draft)
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    dims = json.load(open(args.dimensions, encoding="utf-8"))
    brand = parse_brand(args.brand_dir)
    keywords = [k.strip().lower() for k in
                re.split(r"[,\s]+", args.keywords) if k.strip()]
    result = score(text, args.type, keywords, dims, brand)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("MastMind score: %.1f %s (type: %s)"
              % (result["total"], result["band"], result["type"]))
        for f in result["fails"]:
            print("FAIL: " + f)
        for d in result["dimensions"]:
            print("  %-14s %5.1f  (weight %d)"
                  % (d["name"], d["score"], d["weight"]))
        w = result["weakest"]
        print("Weakest: %s %.1f in %s" % (w["component"], w["score"],
                                          w["dimension"]))
        print("Fix: " + w["fix"])
        print("Scores estimate quality against written criteria; "
              "they do not predict favourites, boosts or growth.")
    return 1 if result["fails"] else 0


if __name__ == "__main__":
    sys.exit(main())
