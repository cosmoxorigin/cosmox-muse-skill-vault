# Stage 4 — Mega Prompt per Scene

## Purpose
Write 1 "copy-paste and it runs" prompt for each scene, gathering everything: style lock, character lock, camera, action, sound, music, VO, first/last frame. Writing it carefully here means the generated video needs fewer fixes.

## Mega prompt structure (in English)
```
<Style lock>, 16:9.
FIRST FRAME: <description of the first frame = the first keyframe>
MOTION: <how the action develops in the scene — write each step in time order>
CAMERA: <camera movement: push-in, orbit, aerial follow...>
LAST FRAME: match <last keyframe>
SOUND: <detailed sounds: wind, footsteps, fire crackle...>
MUSIC: <how the music develops in the scene>
VO (warm narrator): "<VO line from STORY.md>"
```

## Global locks (paste at the start of every prompt)
```
Soft 2D Disney/Pixar animation, clean rounded shapes, warm cinematic lighting,
painterly rich backgrounds, [16:9 landscape 1280x720 | 9:16 vertical 720x1280],
no text, no watermark.
STRICT ASPECT RATIO LOCK: the output MUST be exactly [16:9 | 9:16] — the same
ratio locked in project intake. All attached references already share this
ratio; never introduce a mismatched one.
<Character lock copied verbatim from STORY.md for the characters appearing in the scene>
Keep every character exactly on-model with the attached sheets in all frames.
```

## Reference loading order (mandatory)
1. Character sheet of the character in the scene (MILO_SHEET, LYRA_SHEET...)
2. Keyframe first frame
3. Keyframe last frame
→ Only then the prompt text.

## ⚠️ Realism rule (read carefully before writing MOTION)
Every small physical action must follow the real mechanism. Examples encountered in the real project:
- Lighting a lantern with a glass frame: **open the glass door/panel → put the wick in to touch the lantern wick → close the door**. Do not write "light the fire through the glass".
- A storm putting out a flame: the wind **tears the paper lantern**, the flame **flickers inside the rattling glass housing and then goes out**.
- Lighting a large lantern: through the **open mouth underneath** and the **iron fire tray** — the character flies/climbs through the lantern's mouth into the tray before the lantern bursts into flame.
Check every verb in MOTION: "could it happen like this in real life?" If not → rewrite it.

## Checklist
- [ ] Each scene has 1 mega prompt with all 7 sections (FIRST FRAME → VO)
- [ ] Character lock + style lock are present in every prompt
- [ ] Reference order is correct: sheet → first frame → last frame
- [ ] MOTION has been checked for realism, no illogical actions
