#!/usr/bin/env python3
"""Check a Mastodon thread sequence or ritual shape.

Input: one post or beat per line, optionally "Post 1: ...".
Checks opening promise, repetition, 500 character posts, payoff
and reply invitation. Toolkit quality checks, not platform rules
beyond the post limit.

Usage: python3 tools/beats.py thread.txt
Exit code: 1 when a FAIL check trips, 0 otherwise, 2 on no input.
"""
import re
import sys

PAYOFF = ("done", "result", "survived", "finished", "fixed", "answer",
          "log", "template", "learned")
REPLY = ("?", "reply", "choose", "pick", "vote", "tell me",
         "what do you", "how do you")
BAIT = ("follow for follow", "f4f", "tag 5 friends",
        "boost me and I boost you")


def check(lines):
    text = "\n".join(lines)
    low = text.lower()
    fails, warns = [], []
    if any(b in low for b in BAIT):
        fails.append("follow or boost bait in the sequence")
    if "{{" in text and "}}" in text:
        fails.append("unfilled placeholder")
    for i, line in enumerate(lines):
        clean = re.sub(r"^(Post|Beat)\s*\d+:\s*", "", line, flags=re.I)
        if len(clean) > 500:
            fails.append("post %d over 500 characters (%d)"
                         % (i + 1, len(clean)))
    if len(lines) < 2:
        warns.append("only one post; a thread needs a turn")
    if len(lines) > 10:
        warns.append("%d posts; consider a blog post linked with context"
                     % len(lines))
    first_words = set(re.findall(r"[a-z']+", lines[0].lower()))
    for i in range(1, len(lines)):
        words = set(re.findall(r"[a-z']+", lines[i].lower()))
        if words and len(words & first_words) / max(1, len(words)) > 0.8 \
                and i > 1:
            warns.append("post %d repeats the opening" % (i + 1))
    seen = {}
    for i, line in enumerate(lines):
        key = re.sub(r"[^a-z ]", "", line.lower()).strip()
        if key in seen:
            warns.append("post %d duplicates post %d"
                         % (i + 1, seen[key] + 1))
        seen[key] = i
    if not any(p in lines[-1].lower() for p in PAYOFF):
        warns.append("last post does not visibly pay the opening promise")
    if not any(r in text.lower() for r in REPLY):
        warns.append("no reply invited anywhere in the sequence")
    if lines[0].strip().lower().startswith(("thread", "a thread")):
        warns.append("opening announces a thread instead of promising")
    return fails, warns


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    text = sys.stdin.read() if args[0] == "-" else \
        open(args[0], encoding="utf-8").read()
    lines = [l.strip() for l in text.splitlines() if l.strip()
             and l.strip() != "---"]
    if not lines:
        print("No beats.", file=sys.stderr)
        return 2
    fails, warns = check(lines)
    for f in fails:
        print("FAIL: " + f)
    for w in warns:
        print("WARN: " + w)
    print("%d posts checked" % len(lines))
    print("READY" if not fails else "NOT READY")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
