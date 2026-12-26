#!/usr/bin/env python3
"""Flag AI-fingerprint patterns in a Mastodon draft.

Reads shared/knowledge/slop.json phrases, announcement grammar,
uniform sentence lengths and hashtag walls. It flags patterns;
the person decides. It does not prove anything was AI-written.

Usage: python3 tools/detector.py draft.txt
Exit code: 0, or 2 on no input.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")
ANNOUNCE = ("thrilled to announce", "excited to share",
            "humbled and honored", "big things coming",
            "stay tuned", "more soon")


def detect(text):
    low = text.lower()
    flags = []
    phrases = []
    if os.path.exists(SLOP):
        phrases = json.load(open(SLOP, encoding="utf-8"))["phrases"]
    for p in phrases:
        if p in low:
            flags.append("slop phrase: " + p)
    for a in ANNOUNCE:
        if a in low:
            flags.append("announcement grammar: " + a)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) >= 4 and max(lengths) - min(lengths) <= 3:
        flags.append("uniform sentence lengths (%s words)"
                     % ", ".join(str(x) for x in lengths))
    if len(re.findall(r"#\w+", text)) > 3:
        flags.append("hashtag wall")
    if not re.search(r"\d", text) and len(text.split()) > 40:
        flags.append("no counted number in a long draft")
    exclamations = text.count("!")
    if exclamations >= 3:
        flags.append("%d exclamation marks" % exclamations)
    return flags


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = sys.stdin.read() if args[0] == "-" else \
        open(args[0], encoding="utf-8").read()
    if not text.strip():
        print("No draft text.", file=sys.stderr)
        return 2
    flags = detect(text)
    if flags:
        for f in flags:
            print("FLAG: " + f)
        print("%d pattern(s) flagged. Patterns, not proof; "
              "the person decides." % len(flags))
    else:
        print("No AI-fingerprint patterns flagged.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
