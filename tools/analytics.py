#!/usr/bin/env python3
"""Read your own Mastodon counts back as decisions.

Input TSV with header: surface, type, favourites, boosts, replies, follows, and optionally score (the draft score you kept).
Answers which surfaces and types earn conversation, and whether
higher draft scores paid off for you. No benchmark inside; your
rows compared to each other.

Usage: python3 tools/analytics.py history.tsv
Exit code: 0, or 2 on bad input.
"""
import csv
import statistics
import sys
from collections import defaultdict


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    out = []
    for r in rows:
        try:
            out.append({
                "surface": r.get("surface", "?"),
                "type": r.get("type", "?"),
                "favourites": float(r["favourites"]),
                "boosts": float(r.get("boosts") or 0),
                "replies": float(r.get("replies") or 0),
                "follows": float(r.get("follows") or 0),
                "score": float(r["score"]) if r.get("score") else None,
            })
        except (KeyError, TypeError, ValueError):
            continue
    return out


def group_report(rows, key):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    print("By %s:" % key)
    for name, g in sorted(groups.items()):
        favourites = sum(x["favourites"] for x in g)
        conv = sum(x["replies"] + x["boosts"] for x in g)
        rate = conv / max(favourites, 1.0) * 100
        note = "  (small sample)" if len(g) < 5 else ""
        print("  %-14s %3d posts  %6.1f replies+boosts per 100 favourites  "
              "follows %g%s" % (name, len(g), rate,
                                 sum(x["follows"] for x in g), note))


def main(argv=None):
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    rows = load(args[0])
    if not rows:
        print("No usable rows. Header: surface, type, favourites, boosts, "
              "replies, follows[, score] (tab separated).")
        return 2
    print("%d posts counted by hand." % len(rows))
    group_report(rows, "surface")
    group_report(rows, "type")
    scored = [r for r in rows if r["score"] is not None]
    if len(scored) >= 6:
        med = statistics.median(r["score"] for r in scored)
        hi = [r for r in scored if r["score"] >= med]
        lo = [r for r in scored if r["score"] < med]
        def rate(g):
            return (sum(x["replies"] + x["boosts"] for x in g)
                    / max(sum(x["favourites"] for x in g), 1.0) * 100)
        print("Score versus outcome: drafts at or above your median "
              "score %.0f earned %.1f replies+boosts per 100 favourites; "
              "below it, %.1f." % (med, rate(hi), rate(lo)))
        if rate(hi) <= rate(lo):
            print("Scores are not tracking outcomes for you yet; "
                  "review the criteria in dimensions.json.")
    else:
        print("Too few scored drafts to read score versus outcome; "
              "keep receipts and recount.")
    print("No benchmark inside; your rows compared to each other.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
