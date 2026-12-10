---
name: awesome-opus5-5-videos
description: 703 viral-video prompts made with Claude Opus 5.5, each with the creator's original post and 418 with a live remake on Skillry. Search by category, tech tag, or keyword, copy a prompt, adapt the technique to your own subject. Use when you need a motion-graphic, explainer, 3D scene, or interactive animation prompt that already worked in the wild — especially for Cosmox explainers, SaaS launch videos, and code-driven animation.
category: creative-design
---

# Awesome Opus 5.5 Videos

Viral videos people made with **Claude Opus 5.5**, each with the prompt the creator shared (or, where no prompt was published, their original post). Source repo cloned at `~/workspace/awesome-opus5-5-videos/` — that folder is the source of truth; this skill only documents and searches it, it does not duplicate the 703 prompt files.

## What's inside (verified 2026-11-17)

- **703 prompts** in `prompts/` (one `.md` per entry) + machine index `data/videos.json`
- **418 with a live remake** on Skillry — watch original next to remake at `skillry.dev/ai-videos/opus-5-5/<slug>`
- **496 full prompts**, 207 partial (creator shared only part — treat as inspiration, not a recipe)
- Categories: **motion 369, 3d 117, explainer 116, interactive 101**
- Top tech tags: `canvas` (267), `svg` (183), `threejs` (131), `shader` (92), `gsap` (86), `css` (57), `audio` (39)
- Repo: `yihui-dev/awesome-opus5-5-videos`, MIT, 15,599 stars / 1,654 forks, commit `92aee2f` ("Remove 150 entries not made from a plain Opus 5.5 prompt (703 total)"), last README update 2026-10-12
- **No code to install:** the repo contains only `.md` + one `.json` — no `.py`/`.js`/`.sh`, no package, no installer. "Install" = clone + this search helper.

## How to use

1. **Find candidates** with the search helper in this folder:
   ```bash
   python3 ~/workspace/custom-skills/awesome-opus5-5-videos/search.py --keyword saas --limit 5
   python3 ~/workspace/custom-skills/awesome-opus5-5-videos/search.py --category explainer --tech threejs --full-only --limit 5
   python3 ~/workspace/custom-skills/awesome-opus5-5-videos/search.py --category motion --limit 5
   ```
   Filters: `--keyword`, `--category motion|3d|explainer|interactive`, `--tech canvas|svg|threejs|gsap|shader|css|audio`, `--full-only`, `--remake-only`, `--limit N`.
2. **Read the prompt.** Open `~/workspace/awesome-opus5-5-videos/prompts/<slug>.md`, or the `prompt` field in `data/videos.json`. Check `prompt_partial` first.
3. **Watch before copying.** Open the `skillry_url` (original + remake side by side) and the creator's `post_url` to see the actual result.
4. **Adapt, don't paste blindly.** Swap the subject, keep the *technique*: how the prompt describes motion, timing, camera, layers, loop structure. Ask Opus 5.5 (Claude Code / Claude app) to render as a single HTML file, then record the page for video.
5. **Credit the creator** if you publish something visibly derived — `post_url` is on every entry.

## Key facts for Cosmox work

- These are **code animations, not Veo/Flow photoreal video**: HTML / Canvas / SVG / Three.js / GSAP rendered in a browser and screen-recorded. Same family as the EditByNilesh Remotion workflow and the 30-sec Three.js demo — stylized, not photoreal. Never promise Flow-level realism from these prompts.
- Best fit for Cosmox: **explainer (116)** for concept videos, **motion (369)** for launch/showreel style, **SaaS launch** prompts (keyword `saas` = 18, `launch` = 70 in prompt/slug text).
- `TOP_PICKS.md` in this folder lists the Cosmox/RTPL-relevant starting points found on install day.
- Related skill: `ai-video-prompts` (older, broader 4-model collection, 475 Claude entries) — prefer this skill for Opus 5.5-only work, it is the newer, larger, deduped set.

## Updating

```bash
cd ~/workspace/awesome-opus5-5-videos && git pull --ff-only
```
Then re-count: `python3 -c "import json; print(len(json.load(open('data/videos.json'))))"`. Do not edit files inside the cloned repo — it is an upstream mirror.
