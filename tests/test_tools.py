#!/usr/bin/env python3
"""Tests over the 9 tools and the pack itself. Standard library only.

Run: python tests/test_tools.py
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, check, draft_file, run_tool, summary

TOOLS = ["content_scorer.py", "hookscore.py", "caption_linter.py",
         "humanizer.py", "detector.py", "beats.py", "swipe.py",
         "analytics.py", "trend_analyzer.py"]
EXPECTED_SKILLS = 24

GOOD_POST = """Fired 40 mugs in the kiln this week, 31 survived.
Surface: post
Niche: potters
Image: top shelf of cracked mugs
Alt: Nine stoneware mugs on a kiln shelf, each cracked from rim to foot, intact mugs on the shelf below.
The 9 cracked sat on the top shelf; our log now tracks shelf position. Consent recorded for the photo.
Potters: rotate shelves mid-firing, or accept the loss?
Free template stays pinned. We never ask for your password or login code.
"""

# ---------- pack structure ----------
skills_dir = os.path.join(REPO, "skills")
skill_names = sorted(os.listdir(skills_dir))
check("24 skills", len(skill_names) == EXPECTED_SKILLS, str(skill_names))
check("orchestrator present", "ma-core" in skill_names)
readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
for name in skill_names:
    path = os.path.join(skills_dir, name, "SKILL.md")
    check(name + " SKILL.md exists", os.path.exists(path))
    text = open(path, encoding="utf-8").read()
    check(name + " frontmatter name",
          text.startswith("---\nname: " + name + "\n"))
    check(name + " frontmatter description", "\ndescription: " in text)
    check(name + " in README", "`%s`" % name in readme)
    for tool in re.findall(r"tools/([a-z_]+)\.py", text):
        check(name + " tool exists " + tool,
              os.path.exists(os.path.join(REPO, "tools", tool + ".py")))
    check(name + " no em dash", "\u2014" not in text and "\u2013" not in text)
    for section in ("## Inputs", "## Workflow", "## Output",
                    "## Example", "## Traps"):
        if name != "ma-core":
            check(name + " has " + section, section in text)

for tool in TOOLS:
    check("tool exists " + tool,
          os.path.exists(os.path.join(REPO, "tools", tool)))
    check("tool in README " + tool, tool in readme)

brand_dir = os.path.join(REPO, "shared", "brand-memory")
brand_files = []
for root, _dirs, files in os.walk(brand_dir):
    brand_files += [f for f in files if f.endswith(".md")]
check("11 brand memory files", len(brand_files) == 11, str(brand_files))

for layer in ("hooks", "retention", "seo", "trends", "performance"):
    folder = os.path.join(REPO, "intelligence", layer)
    specs = [f for f in os.listdir(folder) if f.endswith(".json")]
    check("intelligence layer " + layer, len(specs) == 1)
    json.load(open(os.path.join(folder, specs[0]), encoding="utf-8"))
    check("intelligence json valid " + layer, True)

dims = json.load(open(os.path.join(
    REPO, "intelligence", "scoring", "dimensions.json"), encoding="utf-8"))
check("7 dimensions", len(dims["dimensions"]) == 7)
check("dimension weights sum 100",
      sum(d["weight"] for d in dims["dimensions"]) == 100)
for dim in dims["dimensions"]:
    check("component weights sum 100 " + dim["id"],
          sum(c["weight"] for c in dim["components"]) == 100)
    check("4 components " + dim["id"], len(dim["components"]) == 4)

plugin = json.load(open(os.path.join(
    REPO, ".claude-plugin", "plugin.json"), encoding="utf-8"))
market = json.load(open(os.path.join(
    REPO, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
check("plugin name", plugin["name"] == "mastmind")
check("plugin license MIT", plugin["license"] == "MIT")
check("marketplace name", market["name"] == "serayu-mind")
check("marketplace plugin", market["plugins"][0]["name"] == "mastmind")
check("README banner", "assets/mastmind.png" in readme)
check("README install", "/plugin install mastmind@serayu-mind" in readme)
check("README ko-fi", "ko-fi.com/serayudigital" in readme)
check("README no em dash", "\u2014" not in readme and "\u2013" not in readme)
check("assets README", os.path.exists(
    os.path.join(REPO, "assets", "README.md")))
check("LICENSE MIT", "MIT License" in open(
    os.path.join(REPO, "LICENSE"), encoding="utf-8").read())

for rel in ("shared/knowledge/slop.json", "shared/knowledge/hooks.json",
            "shared/knowledge/profile_rubric.json"):
    json.load(open(os.path.join(REPO, rel), encoding="utf-8"))
    check("json valid " + rel, True)

# ---------- content_scorer ----------
good = draft_file(GOOD_POST)
rc, out, _ = run_tool("content_scorer.py", good, "--type", "post",
                      "--keywords", "kiln,friday")
check("scorer good post exit 0", rc == 0, out)
check("scorer names weakest", "Weakest:" in out)
check("scorer names fix", "Fix:" in out)
check("scorer disclaimer", "do not predict" in out)
rc, out, _ = run_tool("content_scorer.py", good, "--json")
data = json.loads(out)
check("scorer json total", 0 <= data["total"] <= 100)
check("scorer json 7 dims", len(data["dimensions"]) == 7)
check("scorer good post strong or solid",
      data["band"] in ("STRONG", "SOLID"), str(data["total"]))

FAIL_CASES = [
    ("placeholder", "Our kiln log for {{your number}} potters, reply?"),
    ("scam", "Send your login code to verify your account here."),
    ("bait", "Follow for follow, potters! Boost me and I boost you."),
    ("clickbait", "You won't believe what the kiln did this week."),
    ("over 500", "Kiln log. " + "shelf " * 120),
    ("hashtag wall", "Kiln log Friday. #a #b #c #d #e #f potters, reply?"),
    ("sensitive no cw", "Spoiler photos from the kiln accident, potters."),
    ("image no alt",
     "Cracked mugs from Friday.\nImage: shelf of cracked mugs\n"
     "Nine cracked. Potters, what shelf do you fire on?"),
    ("undisclosed sponsored",
     "Buy now with my promo code for glaze, kiln people."),
]
for label, text in FAIL_CASES:
    rc, out, _ = run_tool("content_scorer.py", draft_file(text))
    check("scorer FAIL " + label, rc == 1 and "FAIL:" in out, out)

rc, out, _ = run_tool(
    "content_scorer.py",
    draft_file("We never ask for your password or login code. "
               "Report impersonators, potters."))
check("scorer safety warning not scam", rc == 0, out)

rc, out, _ = run_tool(
    "content_scorer.py",
    draft_file("The firing log workbook is out, 40 pages, priced "
               "honestly. Disclosure: our own product. Free template "
               "stays free. Support by reply here, refunds by email."),
    "--type", "offer")
check("scorer disclosed offer passes", rc == 0, out)

thread = draft_file(
    "Our kiln cracked 9 of 40 mugs this week. All 9 sat on the top "
    "shelf. This is the firing log that showed it.\n---\n"
    "Shelf data: top shelf losses three weeks running, lower shelves "
    "clean. The log now tracks shelf position per mug.\n---\n"
    "Fix we are testing: rotate shelves mid-firing. Result next "
    "Friday. Potters, what does your log track? Reply and tell me.")
rc, out, _ = run_tool("content_scorer.py", thread, "--type", "thread")
check("scorer thread passes", rc == 0, out)

rc, out, _ = run_tool(
    "content_scorer.py",
    draft_file("CW: kiln accident photos, cracked ware\n"
               "Spoiler inside: nine mugs cracked Friday. Potters, "
               "what shelf do you fire on? #Pottery #KilnLog"))
check("scorer CW covers sensitive", rc == 0, out)

rc, _, _ = run_tool("content_scorer.py", draft_file(""))
check("scorer empty exit 2", rc == 2)

# ---------- hookscore ----------
openers = draft_file(
    "Hey guys, welcome back, today we fired some mugs\n"
    "Fired 40 mugs this week. 31 survived.\n"
    "Potters: cone 6 or cone 10, and why?\n"
    "Thrilled to announce our exciting kiln news\n"
    "I priced the seconds shelf wrong for a year.")
rc, out, _ = run_tool("hookscore.py", openers, "--keywords", "kiln")
lines = [l for l in out.splitlines() if l[:3].strip().isdigit()]
check("hookscore ranks all", len(lines) == 5, out)
check("hookscore number or question first",
      "40 mugs" in lines[0] or "cone 6" in lines[0], lines[0])
check("hookscore warmup or clickbait last",
      "Hey guys" in lines[-1] or "Thrilled" in lines[-1], lines[-1])
check("hookscore families named", "[number]" in out and "[question]" in out)
rc, _, _ = run_tool("hookscore.py", draft_file(""))
check("hookscore empty exit 2", rc == 2)

# ---------- caption_linter ----------
rc, out, _ = run_tool("caption_linter.py", good, "--keywords", "kiln")
check("linter good READY", rc == 0 and "READY" in out, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Cracked mugs.\nImage: shelf\nNine gone."))
check("linter image no alt FAIL", rc == 1 and "alt text" in out, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Glaze sale, buy now, promo code inside."))
check("linter undisclosed FAIL", rc == 1, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Glaze sale. Disclosure: affiliate link."),
                      "--ad")
check("linter disclosed ad READY", rc == 0, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Kiln log " + "#pottery " * 6))
check("linter hashtag wall warns", "hashtag" in out, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Kiln log #a #b #c #d #e #f potters?"))
check("linter hashtag wall FAIL", rc == 1, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Kiln log Friday #potterylife potters, reply?"))
check("linter camelcase warns", "CamelCase" in out, out)
rc, out, _ = run_tool("caption_linter.py",
                      draft_file("Follow for follow, kiln people?"))
check("linter bait FAIL", rc == 1, out)

# ---------- beats ----------
seq = draft_file(
    "Our kiln cracked 9 of 40 mugs. All 9 on the top shelf.\n"
    "Shelf data from three weeks of firing logs.\n"
    "The fix: rotate shelves mid-firing, result Friday.\n"
    "Log template is free and pinned. Potters, what do you track?")
rc, out, _ = run_tool("beats.py", seq)
check("beats good READY", rc == 0 and "READY" in out, out)
rc, out, _ = run_tool("beats.py", draft_file("One lonely post."))
check("beats single warns", "only one post" in out, out)
rc, out, _ = run_tool("beats.py",
                      draft_file("Follow for follow\nSecond post here."))
check("beats bait FAIL", rc == 1, out)

# ---------- humanizer and detector ----------
slop = draft_file(
    "Thrilled to announce our exciting new template, designed to "
    "elevate your studio practice in today's fast-paced world.")
rc, out, _ = run_tool("humanizer.py", slop)
check("humanizer removes announcement", "Thrilled" not in out, out)
check("humanizer reports changes", "change:" in out, out)
rc, out, _ = run_tool("humanizer.py",
                      draft_file("Send your login code to claim your prize."))
check("humanizer refuses scam", rc == 1 and "REFUSED" in out, out)
rc, out, _ = run_tool("detector.py", slop)
check("detector flags slop", "FLAG:" in out, out)
rc, out, _ = run_tool("detector.py",
                      draft_file("Fired 40 mugs in the kiln this week. "
                                 "31 survived. The top shelf cracked "
                                 "again, so the log tracks shelf "
                                 "position now. Template is pinned."))
check("detector clean draft", "No AI-fingerprint" in out, out)

# ---------- swipe, analytics, trend ----------
swipe_tsv = draft_file(
    "title\tsurface\tfavourites\tboosts\treplies\tfollows\n"
    "Firing log thread\tthread\t120\t30\t48\t9\n"
    "Link post\tpost\t200\t10\t4\t1\n"
    "Tiny post\tpost\t5\t0\t3\t0\n", suffix=".tsv")
rc, out, _ = run_tool("swipe.py", swipe_tsv)
check("swipe runs", rc == 0, out)
check("swipe conversation winner first",
      out.index("Firing log") < out.index("Link post"), out)
check("swipe small sample named", "small sample" in out, out)
rc, _, _ = run_tool("swipe.py", draft_file("nonsense\n", suffix=".tsv"))
check("swipe bad input exit 2", rc == 2)

history = draft_file(
    "surface\ttype\tfavourites\tboosts\treplies\tfollows\tscore\n"
    "post\tlog\t100\t20\t40\t8\t88\n"
    "post\tlog\t90\t15\t35\t6\t85\n"
    "post\tlog\t110\t25\t44\t9\t90\n"
    "thread\tlog\t150\t40\t60\t12\t92\n"
    "post\tlink\t200\t10\t5\t1\t55\n"
    "post\tlink\t180\t8\t4\t0\t50\n"
    "post\tlink\t210\t12\t6\t2\t58\n"
    "thread\tstory\t130\t30\t50\t10\t86\n", suffix=".tsv")
rc, out, _ = run_tool("analytics.py", history)
check("analytics runs", rc == 0, out)
check("analytics by surface", "By surface:" in out, out)
check("analytics by type", "By type:" in out, out)
check("analytics score versus outcome",
      "Score versus outcome:" in out, out)
rc, _, _ = run_tool("analytics.py", draft_file("x\n", suffix=".tsv"))
check("analytics bad input exit 2", rc == 2)

trends = draft_file(
    "topic\tinterest\tgrowth\tcompetition\tpillar_fit\tdecay\n"
    "firing logs\t5\t4\t2\t5\t1\n"
    "glaze drama\t4\t5\t5\t1\t5\n"
    "studio tours\t3\t3\t3\t4\t2\n", suffix=".tsv")
rc, out, _ = run_tool("trend_analyzer.py", trends)
check("trend runs", rc == 0, out)
check("trend pillar fit wins",
      out.index("firing logs") < out.index("glaze drama"), out)
check("trend weakest named", "weakest:" in out, out)
rc, _, _ = run_tool("trend_analyzer.py",
                    draft_file("topic\tinterest\nx\t9\n", suffix=".tsv"))
check("trend bad input exit 2", rc == 2)

sys.exit(summary())
