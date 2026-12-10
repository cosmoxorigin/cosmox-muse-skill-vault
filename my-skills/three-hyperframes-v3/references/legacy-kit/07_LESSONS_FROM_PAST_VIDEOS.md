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
