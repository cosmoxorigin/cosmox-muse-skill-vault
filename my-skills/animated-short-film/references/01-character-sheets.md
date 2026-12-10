# Stage 1 — Character Sheets (Character Lock)

## Purpose
Create an image "identity card" for each character. From here on, every image/video must load this sheet so the character does not drift (stays on-model).

## ⚠️ Aspect ratio (from Stage 0)
The character sheet MUST be drawn in the locked ratio — 16:9 or 9:16. The sheet is not only a style/character reference, it directly shapes the video output. Paste the STRICT ASPECT RATIO LOCK into the prompt.

> [Adaptation for this environment] The original skill generated sheets with Muse's native `media-generation` image CLI. In this environment, do not claim that native generation works — if it is unavailable, generate the sheet via the user's available image route (for example Google Flow / the user's signed-in browser session) using the same prompt below, the same locked ratio, and the same checks. The prompt, ratio lock and checklist do not change.

## Sample prompt (use for each character, prompt in English)
```
Character reference sheet, [16:9 landscape | 9:16 vertical] orientation, soft 2D Disney/Pixar
animation style, clean rounded shapes, warm cinematic lighting.
STRICT ASPECT RATIO LOCK: the sheet MUST be exactly [16:9 | 9:16]. This sheet
will directly condition video output framing — no other ratio is acceptable.
Character: [DETAILED DESCRIPTION: age, gender, hair, eyes, each item of clothing,
exact main colours, accessories, identifying features]
Show: front view, side view, back view, 3/4 view, plus 3 expression close-ups
(happy, sad, determined). Same outfit and colors in every view, consistent
proportions. Plain soft neutral background, no text, no watermark.
```

## Process
1. Write the character description really specifically (shirt colour, hairstyle, accessories) — the more detailed it is, the harder it is to drift later. Ask the user to lock the description before drawing.
2. Generate the sheet (original command, use only if native generation is available in the environment):
   ```
   /opt/hatch/bin/media-generation --media-subagent-output-type image \
     --orientation landscape --output-dir <project>/character_sheets \
     "<prompt above>"
   ```
   For 9:16 use `--orientation vertical` instead of `landscape`.
3. Check: correct ratio (use `ffprobe` or view the image), are the angles consistent in outfit/colours? Not good enough → fix the prompt, redraw.
4. Save the sheet with a clear name: `milo-sheet-16x9.webp`, `lyra-sheet-16x9.webp`...

## Checklist before moving to Stage 2
- [ ] Every main character has their own sheet in the locked ratio
- [ ] The character description has been locked by the user (no changing it midway)
- [ ] The sheet has enough angles + expressions, plain background, no text
