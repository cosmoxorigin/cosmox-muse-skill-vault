# Hard-Won Lessons (from the "The Last Lantern" project)

Read before starting a new pipeline. Every lesson below was paid for in hours of regeneration.

## 1. Lock the script first, draw afterwards
Changing 1 script detail after generating = redoing the keyframes + video of every affected scene. STORY.md must be firmly approved by the user (Stage 2) before drawing starts. There is no "just a small fix".

## 2. The more detailed the character description, the less drift
"A young man in a blue shirt" will produce 8 different blue shirts. "Blue double-breasted keeper's jacket with gold buttons and gold trim, brown trousers, brown boots" is what locks it. Colours + each item of clothing must have a specific name in the character lock.

## 3. The character sheet always stands first in the reference list
The reference loading order directly affects how on-model the character stays. Character sheet first, keyframes after. Reverse the order and the character starts to "drift".

## 4. Realism: check every verb in MOTION
The biggest lesson of the project: the user spotted a prompt that said "light the lamp" while the lamp's glass frame was still closed — unrealistic. From then on every prompt had to answer: "does it happen like this in real life?" Open the glass door → light the wick → close the door. Wind puts out the flame → tears the paper lantern / the flame flickers inside the rattling housing. Write the prompt like a director who understands physics, not like a poet.

## 5. Match-cuts are free, but must be designed from the start
Last frame of N = first frame of N+1 sounds simple, but it only works when the keyframes were drawn following the rule from Stage 3. It cannot be "fixed in the edit" — editing only joins, it cannot create continuity.

## 6. Do not regenerate 1 clip more than 3 times
If a clip is still off after 2–3 tries, the problem is in the mega prompt (vague MOTION, missing character lock, or an unrealistic request), not in luck. Go back and fix the prompt.

## 7. Check the original audio before mixing
Do not assume a generated clip is silent. Some clips carry wind/background music — deleting it wastes it, keeping it means ducking it under the VO. That decision needs data from ffprobe, not guesswork.

## 8. Normalise before joining, never join before normalising
Mixing a 1248×704 clip with a 1280×720 clip in one concat command = an error or a distorted image. Standardise everything to the same resolution/fps/codec first.

## 9. VO is the seasoning, not the main dish
An 80-second film needs only ~45 seconds of VO. The silence that lets the images and music breathe is what makes the VO valuable. At the emotional peak: let the moment speak for itself, the VO steps back.

## 10. Name files meaningfully from day one
`scene1-fading-light.mp4`, not `media-generation-...-uuid.mp4`. When there are 30+ files in a folder, you will thank yourself.

## 11. Lock the aspect ratio from the very first question
16:9 or 9:16 is not a "decide later" question — it decides all the input references. A character sheet drawn at 16:9 used to generate a 9:16 video will produce a broken composition. Ask and lock it in Stage 0, and paste the STRICT ASPECT RATIO LOCK into every prompt.
