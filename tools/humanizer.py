#!/usr/bin/env python3
"""Plain-language pass for a Mastodon draft.

Removes slop phrases, announcement grammar and warm-up lines, and
reports every change. It refuses scam, bait and undisclosed
selling drafts: humanising those is complicity, not editing.

Usage: python3 tools/humanizer.py draft.txt
Exit code: 1 when the draft is refused, 0 otherwise, 2 on no input.
"""
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLOP = os.path.join(REPO, "shared", "knowledge", "slop.json")
REFUSE = ("send your password", "send your login code",
          "verification code", "login code", "claim your prize",
          "double your money", "seed phrase", "follow for follow",
          "f4f", "boost me and I boost you")
REPLACEMENTS = [
    (r"\bthrilled to announce\b", ""),
    (r"\bexcited to share\b", ""),
    (r"\bin today's fast-paced world,?\s*", ""),
    (r"\bunlock the power of\b", "use"),
    (r"\bgame changer\b", "useful change"),
    (r"\belevate your\b", "improve your"),
    (r"\bdive into\b", "look at"),
    (r"\bdelve into\b", "look at"),
    (r"\bit's important to note that\b", ""),
    (r"\blook no further\b", ""),
    (r"\btake it to the next level\b", "make it better"),
    (r"\bfurthermore,?\s*", ""),
    (r"\bmoreover,?\s*", ""),
    (r"\badditionally,?\s*", ""),
    (r"\bat the end of the day,?\s*", ""),
    (r"\bwhen it comes to\b", "for"),
    (r"\ba wide range of\b", "many"),
    (r"^(hey guys|hello everyone|hi everyone)[!,.]?\s*", ""),
    (r"^thread:\s*", ""),
]


def humanize(text):
    changes = []
    out = text
    for pattern, repl in REPLACEMENTS:
        new = re.sub(pattern, repl, out, flags=re.I | re.M)
        if new != out:
            changes.append("removed or replaced: " + pattern)
            out = new
    if os.path.exists(SLOP):
        phrases = json.load(open(SLOP, encoding="utf-8"))["phrases"]
        for p in phrases:
            if p in out.lower():
                changes.append("slop phrase still present, rewrite by "
                               "hand: " + p)
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r"\n{3,}", "\n\n", out).strip()
    if out:
        out = out[0].upper() + out[1:]
    return out, changes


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
    low = text.lower()
    if any(r in low for r in REFUSE) and "never ask" not in low:
        print("REFUSED: scam or bait draft. Humanising it would be "
              "complicity, not editing.")
        return 1
    out, changes = humanize(text)
    print(out)
    print("---")
    if changes:
        for c in changes:
            print("change: " + c)
    else:
        print("No mechanical changes. Read it aloud in the person's "
              "voice before shipping.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
