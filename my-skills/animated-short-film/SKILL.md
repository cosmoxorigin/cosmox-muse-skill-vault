---
name: "animated-short-film"
description: "End-to-end 2D animated short film from a raw idea to a finished MP4 on Muse AI: collect requirements, draw character sheets, lock the story bible, draw keyframes K1..K(N+1) with match-cut continuity, write one mega prompt per scene, generate video, produce VO narration, and assemble with ffmpeg. Author: Dang Huu Son (sonlovinbot). Use when the user wants to make an animated short film from scratch."
---

# Animated Short Film Pipeline

**Author:** Đặng Hữu Sơn (sonlovinbot)
**Source:** sonlovinbot-team/Muse-animated-short-film (MIT licence) — see `README.md` in this skill folder for the adaptation note.
**Description:** A skill for producing an animated short film end-to-end — from a raw idea to a finished MP4 file: characters, script, images, video, narration and editing.

## Purpose
Lead the entire production process for a 2D animated short film — from idea to finished MP4 — following the pipeline verified in the project "The Last Lantern" (8 scenes, characters on-model, seamless match-cuts). The verified sample is in `examples/the-last-lantern/` (8 scenes, 2D Disney/Pixar style).

## Stage 0 — Collect inputs (MANDATORY, ask before anything else)
Ask the user the 3 questions below before doing anything else. Without answers, do not move to Stage 1.

### 1. How long should the film be?
- Each generated video clip is about **10 seconds** (the standard for media generation).
- **Number of scenes = round up (desired duration ÷ 10).**
- Examples:
  - Want a film ~60 seconds → 60 ÷ 10 = **6 scenes**
  - Want a film ~80 seconds → 80 ÷ 10 = **8 scenes**
  - Want a film ~45 seconds → 4.5 → **5 scenes** (50 seconds total, trimmed at assembly) or reduce to 4 scenes
- Lock the scene count with the user right at this step — every later stage depends on this number.

### 2. What is the main language?
- Vietnamese / English / another language (as the user requests).
- The chosen language decides: the VO language, the language of VO_SCRIPT.md, and the language used when discussing the script with the user.
- Note for this user: for vertical reels, Hindi voice + Hinglish on-screen text is the usual preference. A short film's VO follows the language chosen in Stage 0 — do not switch it to Hindi/Hinglish unless the user asks for that in Stage 0.

### 3. Aspect ratio: 16:9 (landscape) or 9:16 (vertical)?
- This is not only an output choice — it **constrains all input references**.
- ⚠️ STRONG CONSTRAINT — paste verbatim (in English) into every image/video generation prompt of the project:
  > **STRICT ASPECT RATIO LOCK:** The final output video MUST be **[16:9 landscape | 9:16 vertical — pick 1]**. All reference images — character sheets, context sheets, keyframes, first-frame and last-frame images — MUST share this exact aspect ratio. Reference images are not only style and character guides; they directly condition the output framing and composition. Any reference image with a mismatched aspect ratio MUST be regenerated or cropped to the locked ratio before use. NEVER mix aspect ratios within a single project.
- Verify with ffprobe at every stage: wrong ratio = redo immediately, do not let it leak into a later stage.

## Workflow
Follow the 7 stages in order. Each stage has a sample prompt and checklist in `references/`. Do not skip any stage.

1. **Character sheets** → `references/01-character-sheets.md`
   Draw a character reference sheet for each character in exactly the ratio locked in Stage 0 (multiple angles + expressions). This is the "character lock" — every later asset must load this sheet.
2. **Discuss & lock the script** → `references/02-story-and-script.md`
   Ask the user to lock the logline, characters and world, then write the **Story Bible** (`STORY.md`): character lock copied verbatim, style lock, continuity rules, each scene (beat, first/last frame, VO, music). Scene count = the number locked in Stage 0.
3. **Keyframes** → `references/03-keyframes.md`
   Draw K1..K(N+1) keyframes in the locked ratio, each keyframe loading the character sheet as a reference. The last keyframe of scene N = the first keyframe of scene N+1 (match-cut rule).
4. **Mega prompt per scene** → `references/04-mega-prompts.md`
   Write 1 copy-paste mega prompt per scene: global locks (including STRICT ASPECT RATIO LOCK) + reference loading order + FIRST FRAME / MOTION / CAMERA / LAST FRAME / SOUND / MUSIC / VO.
5. **Generate video** → `references/05-video-generation.md`
   Generate one clip per scene (first frame → last frame), verify on-model, continuity and aspect ratio with ffprobe.
   > **[Adaptation for this environment — read first]** Muse's own native video generation is REGION-BLOCKED in this environment since 2026-10-13. Do NOT claim the native `media-generation` CLI works, and do NOT attempt it as if it works. Generate each scene's video via the user's available route instead: Google Flow (Veo) via the user's own signed-in browser session, or the code-drawn What If / Remotion route already installed here. Keep the first-frame → last-frame generation, the mega-prompt structure, the reference loading order (character sheet first), and the ffprobe verification in `references/05-video-generation.md`.
6. **Make VO** → `references/06-vo-production.md`
   Write a storytelling-style VO script in the language chosen in Stage 0 (do not narrate continuously, ~60% of the duration), record it with TTS or let the user record it externally.
7. **Assemble the film** → `references/07-assembly.md`
   Normalise to the standard resolution of the locked ratio (16:9 → 1280×720; 9:16 → 720×1280), 24 fps with ffmpeg, join the scenes, mix the VO at the correct timecodes, verify the final file.

> Before starting a new project, read `references/08-lessons.md` — 10 hard-won lessons from "The Last Lantern".

## Output Contract
At the end of the pipeline there must be:
- `STORY.md` — story bible agreed with the user
- `character_sheets/` — sheets for every character, in the locked ratio
- `keyframes/` — K1..K(N+1), in the locked ratio
- `MEGA_PROMPTS.md` — one mega prompt per scene
- `videos/` — video per scene, verified for ratio + duration
- `audio/` — VO per scene (or a file recorded by the user)
- `VO_SCRIPT.md` — VO script with timecodes, in the language chosen in Stage 0
- Finished MP4 file: correct locked ratio, 24 fps, with audio, verified with ffprobe, total duration approximately the duration the user requested in Stage 0

## Operating Rules
1. **Stage 0 is mandatory:** do not start without duration + language + aspect ratio.
2. **STRICT ASPECT RATIO LOCK:** all input references (character sheets, context sheets, keyframes) must share the output ratio. A wrong-ratio reference = redraw it, do not use it temporarily.
3. **Character lock:** every image/video generation prompt must load the character sheet FIRST, then other references. Output that drifts off-model = redo it.
4. **Continuity rule:** the last frame of scene N = the first frame of scene N+1. When joining the film, the boundary frames are shared, so the cut is invisible.
5. **Realism rule (mandatory):** every small physical action in a prompt must follow the real mechanism — open the lantern's glass door before putting the wick in to light it; a storm tears the paper lantern / makes the flame flicker inside the rattling housing; a large lantern is lit through the open mouth underneath and the fire tray. Never write an illogical action (e.g. lighting through the glass).
6. **Verify before mixing:** check the audio stream of the original clip with ffprobe before assembling — do not assume the clip is silent. If there is background sound, keep it and duck it under the VO.
7. **Normalise before joining:** every clip must be brought to the same resolution and fps before concatenation.
8. **VO tells a story, it does not read continuously:** 1–2 sentences per scene, placed at the start of the scene, leaving silence for the images/music. At an emotional peak a character can be allowed to "breathe" instead of VO.
9. Every number the user will act on (scene count, duration, resolution) must come from an actual tool output or from the Stage 0 calculation, not guessed.
