# animated-short-film (Muse custom skill)

End-to-end 2D animated short film skill: raw idea → character sheets → story bible → keyframes K1..K(N+1) with match-cut continuity → one mega prompt per scene → video generation → VO → ffmpeg assembly.

## Source
- Repo: https://github.com/sonlovinbot-team/Muse-animated-short-film
- Author: Đặng Hữu Sơn (sonlovinbot), CEO & Co-Founder LovinBot AI
- Licence: MIT — use freely, credit the author when sharing again.
- Local source copy (read-only reference): `~/workspace/muse-animated-short-film/`

## What was adapted (English version)
- `SKILL.md` and `references/01`–`08` were translated from Vietnamese to English, faithfully — the pipeline, prompts, checklists and lessons are preserved, not summarised away.
- `examples/the-last-lantern/` (STORY.md, MEGA_PROMPTS.md, VO_SCRIPT.md, FLOW.md, README.md) was copied as-is from the original repo. It is the verified sample project: 8 scenes, ~85–90 seconds, 16:9, 2D Disney/Pixar style, characters Milo, Lyra and Ember. Note: its example files remain in Vietnamese/English as the author wrote them; the VO script is English–Vietnamese.
- VO note added: a short film's VO follows the language chosen in Stage 0. For this user's vertical reels Hindi voice + Hinglish on-screen text is the usual preference — that applies only if Stage 0 locks Hindi for the film.

## Critical adaptation — video generation (Step 5)
The original skill assumes Muse's native `media-generation` CLI works. **In this environment Muse's own video generation is REGION-BLOCKED since 2026-10-13, so the skill must not claim native generation works.** Step 5 (`references/05-video-generation.md`) was rewritten to generate each scene's video via the user's available route — Google Flow (Veo) via the user's own signed-in browser session, or the code-drawn What If / Remotion route already installed here — keeping first-frame → last-frame generation, the mega-prompt structure, the reference order (character sheet first), and ffprobe verification. The original native command is kept in that file for reference only, clearly marked as not working here. The same caution note was added to the image-generation steps in `references/01` and `03`.

## Safety
- Markdown instructions only. No installer, no script, no credential handling, no exfiltration was copied.
- `.github/` (including `expire_ads.py`, a benign ad-expiry script) and `docs/assets/ads/` were NOT copied.
- No prompt-injection instruction was found in the source files.

## Use
Open a chat and say, for example: "I want to make an animated short film." The skill then asks the 3 mandatory Stage 0 questions (duration, language, aspect ratio) before starting.
