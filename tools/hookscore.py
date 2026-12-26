#!/usr/bin/env python3
"""Rank opening lines for a Mastodon post or thread.

One opening per line. Families come from shared/knowledge/hooks.json
shapes: plain-observation, question, number, confession,
link-with-context. Scores estimate opening quality against written
criteria; they do not predict favourites or replies.

Usage: python3 tools/hookscore.py openers.txt --keywords "kiln friday"
Exit code: 0, or 2 on no input.
"""
import argparse
import re
import sys

CLICKBAIT = ("you won't believe", "you wont believe", "wait for it",
             "mind blown", "shocking", "secret they", "huge announcement",
             "big things coming", "don't miss out", "dont miss out",
             "thrilled to announce", "excited to share")
WARMUP = ("hey guys", "hello everyone", "welcome back", "hi everyone",
          "so today", "thread:", "a thread")
CONCRETE = (r"\b(post|thread|instance|hashtag|kiln|studio|shelf|mug|"
            r"glaze|firing|log|reply|friday|morning|template)\b")


def family(line):
    low = line.lower()
    if "http" in low:
        return "link-with-context"
    if "?" in line:
        return "question"
    if re.search(r"\d", line):
        return "number"
    if any(x in low for x in ("wrong", "failed", "cracked", "broke",
                              "mistake", "sorry", "priced")):
        return "confession"
    return "plain-observation"


def score_line(line, keywords):
    low = line.lower()
    words = re.findall(r"[A-Za-z']+", line)
    score = 50
    reasons = []
    if 5 <= len(words) <= 22:
        score += 18
        reasons.append("readable in one glance")
    elif len(words) > 34:
        score -= 18
        reasons.append("too long for a first line")
    if len(line) > 500:
        score -= 30
        reasons.append("over the 500 character post limit")
    if re.search(CONCRETE, low):
        score += 14
        reasons.append("concrete noun a niche reader recognises")
    if re.search(r"\d", line):
        score += 10
        reasons.append("counted number")
    if "?" in line:
        score += 8
        reasons.append("reply invited")
    for k in keywords:
        if k and k in low:
            score += 6
            reasons.append("search word: " + k)
    if any(w in low for w in WARMUP):
        score -= 28
        reasons.append("warm-up before the idea")
    if any(c in low for c in CLICKBAIT):
        score -= 38
        reasons.append("clickbait or announcement grammar")
    if line.count("#") > 2:
        score -= 12
        reasons.append("hashtag wall")
    return max(0, min(100, score)), reasons


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("openers", nargs="?", default="-")
    ap.add_argument("--keywords", default="")
    args = ap.parse_args(argv)
    text = sys.stdin.read() if args.openers == "-" else \
        open(args.openers, encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    if not lines:
        print("No opening lines.", file=sys.stderr)
        return 2
    keywords = [k.lower() for k in re.split(r"[,\s]+", args.keywords)
                if k.strip()]
    ranked = sorted(((score_line(l, keywords), l) for l in lines),
                    key=lambda x: -x[0][0])
    for (score, reasons), line in ranked:
        print("%3d  [%s] %s" % (score, family(line), line))
        if reasons:
            print("     " + "; ".join(reasons))
    print("Scores estimate opening quality; they do not predict "
          "favourites or replies.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
