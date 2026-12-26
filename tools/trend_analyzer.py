#!/usr/bin/env python3
"""Rank Mastodon topics, feeds or formats you observed by hand.

Input TSV with header: topic, interest, growth, competition,
pillar_fit, decay. Each scored 1 to 5 by you, from observation,
dated in your notes. Ranks by a weighted sum where decay and
competition count against. No scraping, no invented signals.

Usage: python3 tools/trend_analyzer.py observed.tsv
Exit code: 0, or 2 on bad input.
"""
import csv
import sys


def load(path):
    text = sys.stdin.read() if path == "-" else \
        open(path, encoding="utf-8").read()
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    out = []
    for r in rows:
        try:
            vals = {k: float(r[k]) for k in
                    ("interest", "growth", "competition",
                     "pillar_fit", "decay")}
            if any(v < 1 or v > 5 for v in vals.values()):
                continue
            out.append({"topic": r.get("topic", "?"), **vals})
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
        print("No usable rows. Header: topic, interest, growth, "
              "competition, pillar_fit, decay (tab separated, 1 to 5).")
        return 2
    for r in rows:
        r["score"] = (r["interest"] * 3 + r["growth"] * 2
                      + r["pillar_fit"] * 3
                      - r["competition"] * 1.5 - r["decay"] * 2)
        weakest = min(("interest", r["interest"]),
                      ("growth", r["growth"]),
                      ("pillar_fit", r["pillar_fit"]),
                      key=lambda x: x[1])
        r["weakest"] = weakest[0]
    rows.sort(key=lambda r: -r["score"])
    for r in rows:
        print("%6.1f  %-28s weakest: %s (decay %g, competition %g)"
              % (r["score"], r["topic"], r["weakest"],
                 r["decay"], r["competition"]))
    print("Ranked from your own dated observations. A high score "
          "outside your pillars is still a skip.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
