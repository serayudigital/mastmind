#!/usr/bin/env python3
"""Lint Mastodon post drafts: length, alt text, disclosure, bait.

Draft convention matches content_scorer.py: thread posts separated
by a line with only ---, optional "Image:" and "Alt:" lines.
The 500 character ceiling is the usual instance post limit; the rest are
toolkit quality checks.

Usage:
    python3 tools/caption_linter.py draft.txt --keywords "kiln friday"
    python3 tools/caption_linter.py offer.txt --ad
Exit code: 1 when a FAIL check trips, 0 otherwise, 2 on no input.
"""
import argparse
import re
import sys

POST_LIMIT = 500
BAIT = ("follow for follow", "f4f", "follow back", "favourite for favourite",
        "boost for boost", "boost me and I boost you", "tag 5 friends",
        "comment to enter")
SCAM = ("send your password", "send your login code",
        "verification code", "login code", "claim your prize",
        "double your money", "seed phrase", "free followers")
DISCLOSURE = ("disclosure", "affiliate", "sponsored", "ad:", "#ad",
              "gifted", "paid partnership", "our own product",
              "my own product")
SPONSORED_HINT = ("sponsored", "affiliate link", "use my code",
                  "partner offer", "promo code", "gifted by",
                  "buy now", "order now", "shop now")
CLICKBAIT = ("you won't believe", "wait for it", "mind blown",
             "shocking", "don't miss out", "dont miss out",
             "thrilled to announce")
WARMUP = ("hey guys", "hello everyone", "welcome back", "thread:")


def lint(text, ad_mode, keywords):
    low = text.lower()
    fails, warns = [], []
    if "{{" in text and "}}" in text:
        fails.append("unfilled placeholder")
    if any(b in low for b in BAIT):
        fails.append("follow or boost bait")
    if any(x in low for x in SCAM) and "never ask" not in low:
        fails.append("scam pattern")
    if any(c in low for c in CLICKBAIT):
        fails.append("clickbait or announcement grammar")
    posts = [p.strip() for p in re.split(r"(?m)^---\s*$", text.strip())
             if p.strip()]
    for i, p in enumerate(posts):
        clean = re.sub(r"(?im)^(Surface|Niche|Link|Image|Alt|Disclosure|CW|Visibility):.*$",
                       "", p).strip()
        if len(clean) > POST_LIMIT:
            fails.append("post %d over 500 characters (%d)"
                         % (i + 1, len(clean)))
        elif len(clean) > 470:
            warns.append("post %d is %d characters; tight against the limit"
                         % (i + 1, len(clean)))
    has_image = bool(re.search(r"(?im)^Image:\s*\S", text))
    has_alt = bool(re.search(r"(?im)^Alt:\s*\S", text))
    if has_image and not has_alt:
        fails.append("image without alt text")
    if has_alt:
        alt = re.search(r"(?im)^Alt:\s*(.*)$", text).group(1).strip()
        if len(alt.split()) < 4:
            warns.append("alt text too thin to describe the image")
        if alt.lower().startswith(("image of", "photo of", "picture of")):
            warns.append("alt text starts with a label, not a description")
    sponsored = ad_mode or any(h in low for h in SPONSORED_HINT)
    disclosed = any(d in low for d in DISCLOSURE)
    if sponsored and not disclosed:
        fails.append("sponsored content without disclosure inside the post")
    hashtags = re.findall(r"#\w+", text)
    if len(hashtags) > 5:
        fails.append("hashtag wall (%d hashtags)" % len(hashtags))
    elif len(hashtags) > 3:
        warns.append("%d hashtags; a wall nobody reads" % len(hashtags))
    for tag in hashtags:
        body = tag[1:]
        if len(body) > 8 and body.islower():
            warns.append("hashtag %s is not CamelCase; screen readers stumble" % tag)
    if ("spoiler" in low or "[sensitive]" in low) and "cw:" not in low:
        fails.append("sensitive material without a content warning")
    first = posts[0].splitlines()[0].lower() if posts else ""
    if any(w in first for w in WARMUP):
        warns.append("first line warms up before the idea")
    if "?" not in text:
        warns.append("no reply invited; conversation is the currency")
    for k in keywords:
        if k and k not in low:
            warns.append("search word missing: " + k)
    if text.count("http") > 2:
        warns.append("more than two links; one clear path reads better")
    return fails, warns


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("draft", nargs="?", default="-")
    ap.add_argument("--ad", action="store_true",
                    help="treat the draft as sponsored; disclosure required")
    ap.add_argument("--keywords", default="")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.draft == "-" else \
        open(args.draft, encoding="utf-8").read()
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    keywords = [k.lower() for k in re.split(r"[,\s]+", args.keywords)
                if k.strip()]
    fails, warns = lint(text, args.ad, keywords)
    for f in fails:
        print("FAIL: " + f)
    for w in warns:
        print("WARN: " + w)
    print("READY" if not fails else "NOT READY")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
