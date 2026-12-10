# Stage 5 — Generate video per scene

## Purpose
Turn each mega prompt into 1 video clip (first frame → last frame), then check the quality before assembling.

## ⚠️ ADAPTATION FOR THIS ENVIRONMENT — READ FIRST
Muse's own native video generation is **REGION-BLOCKED in this environment since 2026-10-13**. Do NOT claim the native `media-generation` CLI works, and do NOT attempt it as if it works.

Generate each scene's video via the user's available route instead:
- **Google Flow (Veo) via the user's own signed-in browser session**, or
- **the code-drawn What If / Remotion route already installed here** (see the `what-if-video-plugin` custom skill).

Whichever route is used, keep all of the following from the original pipeline: the mega prompt per scene, the reference loading order (character sheet FIRST, then first-frame keyframe, then last-frame keyframe), first-frame → last-frame generation, the STRICT ASPECT RATIO LOCK, and the verification steps below. If a route cannot take a first-frame and last-frame image, say so plainly for that scene and use the closest available option — do not pretend the constraint was met.

The original native command is kept below for reference only, for environments where native generation is available. It must not be presented as working here.

```bash
# ORIGINAL COMMAND — reference only, native generation is region-blocked here.
/opt/hatch/bin/media-generation --media-subagent-output-type video \
  --orientation <landscape | vertical> \
  --image-file <character-sheet-1.webp> \
  --image-file <character-sheet-2.webp> \
  --image-file <K-first-frame.webp> \
  --last-frame-image <K-last-frame.webp> \
  --output-dir <project>/videos \
  --timeout-secs 600 \
  "<mega prompt for the scene>"
```
- `--orientation`: **landscape** if the project locks 16:9, **vertical** if it locks 9:16. Never leave it at the default once a ratio is locked.
- `--image-file`: multiple files can be loaded — the character sheet ALWAYS stands before the keyframes. All references must share the locked ratio (STRICT ASPECT RATIO LOCK).
- `--last-frame-image`: the destination frame the video "travels to".
- `--timeout-secs`: video generation is slow, set a large timeout (e.g. 600).

## Verify each clip (mandatory, do not skip)
1. **Technical:** `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration -of default=noprint_wrappers=1 <file>`
   → must be exactly the locked ratio (16:9 or 9:16), and the desired duration (~10s/clip).
2. **On-model:** view the first/middle/last frames — does the character match the character sheet? If it drifts → regenerate (keep the same prompt, or tighten the character lock).
3. **Continuity:** place the last frame of clip N next to the first frame of clip N+1 — they must be almost identical (match-cut). If they differ a lot → regenerate one of the two clips.
4. **Original audio:** `ffprobe -show_streams` to see whether the clip has an audio stream — note it so the decision in Stage 7 is informed (keep it + duck it under the VO, or the clip is silent).

## Practical tips
- Independent scenes can be generated in parallel (one command per scene).
- Do not try to fix 1 clip more than 2–3 times — if it is still off, go back and fix the mega prompt (usually the MOTION description is vague, the character lock is missing, or an unrealistic action was requested).
