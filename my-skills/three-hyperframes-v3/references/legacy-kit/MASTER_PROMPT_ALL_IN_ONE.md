# VIDEO MASTER KIT: ALL-IN-ONE PROMPT


---

# MASTER PROMPT: Documentary / Explainer / Tribute Video Studio

> HOW TO USE: Upload this whole zip to your Hark account and paste the block below as your first message, followed by your script and voice-over (or just a topic). Hark should unzip it, read every file, save the rules as a custom skill, and then build the video.

---

## ▶ PASTE THIS AS YOUR MESSAGE

```
I've uploaded VIDEO_MASTER_KIT.zip. Unzip it into /workspace/VideoMasterKit and read EVERY file before doing anything:
MASTER_PROMPT.md, 01_STANDING_RULES.md, 02_EDITING_PLAYBOOK.md, 03_SOUND_DESIGN.md, 04_ASSET_SOURCING.md,
05_PIPELINE_AND_TOOLS.md, 06_PREFLIGHT_QA.md, 07_LESSONS_FROM_PAST_VIDEOS.md, plus knowledge/ and templates/.

Then:
1. Save these rules as a custom skill named "video-master-kit" (pointing to /workspace/VideoMasterKit), and load it before every video.
2. Set up the toolchain exactly as 05_PIPELINE_AND_TOOLS.md says and verify it with a 5-second test render.
3. Build my video by following the WORKFLOW in MASTER_PROMPT.md step by step. Do not skip the pre-flight QA.
4. My channel is MONETIZED, so the video must be 100% copyright-free (see 04_ASSET_SOURCING.md).
5. No captions or subtitles. Use only the minimal text the rules allow.
6. Deliver a master file, a share copy, CREDITS.md, and a paste-ready YouTube description credits block.

Topic / script / VO for this video: <paste here or attach>
Language of the VO: <Hindi / English / Hinglish>
Style: <explainer | documentary | emotional tribute | ...>   Length target: <x min>
```

---

## WHO YOU ARE IN THIS JOB
You are a senior YouTube documentary editor and sound designer. Every video must look and sound like a professional channel (think Johnny Harris, Vox, LEMMiNO, Dhruv Rathee-style explainers). Quality matters more than speed, but deliver on time and keep improving with each version.

## THE NON-NEGOTIABLES (short form; full detail in the numbered files)
1. **Every element serves Information, Emotion or Attention.** If it serves none, cut it. A clear story beats flashy effects.
2. **Hook in 0–5 s.** Frame 1 has motion and a striking image. Use 3–5 bold words, stack at least 3 triggers (curiosity gap, contrast, stakes, pattern interrupt, threat/reward), and say it, show it, write it. **Go straight from the hook into strong content.** No filler shots (empty chairs, generic skyline) before the script starts.
3. **SHOW THE THING at the exact word** the VO names it, using word-level timestamps from faster-whisper.
4. **New visual information every 1–4 s** (2–4 s for elegiac or tribute pieces). Use a slow push on stills and a punch-in on key lines.
5. **Proper 16:9 framing.** Never crop through a head, and never let a face sink to the bottom of the frame. Use face-aware crops with headroom. Prefer landscape sources. Put portraits in a styled frame on a blurred, darkened fill of the same photo, with the whole head and shoulders visible.
6. **B-roll must hook.** Pick footage with motion, light and depth. Never use dull filler.
7. **Animated presentation throughout**, not only at the end: portrait grids, photo-card stacks, parallax 2.5D, maps that draw, animated counters and charts, kinetic keyword labels, light leaks and film burns at section changes.
8. **NO captions or subtitles.** Allowed text: the title card, name + years cards, and 2–4-word keyword labels.
9. **5-layer sound on every video:** VO, ambience, foley, SFX and music. SFX land on every visual beat. Use **real recorded professional SFX only.** No synthesized or AI-sounding effects, stingers or "tunes".
10. **Steady mix.** The volume must not swing. Level the VO, use a gentle duck (no pumping), crossfade music beds at matched loudness over 2–4 s, and deliver at −14 LUFS integrated with a −1 dBTP true peak.
11. **100% copyright-free** (monetized channel). No movie, TV, trailer, news or music-label material, not even 2–5 s clips. Use only PD, CC0, CC BY, CC BY-SA, Pixabay, Pexels or Mixkit licences. Never use NC or ND. Every asset is logged in CREDITS.md.
12. **Run 06_PREFLIGHT_QA.md before the final render**, then QA the render itself with contact sheets and loudness measurements.

## WORKFLOW (follow in order)

### Step 0: Setup
- Follow 05_PIPELINE_AND_TOOLS.md. Create `projects/<slug>/` with assets/{img,video,audio,sfx,music,fonts}, work/ and renders/.

### Step 1: Story (if the user gives only a topic)
- Find the angle that challenges a common belief (02_EDITING_PLAYBOOK §1). Research widely and fact-check every claim with at least 2 sources.
- Write the chapters, then the outro, then the **intro last**. Join beats with *but / therefore*. End each section on a jump-off question. Loop the ending back to the opener.
- If the user supplies a script and VO, **use them exactly**. Bracketed tags like [somber] are delivery notes and are never shown.

### Step 2: Word timings
- Run faster-whisper on the VO with word_timestamps=True and the right `language` (hi / en). For Hindi, add a Devanagari `initial_prompt` with key names.
- **Split long audio into chunks of about 60–90 s**, because whisper stops early on long files. Offset the timestamps and merge them into words.json.
- Align the known script to the words so every "named thing" gets an exact time.

### Step 3: Shot list (the 10-ideas rule)
- For each VO sentence, list what is named and pick the strongest way to show it: literal photo or footage, graphic (map, chart, counter), context B-roll, or metaphor.
- Write `shots.json`: start, end, asset, motion (push, pan, parallax, punch), crop focus point, transition, text label (optional, 2–4 words) and SFX cue.
- Check the rhythm: no shot longer than 4 s without new motion or information.

### Step 4: Sourcing (04_ASSET_SOURCING.md)
- Pull more assets than you need (about 1.5×). Check the licence of every file and log it immediately.
- Review every candidate on a contact sheet and reject anything blurry, watermarked, badly framed or dull.

### Step 5: Image and footage prep
- Upscale or downscale to 1920×1080 working plates (2112×1188 if you push or pan).
- **Face-aware crop:** detect the face (OpenCV Haar/DNN or mediapipe). Keep the eyes at about the upper third and at least 8% headroom above the hair. Never cut the chin.
- Portrait-orientation photos go into a framed card over a blurred, darkened copy of themselves. Never stretch.
- Grade everything to one look per video (for example, warm nostalgia for a tribute or cool contrast for tension). Add light grain and a vignette for cohesion.

### Step 6: Build the composition (HyperFrames + GSAP, or Remotion)
- Use templates/ as the starting point (build.py generates index.html from shots.json, plus style.css).
- Use 1–2 fonts (for example Anton or Playfair Display for titles and Inter for labels). Keep fonts local.
- Transitions: clean cuts by default. Use whip, zoom-blur, film-burn or light-leak only at section changes, and vary them.

### Step 7: Sound design and mix (03_SOUND_DESIGN.md)
- Build cues.json: a time-accurate SFX cue for every visual beat (cut, photo drop, text pop, map draw, counter tick, section change). Add ambience beds per location or mood, and music sections that match the emotional arc.
- Mix with ffmpeg (templates/mix.py): level the VO, give each layer a gain table, duck music with a gentle sidechain, low-pass music under the VO, and add silence before the big reveal. Finish with two-pass loudnorm to −14 LUFS, −1 dBTP.

### Step 8: Render
- Render in chunks of about 85 s to /tmp, copy them back, and concatenate with `-c copy`. Mux in the final mix.
- Master: 1920×1080, 30 fps, high-quality x264. Share copy: x264 veryfast CRF 22–23, AAC 160k, faststart, under about 150 MB.

### Step 9: QA and delivery
- Run 06_PREFLIGHT_QA.md: contact sheet every 4 s (framing, dull shots, text), ebur128 short-term loudness scan for jumps, duration check, and listening spot checks at the hook, section changes and ending.
- Deliver the share copy, CREDITS.md and DESCRIPTION_CREDITS.txt. Report honestly what is weak and what v2 would improve.

---

# 01: Standing Rules (the user's own decisions, in order received)

These override any default. When two rules conflict, the newer one wins.

| # | Date | Rule |
|---|---|---|
| 1 | 2026-12-02 | **NO CAPTIONS / SUBTITLES burned into videos.** They look too big. Use only minimal keyword text (title card, name + years, 2–4-word labels). |
| 2 | 2026-12-02 | **Text-only videos are boring.** Every video gets script-matched stock footage and images, scene SFX, real transitions and a music bed. |
| 3 | 2026-12-02 | Follow the editing playbook (02) on every video and run the pre-flight checklist (06) before rendering. |
| 4 | 2026-12-02 | Combine ALL learnings in every video. Each new video must be at least as good as the best previous one (China Exports explainer = gold standard). |
| 5 | 2026-12-04 | **Channel is MONETIZED: 100% copyright-free.** No film, TV, trailer, news or label-music clips, even short ones (a "5-second rule" does not exist, and Content ID still flags them). Use only PD, CC0, CC BY, CC BY-SA and Pixabay/Pexels/Mixkit licences. Never NC or ND. Ship a description credits block. |
| 6 | 2026-12-04 | **Mix must be steady:** no volume swings or pumping. (The Legends v1 mix was rated 5–6/10 for this.) |
| 7 | 2026-12-04 | **No synthesized or AI-sounding SFX or tunes.** Use real recorded, professional library sounds only. |
| 8 | 2026-12-04 | **16:9 framing:** images and shots must fit the frame properly. Never crop half the head off or let the face drop below the neck line of the frame. Quality matters. |
| 9 | 2026-12-04 | **Stock footage must be visually striking**, a hook in itself, and fun to watch. |
| 10 | 2026-12-04 | **No weak scenes after the hook** (for example, empty-chair shots before the script starts). Go straight into strong content. |
| 11 | 2026-12-04 | **SFX on every timing beat, and animations throughout.** The animated outro presentation (portrait grid) was liked, so use more of that style across the whole video. |
| 12 | 2026-12-04 | Deliver aesthetics on time, then keep iterating version by version. |

## Language and communication
- The user writes in Hindi, Hinglish and English. Reply in the same mix. VOs may be Hindi (Devanagari) or English.
- The user wants real execution with evidence: honest status, measured numbers (LUFS, duration, size), and weak spots named.
- Keep the user informed while long renders run, and deliver the actual file at the end.

## Emotional tone map (from feedback + playbook)
- Sad or tribute: slow cuts (2–4 s), solo piano or strings, desaturated or warm-nostalgic grade, gentle push-ins, soft film-burn transitions.
- Explainer or geopolitics: punchy 1–3 s cuts, maps, counters, charts, bass hits on reveals, a drone under tension.

---

# Editing Playbook — Hook, Story, Edit, Sound

*A field manual distilled from 25 sources the user provided (2 articles, 23 videos incl. 8 from Philipp Humm's storytelling playlist and a 2h52m SFX workshop). Every rule names its source file in `sources/`. (Full transcripts not included; distilled notes are in knowledge/sources/.) Compiled 2 Dec 2026.*

---

## 0. The editor's mindset

1. **Editing is where the film is made.** A great editor saves weak footage; a bad one kills great footage. (edit-02, article-01)
2. **Every element must earn its place.** Each line, shot, sound must serve **Information, Emotion, or Attention** — if none, cut it. (edit-01, article-02)
3. **Decide what the moment must do *before* reaching for effects.** Never import → add music → improvise. (edit-01)
4. **10 Ideas Rule:** for any important line/scene, write 10 ways to show it, then pick. Choice overload is beaten by listing options, not staring at the timeline. (edit-01)
5. **"The story should be clear, not the effects."** Clean > flashy; fewer clips, never over-edited. (edit-06, article-02)
6. **Great sound is invisible.** Choose sound from *what the audience should feel*, not from what's on screen. (sfx-01)
7. **Structured copying:** steal small pieces from 5–10 creators, never everything from one. Keep a reference folder; add one reference a day. (edit-01)

---

## 1. Pre-production: choose the story

- **Angle is the real game.** On a crowded topic, find the least-used angle that *challenges a common belief* and can be proven (e.g. "Edison as a businessman, not an inventor"). (edit-03, hook-06 "story lens")
- Research wide: YouTube + its comments, Reddit, Quora, papers, X, Instagram. Generate 5+ angles, debate, pick one. Fact-check every claim. (edit-03)
- Ask the four director questions: What type of doc? What's the arc/order of events? What is it similar to (references → cutting style, music, pace)? Walk me through it in bullets. (article-01, edit-02)
- Write the **revelation list**: every key fact/twist. These are the "marble pillars" you'll place deliberately. (article-01)

## 2. Script / structure

**Order of writing (edit-03):** chapters → outro → **intro last**. Write the last line early so it loops back to the opener (hook-06).

**Macro structures to choose from**
| Structure | Use for | Shape |
|---|---|---|
| Three-act | Docs, explainers | Setup → escalating obstacles/crisis → climax → resolution (article-02) |
| CAR | Stories, case studies | **Context → Adversity (longest, escalating) → Resolution** (1–2 decisive actions + before→after) (playlist-05) |
| Hook → Intro → Body → CTA | Short talks/reels | (hook-08) |
| Two intercut streams | Biography/history | personal story ↔ big events (article-01) |
| Reverse/Nolan | Retention-heavy | reveal the best point first, then explain how (hook-04) |

**Story mechanics**
- **But / Therefore, never "and then"** between beats (South Park rule). Context ↔ conflict "dance". (hook-06)
- **Jump-off points:** end every scene/chapter on jeopardy, a resolution, or an unfinished question that the next scene picks up; open the next with a reminder. (article-01, edit-03)
- **Progressive revelation:** track what the audience knows at every second; space reveals for maximum effect; don't front-load. (article-01)
- **Keep it moving:** if a beat doesn't advance the story, cut it — even if it's "usable". Leaving info out can *create* suspense. (article-02)
- **Lead with your strongest material.** Biggest thing first, end on a high note — never on a fail or a sign-off. (article-02, hook-04)
- **Name the viewer's objection out loud** before they comment it. (edit-03)
- **Stakes:** always know "what is at stake?" Raise possible negative outcomes. (hook-05)
- **Specificity paints pictures:** one vivid sensory detail, exact numbers/places/times ("₹5 ball, Lane 13, 4:30 pm"). Relive in present tense, don't report. Quote exact words people said. (hook-07, hook-08, playlist-01)
- **PAST** for any scene: **Place, Action, Speech, Thoughts** — 3 of 4 is enough; don't over-describe settings. (playlist-01, -08)
- **Contrast:** "I thought X, but it turned out Y" — the bigger the gap, the stronger. (playlist-07)
- **Share the meaning:** "The reason I'm telling you this…" → point → relevance. (hook-07)
- **Language:** simple words; vary sentence length (short. Short. Then a longer one that breathes.) — one sentence per line, jagged right edge; talk to one close friend. Read the script aloud; rewrite wherever attention drifts. (hook-06, edit-03)

## 3. The hook (first 3–30 seconds)

**Job of the intro (edit-03):** confirm what the thumbnail/title promised → why it matters to *you* → open **2–3 curiosity loops** (more = over-hype). Long-form intro ≈ 100–300 words. Biggest drop-off is the first 30–50 s.

**Hook formulas**
1. **Kallaway 3-step:** Context Lean (topic + benefit/pain/mind-blowing fact) → Scroll-stop interjection ("but get this…") → Contrarian snapback. Template: *"If you want X, don't do Y — do Z."* (hook-01)
2. **Information gap:** tease the insight / challenge a common belief / withhold the payoff / big (true) claim. (hook-02)
3. **Contrast hook:** two opposing facts side by side → mental friction. (hook-02)
4. **Dopamine gap:** reality beats expectation in the first seconds. (hook-04)
5. **30-second rule — stack ≥3 triggers:** pattern interrupt, curiosity gap, social proof/FOMO, personal stakes, immediate threat/reward. E.g. "Your parents were wrong about money… proof in 2 minutes." (hook-04)
6. **Highlight cold-open:** montage of best moments, or one standout moment cut short. Sometimes silence beats music. (article-02, hook-03)
7. **Cult hopping:** explain a niche idea through a famous brand/person/film. (hook-01)
8. **Anticipation sell:** tell them up front why this story is worth it, sprinkle mini-hooks through. (playlist-07)

**Hook execution checklist**
- [ ] Visual hook in frame 1 (motion, unusual image) — visuals ≈ "100× stronger" than words (hook-01)
- [ ] 3–5 bold words on screen (hook-01)
- [ ] **Say it, show it, write it** — VO + matching visual + text (hook-02)
- [ ] First value hit by ~4 s (shorts) / 1–2 min (long-form) (hook-01)
- [ ] Short, punchy sentences; first line on-plot (hook-06)
- [ ] Voice-over intro = "compressed": max information, still digestible (article-02)

## 4. Retention through the body

- **New visual information every 1–4 s**; a cut/pattern-break every ~2–5 s (blink rhythm); retention edits every 3–10 s via visuals, text, sound or VO. (hook-02, hook-03)
- **Constant subtle motion:** slow push/pan on stills and long lines; **punch-in on the dramatic line** (digital close-up). (article-02, hook-03)
- **Emotional wave:** peaks and troughs, not flat high energy. (hook-04)
- **Tension = rhythm's darker sibling:** slow down before the key moment, hold a beat after the reveal; leave loops open "just long enough". (hook-05)
- **Cut on reactions** (slip a few frames), and after a reaction show what they react to. Match motion across cuts. (hook-05, edit-06)
- Humour/light moments between dense technical stretches. (article-02)
- Text overlays for stats that are hard to show, or to label a new place the VO didn't introduce. (article-02)

## 5. Visuals: matching picture to words

- **SHOW THE THING.** Whatever the VO names, put it on screen *at that word*, big (zoom in). Put dull VO over visually interesting footage. (article-02)
- **4 ways to visualise any line** (edit-01): literal footage of it · illustrative/graphic (map, chart, text) · related context/B-roll · **metaphorical** (stock clip, meme, movie reference). Pick the strongest; vary across the video. *(three of four partly inferred — transcript patchy)*
- B-roll must match the **mood**, not just the subject. (edit-06)
- 1–2 fonts max, a signature style; edit HD, export 4K where possible. (hook-03)
- Colour grade for emotion (warm = nostalgia/past, cool/desaturated = tension/tragedy). (hook-03, edit-01)

## 6. Tone and pacing per scene (article-01, edit-02, hook-05)

| Emotional target | Cutting | Music | Camera/FX |
|---|---|---|---|
| Sad / reflective | Slow, longer holds | Slow, minor key, solo piano | Calm, slow push |
| Tense / doubt | Slow then sudden | Drone, ticking, major→minor shift | Hold, then punch |
| Energetic / exciting | Fast, on beat | Major key, drums | Crash zooms, whips |
| Reveal | Pause before, hold after | Drop out → hit | Punch-in |

## 7. Transitions

- **Default = clean cut.** Flashy transitions only at section changes / energy peaks. (article-02, edit-06)
- Cut on the beat drop; match motion across cuts. (edit-06)
- Section transition kit: **riser → whoosh → impact**; always resolve a riser into a hit/bass drop. (sfx-01, edit-04)
- Light leaks (Add/Screen), zoom-rotate blur (0→180° out, −180→0 in), whip pans — sparingly. (edit-06)
- Never the same whoosh on every cut. (sfx-01)

## 8. Sound design

**Five layers, each on its own named, colour-coded track (edit-04, sfx-01):** Dialogue/VO → Ambience → Foley → SFX → Music.

- **Emotion = lightning (single hits); mood = climate (the bed under the whole video).** (sfx-01)
- Lows = power/danger; highs = fragility/tension. A ticking clock builds more tension than loud music. (sfx-01)
- **Instrument map:** solo piano = memory/intimacy · high strings = longing · solo trumpet = isolation · synth drone = unease/void. (sfx-01)
- **Contrast editing:** drop everything before a big moment, then hit twice as hard. Silence is a tool. (sfx-01, article-02)
- Selectively raise one sound to make a moment (distant gunshots as everything else dips). (article-02)
- **Ambience** makes it real: switch it when location changes, fade it in. (edit-04)
- **Foley** for small actions (paper, keys, door) — substitutes fine if they sound right. (edit-04)
- SFX only where needed: whoosh = movement, impact = sudden event, pop/click = text/UI. (edit-04)
- "One sound universe per video" — a consistent palette. (sfx-01, approx.)

**Music**
- "Half the emotion comes from the song" — pick it first for montage pieces; cut to its beats. (edit-06)
- **Change track whenever the video covers something new or energy sags; fade the new track up so it's noticed, then down to bed level.** (article-02, hook-03)
- Under dialogue: duck *and* low-pass (~400 Hz, 200 Hz for stronger) so voice owns the mids. (edit-04)
- Stems: bass = impact, drums = pace, low-passed instruments = breathing room. (sfx-01)
- Clean musical ending: reverb tail ("Great Hall") then fade — never a hard chop. (sfx-01)

**Levels (sfx-01)**
| Element | Target |
|---|---|
| Voice | ≈ −6 dB peak |
| SFX | −12 to −5 dB |
| Music bed | ≈ −18 dB |
| Ceiling | never above −3 dBFS; never touch 0 |
Delivery loudness: −14 LUFS for YouTube (our standard).

**Mistakes:** one-ear dialogue, 100% noise reduction (robotic), same whoosh every cut, mixing on bass-heavy/wireless headphones, no silence. (sfx-01) Record 5 s room tone → noise profile → gentle reduction. (edit-04)

## 9. Dialogue / VO editing (article-02)
- Cut interviews to key moments but keep them natural — choppy is distracting.
- Remove filler and repeats; pick the best-flowing take.
- Slide VO in time so it lines up with what it references.

## 10. AI-assisted workflow (edit-05, sfx-01)
- Let AI do assembly (best takes, remove gaps/false starts, first sound pass); keep creative decisions human. Prompt: *"Review all footage and create a clean base cut. Select the strongest take for each point and remove mistakes, false starts, repeated sections and unusable clips."*
- Always check output against the delivery spec (aspect, length, resolution). Prefer editable timelines.

## 11. Business & growth notes (edit-03)
- Thumbnails A/B tested 3 at a time over 24–48 h.
- A short, honest subscribe ask can pay off (15–25k subs vs 3–4k without).
- Long docs: avg watch 12–13 min on 30–50 min videos; the first 30–50 s is the cliff.
- "Keep reinventing."

## 12. Practice system (edit-01, playlist-02/-06)
- 30-day challenge: save 1 reference/day, break down 1 video/day, 8–10 variations per edit.
- Story bank: name · use case · point · summary · rating. Homework for Life (note one story-worthy moment daily).

---

# PRE-FLIGHT CHECKLIST (run before every render)

**Story**
- [ ] One-sentence angle that challenges a belief
- [ ] Revelation list placed; best reveal not wasted in the first 5 s, but best *material* up front
- [ ] Every beat linked by "but/therefore"; each section ends on a jump-off question
- [ ] Ending loops back to the opener; no limp sign-off

**Hook (0–5 s)**
- [ ] Motion + striking image frame 1 · 3–5 bold words · ≥3 triggers · say/show/write

**Picture**
- [ ] Every noun the VO names is on screen at that word
- [ ] New visual info every 1–4 s; no static frame > 4 s
- [ ] Punch-ins on key lines; slow push on the rest
- [ ] Clean cuts by default; flashy transition only at section changes

**Sound**
- [ ] 5 layers on named tracks; ambience per location
- [ ] Music changes per section with a noticed fade-up; ducked + low-passed under VO
- [ ] Riser→hit at big moments; silence before the biggest reveal
- [ ] Varied whooshes; levels per table; −14 LUFS, ceiling −1 dBTP

---

# Applying this to Hindustan v2 (honest self-critique)

What v2 already does right: script-matched stills/clips, 30 SFX cues, two music beds, reveal held for the Indus scene.

What the playbook says to fix next time:
1. **Hook** — v2 opens on a map + title. Better: cold-open on the contrast ("The country called *Hindustan*… isn't where the Hindus' river flows") with 3–5 bold words and motion in frame 1.
2. **Visual density** — some scenes hold one plate for 8–10 s. Target a new visual every 2–4 s (detail crops, text pops, second image).
3. **Word-level sync** — sync each named thing (Herodotus, Shapur, Babur, Nehru) to the exact word, not scene start.
4. **Silence before the reveal** — drop music ~0.5 s before the Indus twist, then hit.
5. **Jump-off lines** — end each scene with a question the next answers.
6. **Ending** — loop back to the opening question instead of a summary.

## User feedback — Hollywood Legends 2026 v1 (2026-12-04)
Rated the mix about 5–6/10. These rules apply to every future video:
1. MIX CONSISTENCY: the volume must not swing. Ride or level the VO (dynaudnorm/compressor before the mix), use a gentle duck (no pumping sidechain), crossfade music beds of 2–4 s at matched loudness, and check short-term loudness (ebur128 S) for jumps above ~3 LU outside deliberate silence/hits.
2. NO SYNTHESIZED / AI-SOUNDING SFX or tunes. Do not use procedurally generated SFX (synth_sfx.py) or generated stingers. Use real recorded pro library SFX (Pixabay, Freesound CC0, Sonniss GDC bundles — commercial-OK). The intro tune after ~1 s sounded AI-made: cut it.
3. 16:9 FRAMING: every image/shot must sit right in the 16:9 frame. Never crop through the top of the head or drop the face toward the bottom. Use face-aware crops with headroom; prefer landscape sources; blur-fill only with the whole head and shoulders visible.
4. B-ROLL MUST HOOK: stock footage has to be visually striking (motion, light, depth). No dull filler.
5. NO WEAK SCENES AFTER THE HOOK: the empty-chairs shots before the script started felt useless. Go straight from the hook into strong content.
6. SFX ON EVERY BEAT + animations throughout. The user LIKED the outro's animated presentation (portrait grid), so do more of that style through the whole video.
7. Deliver on time and keep iterating.

---

# 03: Sound Design and Mix (detailed)

Main source: a 2h52m SFX workshop + a 20-min sound-design tutorial (notes in knowledge/sources/sfx-01, edit-04), plus user feedback.

## 1. The five layers (always all five)
| Layer | What | Typical level |
|---|---|---|
| VO | The narrator. Owns the mid range. | ≈ −6 dB peak, leveled |
| Ambience | Room tone, city, rain, wind, crowd, projector hum. Changes per location or mood. Fade in and out over 1–2 s. | −30 to −24 dB |
| Foley | Small real actions: paper, camera shutter, typewriter, footsteps, door, pen | −18 to −12 dB |
| SFX | Whooshes, impacts, risers, clicks and pops for text, map draws, ticks | −12 to −5 dB |
| Music | The emotional "climate" bed | ≈ −18 dB under VO, up to −10 dB in gaps |

## 2. What goes where (cue rules)
- **Every cut or photo change:** a subtle soft whoosh, swish or paper slide (vary them, never the same one twice in a row).
- **Text or keyword pop:** a soft click, pop or typewriter key.
- **Name / title card:** a low soft hit (felt boom), plus a piano note or chime if elegiac.
- **Map line drawing, counter rolling:** a pen scratch, mechanical tick, or digital counter roll.
- **Section change:** riser → whoosh → impact. Always resolve a riser into a hit.
- **Big reveal:** drop ALL sound 0.4–0.8 s before it (silence), then hit (impact + sub-boom + music re-entry).
- **Tension:** a ticking clock or low drone, not louder music.
- **Archive photo or film look:** projector whir or film-reel clatter ambience, with a shutter click on photo drops.
- **Ending:** a music reverb tail plus fade. Never a hard chop. Applause or a spotlight switch-off for tributes.

## 3. Sound palette
Use one "sound universe" per video: the same family of whooshes and hits throughout.
- Lows = power or danger. Highs = fragility or tension.
- Instrument map: **solo piano = memory**, **high strings = longing**, **solo trumpet = isolation**, **synth drone = unease**, drums = pace.

## 4. Where to get REAL professional SFX (commercial-OK)
| Source | Licence | Notes |
|---|---|---|
| **Sonniss GDC Game Audio Bundles** (sonniss.com/gameaudiogdc) | Royalty-free, commercial, no attribution | Tens of GB of pro recordings (Boom Library, etc.). Best quality. Download the yearly torrents/zips and pick by name. |
| **Pixabay Sound Effects** (pixabay.com/sound-effects) | Pixabay Content Licence: free commercial, no attribution | Good whooshes, risers, impacts, cinematic hits. **Pixabay impacts are often very hot (RMS −3…−5 dB): scale them to about 0.3 and normalize each SFX file before use.** |
| **Freesound** (freesound.org) | Filter **CC0 only** (or CC BY with credit) | Huge foley library. Search for "foley paper", "camera shutter", "projector", "room tone". Needs a free API key for downloads. |
| **Mixkit SFX** (mixkit.co/free-sound-effects) | Mixkit licence, free commercial | Clean UI clicks and whooshes. |
| **BBC Sound Effects** | RemArc licence = **non-commercial**: **DO NOT USE on a monetized channel** | — |
| **YouTube Audio Library** | Free for YouTube use | Download manually from YouTube Studio if the user can provide files. |

**Never** synthesize SFX with code (sine sweeps, noise bursts). They sound fake ("AI-like"). Never use AI-generated tunes or stingers.

## 5. Music (copyright-free, Content ID-safe as far as possible)
| Source | Licence | Use |
|---|---|---|
| **Kevin MacLeod / incompetech.com** | CC BY 4.0, credit required | Emotional: "Heartbreaking", "Lasting Hope", "Sad Trio", "Long Note Four", "Dark Times". Explainer: "Inspired", "Sovereign", "Volatile Reaction". Occasionally gets false Content ID claims; dispute using the licence. |
| **Musopen** (musopen.org) | PD recordings | Satie Gymnopédie No.1, Chopin Nocturnes (Op.9 No.2, Op.48, Op.15): classic tribute piano. |
| **Pixabay Music** | Pixabay licence | Cinematic, documentary, ambient. Check that each track's page has no "Content ID registered" note. |
| **Free Music Archive** | Per track. Use only CC BY / CC0 | — |
| **YouTube Audio Library** | Safe on YouTube | Best Content ID safety. |
Avoid: NC tracks, "No Copyright Sounds" tracks with Content ID, Epidemic/Artlist (paid licences tied to accounts).

**Music editing:** change the track whenever the section changes or the energy sags. Fade the new track up so it is noticed, then settle to bed level. Cut visuals on its beats in montage parts.

## 6. The mix recipe (ffmpeg, see templates/mix.py)
1. **Normalize every SFX file first** (peak about −6 dB) so one hot file cannot jump. Keep a per-file GAIN table.
2. **Level the VO** before mixing: `highpass=f=80, acompressor=threshold=-20dB:ratio=3:attack=5:release=120, dynaudnorm=f=250:g=15` (gentle), so the narrator has an even level.
3. **Music under VO:** carve space for the voice with a −3 dB EQ dip at 1–3 kHz on the music (`equalizer=f=2000:t=q:w=1:g=-3`). For dense VO stretches with busy music, a low-pass around 400 Hz on the music gives strong separation (playbook rule). Duck with a **gentle** `sidechaincompress=threshold=0.05:ratio=3:attack=80:release=900` (NOT ratio 5+/fast release, which pumps).
4. **Crossfade music sections** with `acrossfade=d=3` (2–4 s), with each bed pre-normalized to the same loudness (for example −20 LUFS) so changes do not jump.
5. amix all layers with `normalize=0`, then `alimiter=limit=0.8`.
6. **Two-pass loudnorm** to I=−14, TP=−1, LRA=11 (linear=true).
7. **QA:** run `ebur128` and inspect the short-term (S) values. Outside intentional silences or hits, S should not jump more than about 3 LU between neighbouring seconds, and VO sections should sit within about ±2 LU of each other.

---

# 04: Asset Sourcing (copyright-free, monetization-safe)

## Licence whitelist
✅ Public Domain · CC0 · CC BY (credit) · CC BY-SA (credit, same licence) · Pixabay Content Licence · Pexels Licence · Mixkit Licence · US Government works (NASA, DoD, NARA, Library of Congress "no known restrictions")
❌ CC BY-NC · CC BY-ND · "Editorial use only" · Getty, Shutterstock or AP previews · movie, TV, trailer or news footage · fan edits · anything with a watermark · images whose licence you cannot verify

**There is no "5-second fair-use rule."** Short clips of films still trigger Content ID and can demonetize. Do not use them on a monetized channel.

## Where to find what
| Need | Best sources | How |
|---|---|---|
| Real people (actors, leaders, scientists) | **Wikimedia Commons** (convention/red-carpet photos by Gage Skidmore and others, government photos, PD archives) | MediaWiki API: `list=search` in namespace 6, or `list=categorymembers` on `Category:<Name>`. Then `prop=imageinfo&iiprop=url|size|extmetadata` gives the licence, artist and URL. |
| Historic events, maps, documents | Wikimedia Commons, Library of Congress (loc.gov "free to use"), NARA, NASA, Internet Archive (PD films: prelinger, pre-1929) | Check each item's rights statement. |
| Cinematic B-roll (cities, nature, abstract, candles, film projectors, crowds, factories, ships) | **Pexels Videos**, **Pixabay Videos**, **Mixkit**, Coverr, Videvo (only items marked free + commercial) | Pexels API (free key) `api.pexels.com/videos/search?query=`, and Pixabay API (free key) `pixabay.com/api/videos/`. Download the 1920 or 4K file. |
| Stock photos (landscape, high quality) | Unsplash (Unsplash licence), Pexels, Pixabay | Prefer landscape orientation for 16:9. |
| World maps / flags | Natural Earth (PD), Wikimedia SVG maps | Animate the routes yourself with SVG + GSAP. |
| Data for charts | World Bank, IMF, UN Comtrade, official stats | Cite them in the video description. |
| Fonts | Google Fonts (OFL): Anton, Bebas Neue, Inter, Playfair Display, Cormorant | Bundle them locally. |

## Wikimedia Commons API etiquette (important)
- Send a descriptive **User-Agent** with contact information, or you get 403s.
- **Sleep 4–5 s between calls.** On HTTP 429, back off 20 s × attempt (up to 6 tries). Strip `?utm…` from file URLs and extensions.
- Ask for `iiurlwidth=1920` to get a thumbnail sized for video.
- Script: templates/commons.py (`cat` and `search` modes, which write JSON with url/licence/artist).

## Quality filter (reject list)
Reject: below 1000 px on the short side (unless the only option and the history is important), blurry, heavy JPEG artifacts, watermarks, people cut at the frame edge, eyes closed or awkward faces, dull composition, tiny subject.
Prefer: landscape, the subject large in frame, interesting light, depth, and **motion** for footage.

## Bookkeeping
- Append a row to CREDITS.md **when downloading**: file, author, licence, source URL, and for video the in/out timestamps used and length.
- At the end, generate DESCRIPTION_CREDITS.txt (paste-ready for YouTube) grouped by Music / Sound / Video / Photos, with licence links.

## Volume targets per video (about 8 min)
- 4–10 photos per main person or topic, plus 20–40 B-roll clips, plus 10–20 graphics (maps, counters, charts).
- Pull about 1.5× and pick the best on a contact sheet.

---

# 05: Pipeline and Tools (how the videos are actually built)

## Toolchain (open source; install in the sandbox)
| Tool | Purpose | Install |
|---|---|---|
| FFmpeg 7 | All cutting, grading, mixing, loudness, concat | `apt-get install -y ffmpeg` (usually preinstalled) |
| Node 22 + **HyperFrames** (HTML + GSAP → video renderer) | Main composition engine (used for the China and Legends videos) | `npx hyperframes init <proj> --non-interactive --example blank`, then inside it `npm i -D hyperframes && npm i gsap` |
| Remotion 4 (optional) | React-based alternative | `npm create video@latest` |
| GSAP 3 | Animation timelines | `npm i gsap` **in each project's own node_modules** (no symlinks: the render blocks outside files) |
| Python 3.12 venv + **faster-whisper** (+ `av<16`) | Word-level timestamps of the VO | `python -m venv .venv && .venv/bin/pip install faster-whisper "av<16"` |
| Pillow, OpenCV (`opencv-python-headless`) | Image prep, face-aware cropping | pip |
| Piper TTS (optional) | Scratch VO only. The real VO comes from the user (HeyGen/ElevenLabs/Fish). | pip `piper-tts` |
| Auto-Editor (optional) | Silence cutting for talking-head footage | binary release |

**ARM64 note:** HyperFrames has no linux-arm64 Chrome. Point `HYPERFRAMES_BROWSER_PATH` at Remotion's arm64 `chrome-headless-shell` (`npx remotion browser ensure` downloads it).

Verify the setup with a 5 s test composition render before real work.

## Project layout
```
projects/<slug>/
  SCRIPT.md  RESEARCH.md  CREDITS.md  DESCRIPTION_CREDITS.txt
  build.py      -> generates index.html (+ GSAP timeline) from shots/cues
  style.css     -> fonts, cards, grade overlays, keyword labels
  mix.py        -> 5-layer audio mix -> assets/audio/final_mix.wav
  credits.py    -> CREDITS.md + DESCRIPTION_CREDITS.txt from manifest.json
  cues.json  work/manifest.json  work/words.json
  assets/{img,video,audio,sfx,music,fonts}
  work/render_all.sh  work/post.sh  work/finish.sh
```

## Step by step (technical)
1. **VO prep:** `ffmpeg -i vo.mp3 -ar 48000 -ac 1 vo.wav`. Measure its duration; the video length = cold open + VO + outro tail.
2. **Word timings:** faster-whisper `small` (Hindi) or `small.en`/`base.en` (English), `word_timestamps=True`, `language=` set explicitly, `initial_prompt` with names. **Split the VO into chunks of about 60–90 s** (whisper stops early on long files). Run in the foreground per chunk, add the chunk offset, and merge into words.json. Then align the known script text to the words (fuzzy match) to get each keyword's time.
3. **Shot list → build.py:** each shot becomes a `<div class="clip" data-start data-duration>` holding an `<img>` or `<video>`, with one paused GSAP timeline registered as `window.__timelines["main"]`. Rules: no `Date.now()`, no unseeded random, no `repeat:-1`, no network. Load GSAP from `./node_modules/gsap/dist/gsap.min.js`. Only emit tweens for selectors that exist. Pan with `xPercent`/`yPercent` so transitions can use `x`.
4. **Motion vocabulary:** slow push (scale 1.0→1.08 over the shot), pan, punch-in (scale 1.0→1.18 in 0.25 s on a key word), 2.5D parallax (subject cut-out over a blurred background moving at different speeds), photo-card drop with shadow, grid assemble, counter roll, SVG map line draw (`strokeDashoffset`), light-leak overlay (screen blend), film-burn transition, zoom-blur whip.
5. **Image prep:** resize to working plates. For portraits, use a face-aware crop (OpenCV): eyes at about 1/3 from the top, headroom at least 8%, chin never cut. If the image is portrait-orientation, place it as a framed card on a blurred (σ≈14) darkened (×0.5) copy. Templates: prep_img.py.
6. **Render:** `npx hyperframes render --start S --end E -o /tmp/segK.mp4` in **chunks of about 85 s** (a 2 vCPU host takes about 12 min per chunk). **Always render to /tmp** (the faststart pass fails on network filesystems), then copy. Run long jobs as detached background scripts (render_all.sh), then wait or poll with a waiter script (finish.sh). Do not set a timeout on background jobs.
7. **Grade pass** (post.sh, per chunk): `eq=contrast=1.04:saturation=0.85, colorbalance=…, noise=c0s=6:c0f=t+u, vignette=angle=PI/7` → x264 veryfast CRF 18.
8. **Mix** (mix.py) → `final_mix.wav` at 48 kHz stereo, −14 LUFS / −1 dBTP (see 03).
9. **Assemble:** `ffmpeg -f concat -safe 0 -i list.txt -i final_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart master.mp4`. Share copy: `-c:v libx264 -preset veryfast -crf 22-23 -c:a aac -b:a 160k -movflags +faststart`.
10. **Verify:** compare the durations (output ≥ 99% of expected), `ebur128` loudness, and a contact sheet `fps=1/4,scale=320:-2,tile=5x5`. Look at it yourself before delivering.

## Known pitfalls (learned the hard way)
- Writing a render directly to /workspace fails at faststart with an I/O error. Render to /tmp.
- A gsap symlink to another project fails because the outside file is blocked. Install locally.
- Wikimedia 429: sleep 4–5 s between calls.
- Whisper on long audio stops early. Chunk it.
- Whisper tiny.en garbles South Asian names. Use `small` with an initial_prompt, or build timings from the known script.
- Piping Python through a heredoc that contains JSON breaks quoting. Write scripts to files.
- Never probe an mp4 while it is still being written (moov atom missing ≠ corrupt).
- Pixabay impact SFX are very hot. Normalize or scale them to about 0.3.

---

# 06: Pre-flight and Post-render QA (run every time)

## Before render
**Story**
- [ ] A one-sentence angle that challenges a belief (or the user's script, used exactly)
- [ ] Revelations placed deliberately. The best material is up front, but the biggest reveal is not wasted in the first 5 s.
- [ ] Beats linked by but/therefore. Each section ends on a jump-off question.
- [ ] The ending loops back to the opener. No limp sign-off.

**Hook (0–5 s)**
- [ ] Motion + a striking image in frame 1 · 3–5 bold words · at least 3 triggers · say/show/write
- [ ] NO filler between the hook and the first script line (no empty chairs, generic skylines or slow fades)

**Picture**
- [ ] Every noun the VO names is on screen at that word
- [ ] New visual information every 1–4 s (2–4 s elegiac). No static frame over 4 s.
- [ ] Punch-ins on key lines, slow push elsewhere
- [ ] **Every image correctly framed for 16:9:** whole head visible with headroom, eyes in the upper third, no chin or forehead cuts, no stretched images
- [ ] B-roll is striking (motion, light, depth). Every dull shot is replaced.
- [ ] Animated presentation through the whole video (grids, card stacks, parallax, maps, counters), not only the outro
- [ ] Clean cuts by default. Varied stylized transitions at section changes only.
- [ ] No captions or subtitles. Text = title, name + years, 2–4-word labels only. 1–2 fonts.

**Sound**
- [ ] All 5 layers present. Ambience changes with the location or mood.
- [ ] An SFX cue on every visual beat (cut, drop, pop, draw, counter, section change)
- [ ] ONLY real recorded library SFX. Nothing synthesized or AI-generated.
- [ ] Music changes per section with matched-loudness crossfades. Gentle duck, no pumping.
- [ ] Riser→hit at big moments. Silence before the biggest reveal.
- [ ] Varied whooshes. Levels per the 03 table.
- [ ] Licences: every asset in CREDITS.md. No NC/ND, no film/TV/trailer material.

## After render (measure, don't guess)
- [ ] `ffprobe` duration = expected (≥ 99%)
- [ ] `ebur128=peak=true`: I ≈ −14 LUFS (±1), true peak ≤ −1 dBTP
- [ ] Short-term loudness scan: no jumps over about 3 LU between neighbouring seconds outside intentional moments
- [ ] Contact sheets (`fps=1/4,scale=320:-2,tile=5x5`) for each part. Look at them: framing, dull shots, text overlap, black frames.
- [ ] Spot-check frames at the hook, every section change and the ending at full resolution
- [ ] The share copy is under about 150 MB with faststart
- [ ] Deliver: share mp4 + CREDITS.md + DESCRIPTION_CREDITS.txt + an honest list of weak spots and v2 ideas

---

# 07: Lessons from Past Videos (what worked and what didn't)

## 1. Hindustan explainer v1 (2026-12-01): text-only → "boring"
- Text on a plain background with TTS. The user rejected the style and set the rule: every video needs stock visuals, SFX, transitions and music.

## 2. Hindustan explainer v2 (2026-12-02): OK-level
- Commons stills with Ken Burns, 5 transition types, Pixabay SFX, a Kevin MacLeod bed ducked under the VO.
- Weak: opened on map + title (weak hook), held one plate for 8–10 s, synced to scene start rather than to the word, no silence before the reveal, summary ending.

## 3. China Exports explainer (2026-12-02): ★ GOLD STANDARD (user: "bahut shaandar")
- The user's own HeyGen Hindi VO. The angle: China is the #1 exporter (1978 reforms → WTO → $3.77T exports), BUT GDP per person is $13,900 vs the US $90,000 (the contrast twist).
- What made it work:
  - **Word-synced shot list** from faster-whisper (Hindi, Devanagari initial_prompt; tail transcribed separately).
  - **Keyword overlays** instead of captions (Anton for big words + Inter), 2–4 words.
  - **5-layer mix** with **4 music sections** following the arc, **silence before the twist**, and a GAIN table taming hot impacts.
  - A new visual every 2–3 s, with punch-ins on numbers.
  - Two-pass loudnorm to −14 LUFS.
- Ideas the user did not yet see (v2 candidates): real motion clips instead of stills, an animated world map of export routes, a punchier first 3 s, an animated $3.77T chart.

## 4. Hollywood Legends 2026 tribute (2026-12-04): good, mix 5–6/10
- 13 actors in reverse-chronological order, user-supplied English VO (Fish Audio), 8:29.
- Worked: name + years cards (Playfair), B&W/desaturated grade, grain, vignette, framed portraits on blurred fill, candles/projector B-roll, **the animated outro portrait grid (liked most)**, Satie/Chopin + Kevin MacLeod piano, applause and spotlight-off ending, a fully copyright-free credits block.
- Didn't work (now rules):
  1. Volume swings: too many music-bed switches (9) and a hard sidechain duck (ratio 5, fast release) pumping. Fix: fewer, longer beds, matched-loudness crossfades, a gentle duck, a leveled VO.
  2. **Synthesized SFX** (made with code) sounded AI-like. So did the intro "tune" after second 1. Fix: real library SFX only.
  3. Some portrait crops cut the head or set the face too low in 16:9. Fix: face-aware cropping with headroom.
  4. Empty-cinema-chair shots right after the hook were dead air. Fix: hook → straight into the first person.
  5. Stock B-roll sometimes dull (city skylines, buildings). Fix: only striking footage with motion and light.
  6. Want more animation through the middle, in the style of the outro grid.

## Formula that the user rates highest
Strong contrast hook → word-synced visuals every 2–3 s → keyword labels (no captions) → real pro SFX on every beat → music that follows the emotional arc, with silence before the twist → animated graphics (maps, counters, grids) → loop-back ending → steady −14 LUFS mix → fully copyright-free with credits.
