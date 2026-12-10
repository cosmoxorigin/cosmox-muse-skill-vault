# Stage 6 — Make the VO (Narration)

## Philosophy
The VO is a **storyteller**, not a reading machine. Each scene has only 1–2 sentences placed at the **start of the scene**, then silence is left for the images, sounds and music. Total VO should cover only ~50–60% of the film's duration. An emotionally climactic scene may need **no VO at all** — let the character/moment breathe on its own (e.g. a character sings after 10 years of silence, so the VO says only 1 opening line and then goes completely quiet).

## Step 1 — Write VO_SCRIPT.md
For each scene:
- **Timecode:** scene N starts at second (N-1) × scene length. The VO comes in ~1 second into the scene and ends ~2 seconds before the scene ends.
- **Versions:** in the language the user chose in Stage 0. In the original Vietnamese skill the script was written in English + Vietnamese; here, write it in the Stage 0 language, plus English if the user wants a second version for reference.
- **Direction:** note the tone/voice for the person recording (e.g. "drop lower at the end of the sentence", "a light laugh in the voice").
- `...` in the script = pause for one beat (~0.5 seconds).

Template for 1 scene:
```markdown
## SCENE N — "<Name>" (start–end)
*VO enters at X, ends before Y.*
**<Language chosen in Stage 0>:** <line>
**EN:** <English line, if a second version is wanted>
*Direction: <voice direction>*
```

## Step 2 — Record the VO
**Option A: TTS (fast, for a draft)**
```bash
/opt/hatch/bin/tts speak --voice <voice-id> --language <en|vi> \
  --output <project>/audio/vo_sceneN.mp3 --text-stdin <<< "<VO line>"
```
- Choose a voice: see the catalog `/opt/hatch/skills/voice-selector/voice_source.json` (a warm narrator voice, storytelling). An English voice reading Vietnamese is usually not as accurate as a native voice — listen first.
- Pass the text via `--text-stdin`, do not paste it into the argument.
- Check the duration: `ffprobe -show_entries format=duration` — the VO line must be shorter than the scene containing it.
- Note for this user: for vertical reels, Hindi voice + Hinglish on-screen text is the usual preference. A short film's VO follows the language chosen in Stage 0 — use Hindi voice only if that is what Stage 0 locked. Do not switch the film's VO language on assumption.

**Option B: User records externally (higher quality)**
- Give the user VO_SCRIPT.md + spec: WAV 48kHz, record without background music, read 2–3 takes per line.
- A TTS sample file can be given to the user as a reference for the reading rhythm.

## Checklist
- [ ] VO_SCRIPT.md has the chosen language + timecodes + direction for every scene
- [ ] Each VO file is shorter than the scene containing it
- [ ] Listened to the whole thing, no line is cut off mid-sentence
