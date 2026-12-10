# Stage 3 — Keyframes (Locked Frames)

## Purpose
Draw the visual "milestones" of the film in advance: K1..K(N+1) for N scenes. A keyframe = the first frame and last frame of each scene. Once the keyframes exist, the video only has to "go from A to B".

## Process
1. From STORY.md, list K1..K(N+1): K1 = first frame of scene 1, K2 = last frame of scene 1 = first frame of scene 2, ..., K(N+1) = last frame of scene N.
2. For each keyframe, generate an image in the locked ratio, **loading the character sheet of the character appearing in the frame as a reference first**, and only then the description:
   ```
   /opt/hatch/bin/media-generation --media-subagent-output-type image \
     --orientation landscape \
     --image-file <path/character-sheet.webp> \
     --output-dir <project>/keyframes \
     "<keyframe description, style lock + character lock copied from STORY.md>"
   ```
   For 9:16 use `--orientation vertical` instead of `landscape`.
   > [Adaptation for this environment] The command above is the original route. Do not claim native generation works if it is unavailable in this environment — generate the keyframe via the user's available image route instead, keeping the same prompt, the same locked ratio, and the same reference order (character sheet first, then the frame description).
3. Check each keyframe: correct locked ratio, character on-model (compared to the sheet), lighting/atmosphere matching the scene's beat.
4. Name files clearly: `k1-city-dusk.webp`, `k2-spark-falls.webp`...

## Checklist
- [ ] Enough K1..K(N+1), no milestone missing
- [ ] The last keyframe of scene N and the first keyframe of scene N+1 are the SAME FILE (match-cut rule)
- [ ] Characters in the keyframes match the character sheet
- [ ] All in the locked ratio
