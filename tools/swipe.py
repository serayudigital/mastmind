#!/usr/bin/env python3
"""Rank collected Mastodon posts you counted by hand.

Input TSV with header: title, surface, favourites, boosts, replies, follows. Ranks by replies plus boosts per 100 favourites, with
the raw counts beside every winner and small samples named small.
Your rows compared to each other; no benchmark inside.

Usage: python3 tools/swipe.py captured.tsv
Exit code: 0, or 2 on bad input.
"""
import csv
import statistics
import sys

SMALL = 20


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    out = []
    for r in rows:
        try:
            favourites = float(r["favourites"])
            out.append({
                "title": r.get("title", "?"),
                "surface": r.get("surface", "?"),
                "favourites": favourites,
                "boosts": float(r.get("boosts") or 0),
                "replies": float(r.get("replies") or 0),
                "follows": float(r.get("follows") or 0),
            })
        except (KeyError, TypeError, ValueError):
            continue
    return out


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = load(args[0])
    if not rows:
        print("No usable rows. Header: title, surface, favourites, boosts, "
              "replies, follows (tab separated).")
        return 2
    for r in rows:
        base = max(r["favourites"], 1.0)
        r["conversation_rate"] = (r["replies"] + r["boosts"]) / base * 100
    median = statistics.median(r["conversation_rate"] for r in rows)
    rows.sort(key=lambda r: -r["conversation_rate"])
    print("Median conversation rate: %.1f replies+boosts per 100 favourites"
          % median)
    for r in rows:
        note = "  (small sample)" if r["favourites"] < SMALL else ""
        print("%6.1f  %-10s %s  [favourites %g, boosts %g, replies %g, "
              "follows %g]%s"
              % (r["conversation_rate"], r["surface"], r["title"],
                 r["favourites"], r["boosts"], r["replies"], r["follows"], note))
    print("Your rows compared to each other; no benchmark inside. "
          "Replies and boosts are the headline, favourites are weather.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
