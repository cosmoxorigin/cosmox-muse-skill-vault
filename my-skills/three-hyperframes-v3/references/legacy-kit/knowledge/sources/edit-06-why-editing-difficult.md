# edit-06 — Why Is Video Editing So Difficult? (Part 5)

- **URL:** https://youtu.be/vHB0lAFKDHE
- **Creator:** *Editing Edition* (presenter: Shobhit) — Part 5 of the "How to Be a Confident Creator" series (Part 6 = sound design, see `edit-04-sound-design-20min.md`). Original audio likely Hindi; transcript is English (`en-US`).
- **Length:** ~22:55, ~5,000 words
- **Transcripts:** `../transcripts/edit-06-why-editing-difficult.srt` and `.md`
- **Context:** Vertical **story-driven reel** (1080×1920, ~20 s) in **After Effects**: concept = you see your ex with someone else and jealousy literally sets your body on fire. Clips were already colour-graded in DaVinci Resolve (Part 4).

## 3-line summary
Story-based editing (not "advanced editing" = random transitions with no logic) follows a fixed order: **1) choose the song → 2) beat-mark it → 3) cut clips on the beats with matched motion → 4) speed-ramp/motion → 5) selective effects → 6) B-roll → 7) transitions → 8) sound design**.
The song carries half the emotion — spend real time on it (he spends 6–7 h sometimes); use well-known/classic songs.
Keep it clean: "The story should be clear, not the effects." Covers Twixtor speed-ramps, Mocha tracking + fire, camera-track + CC Particle World, Deep Glow, light-leak and zoom/rotate blur transitions.

---

## Two kinds of editing (0:46–1:13)
- **"Advanced editing"** (his term): random transitions, planes flying in, any clip on any song — "videos without any logic"; fun, but no story.
- **Storytelling editing** — showing a story in video form. This video teaches this.

## The editor's workflow (order matters)
"What was our first task? We made the cuts… second, the song… third, adding motion. Whatever effects… happens after this. You must do these three things in every video." (8:38–8:49) — Practical order in the demo:

### 1. Song first (1:52–3:17)
- "There is nothing as important as the song in the edit." You may forget cuts or effects, but **spend time on the song** — sometimes 6–7 hours for one video.
- "Half the emotion comes from the song." Wrong song on a sad video = no vibe.
- Songs also **generate ideas**.
- **Choose songs people have heard a lot — classics**; avoid underrated songs or brand-new rap tracks (inferred reason: instant recognition/nostalgia).
- Copyright: copyrighted songs OK on Instagram, not on YouTube → use copyright-free for YouTube.

### 2. Beat marking (3:21–6:12)
- "If we change clips on the beats, half of our work is already done." Cutting exactly on a **beat drop** looks aesthetic.
- "If someone can't sync the clips to the beat properly, they can't be an editor." Don't miss beats.
- AE: comp **1080×1920, 20 s**. Drop song → press **L L** to show waveform → place **markers (M)** on every beat spike → each marker = one clip change.
- Ending: split the tail of the song (**Ctrl+Shift+D**) and apply **High-Low Pass → Low Pass, cutoff 400** — an "underwater" muffle that drops the music out without volume keyframes.
- Software: any NLE works for storytelling (Premiere, DaVinci, even CapCut — not recommended); AE not required.

### 3. Cut clips on markers — with motion matching (6:12–8:26)
- **Match action across cuts:** "whenever we add two clips, the motion in between must match perfectly." If he's mid-turn in the wide, start the close-up **from midway through the same turn**.
- **Clarity cut:** after the reaction (turning around), insert the **female lead** shot so the audience understands what he's seeing (classic action → reaction → POV/reveal). (6:51–7:06)
- Beat drop lands on the moment he sees them.
- Fire progression across shots: hand → shoes → hands, "different spots" each cut — escalation.
- Dialogue would be added at this stage in the real video.

### 4. Motion / speed ramps — Twixtor ("Big Step Pro" in transcript) (8:26–11:08)
- "This is where our video becomes slow or fast… **without using slow-mo, a cinematic video isn't created**."
- Twixtor settings: set **input frame rate = camera recording fps** (phone 30/60; he shot **50 fps** → 50). Frame interp: **Smart Blend**; motion vectors → blend/contrast options.
- Speed keyframes: **100 → 150 (fast) → 35 (slow)** → select keyframes (U to reveal) → **F9 Easy Ease** (or Keyframe Assistant → Easy Ease) → shape the **value graph** so it's fast at start, slow after (ramp).
- **Pre-compose** (Ctrl+Shift+C, Move All Attributes, Adjust Composition) to bake/combine effects.
- Copy the same ramp keyframes to all clips for consistency.
- With Twixtor always enable **motion blur** and **frame blending** on every clip.

### 5. Effects — selective, story-serving (11:11–17:30)
Rule first: "Editing doesn't mean randomly applying anything… We have to use very selective effects. Our video shouldn't look over-edited. **The cleaner you keep the video, the better… The story should be clear, not the effects. The fewer clips you work with, the better.**" He used to overload transitions/effects — "the story was lost."
- **Mocha Pro planar track** → pen-tool mask around hand → Track All → Create Track Data → apply to a **Null Object** (Transform) → parent fire element to Null via pick-whip → fire follows the hand; scale to taste; then composite properly.
- **Motion track vs. camera track:** motion track = attach to one moving object (hand, foot); camera track = add elements into the whole 3D scene when the camera moves. (15:05–15:31)
- **Floating particles:** AE Tracker → **Track Camera** (Advanced → Detailed Analysis) → Create Camera → New Solid → **CC Particle World**: Producer radius X/Y/Z = **10**, particle type **Faded Sphere**, colours white + slightly warm, **gravity 0, velocity 0**, raise Birth Rate; turn on motion blur. Looks real because it follows camera motion (better than a flat overlay).
- **Deep Glow** plugin on particles: exposure **0.05**, increase radius slightly.
- Repeat fire effect through the video but **placed deliberately, not randomly**.

### 6. B-roll (17:34–18:41)
- Shoot B-roll every time: dialogue then fast cuts of cars passing, a dog, tracking a moving car — "fillers" and fast-cut material.
- **B-roll must be relevant to the content/mood:** romantic reel → flowers; reveal/bad moment → cars, buildings. "Don't just put random things there."

### 7. Transitions (18:45–21:43)
- **Light-leak:** put light-leak overlay between two clips (rotate 90°/scale for vertical), trim to audio, blend mode **Add / Lighten / Screen** — pick what looks best.
- **Zoom + rotate blur transition (very famous):** on outgoing clip apply **Transform/Motion Tile-style "Blur Motion"**; keyframe scale in and **rotation 0 → 180°**, Wrap X/Y = **Reflect**; Easy Ease (F9) + steep graph. Incoming clip: mirror it — rotation **−180 → 0**, scale from outside in, reflect edges, same graph.

### 8. Sound design next (22:24–22:39)
- "If the sound of the car doesn't play, it will feel very unreal… **sound is what brings the video to life**." (→ see edit-04)

## Numbers
- Comp 1080×1920, 20 s. Twixtor input = shot fps (50). Speed 100→150→35. Low-pass 400. Particles radius 10/10/10, gravity 0, velocity 0. Deep Glow exposure 0.05.
- He spends **6–10 hours per reel**; up to 6–7 h choosing a song.

## Mistakes to avoid
- Random transitions/effects with no story ("over-edited").
- Missing the beat.
- Mismatched motion across a cut.
- Showing a reaction without showing what's being reacted to.
- Irrelevant B-roll.
- Forgetting motion blur/frame blending with Twixtor; wrong source fps.
- Obscure/new songs that carry no emotional recognition.

## Key quotes
- 1:56 — "There is nothing as important as the song in the edit."
- 2:10 — "Half the emotion comes from the song."
- 3:24 — "If we change clips on the beats, half of our work is already done."
- 6:26 — "Whenever we add two clips, the motion in between must match perfectly."
- 8:35 — "Without using slow-mo, a cinematic video isn't created."
- 11:28 — "The story should be clear, not the effects."
- 18:34 — "B-rolls should revolve around the content."
- 22:31 — "Sound is what brings the video to life."
