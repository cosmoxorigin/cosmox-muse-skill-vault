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
