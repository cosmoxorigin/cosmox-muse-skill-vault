#!/usr/bin/env python3
"""Search the awesome-opus5-5-videos prompt library.

Source of truth: ~/workspace/awesome-opus5-5-videos/data/videos.json
Usage:
  python3 search.py --keyword saas --limit 5
  python3 search.py --category explainer --tech threejs --full-only --limit 5
  python3 search.py --category motion --remake-only --limit 5
"""
import argparse
import json
import os

REPO = os.path.expanduser("~/workspace/awesome-opus5-5-videos")
INDEX = os.path.join(REPO, "data", "videos.json")


def main():
    p = argparse.ArgumentParser(description="Search Opus 5.5 video prompts")
    p.add_argument("--keyword", help="substring matched in prompt text or slug")
    p.add_argument("--category", choices=["motion", "3d", "explainer", "interactive"])
    p.add_argument("--tech", help="tech tag, e.g. canvas, svg, threejs, gsap, shader")
    p.add_argument("--full-only", action="store_true", help="only complete prompts")
    p.add_argument("--remake-only", action="store_true", help="only entries with a Skillry remake")
    p.add_argument("--limit", type=int, default=10)
    args = p.parse_args()

    with open(INDEX) as f:
        videos = json.load(f)

    out = []
    for v in videos:
        if args.category and v["category"] != args.category:
            continue
        if args.tech and args.tech.lower() not in [t.lower() for t in v["tech_tags"]]:
            continue
        if args.full_only and v["prompt_partial"]:
            continue
        if args.remake_only and not v["has_remake"]:
            continue
        if args.keyword:
            kw = args.keyword.lower()
            hay = ((v.get("prompt") or "") + " " + v["slug"]).lower()
            if kw not in hay:
                continue
        out.append(v)

    print(f"{len(out)} match(es)")
    for v in out[: args.limit]:
        print("-" * 80)
        print(f"{v['slug']} | {v['category']} | {', '.join(v['tech_tags'])} | @{v['author']}")
        print(f"  prompt file: prompts/{v['slug']}.md  (partial={v['prompt_partial']}, remake={v['has_remake']})")
        print(f"  watch: {v['skillry_url']}")
        print(f"  original: {v['post_url']}")
        prompt = (v.get("prompt") or "").strip().replace("\n", " ")
        print(f"  prompt: {prompt[:300]}{'...' if len(prompt) > 300 else ''}")


if __name__ == "__main__":
    main()
