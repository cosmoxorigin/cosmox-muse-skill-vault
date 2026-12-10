# Stage 2 — Discuss & Lock the Script (Story Bible)

## Purpose
Turn the user's vague idea into a single **Story Bible**, locking everything hard before drawing a single line. This is the "constitution" of the film — every later prompt quotes from it.

## Notes from Stage 0
- The scene count was already locked from the duration formula (duration ÷ 10, rounded up). Do not ask "how many scenes" again — only confirm it.
- The discussion and VO language = the language chosen in Stage 0.

## Discussion prompts (ask the user, one question at a time, briefly)
1. Who is the film about? (main character, age, personality, appearance)
2. What is the story in one sentence? (logline: who + wants what + obstacle + cost)
3. Where does the world take place? What is the visual style? (e.g. 2D Disney/Pixar, anime, 3D...)
4. How many scenes? How long is each scene? (suggestion: 8 scenes × 10 seconds = a film ~80 seconds)
5. What language is the VO? Storytelling narrator voice, or the character speaking for themselves?
6. Music: is there a main motif? (e.g. a lullaby → full orchestra at the climax)
7. Does the emotion in each scene go up or down? Where is the emotional peak?

## Template STORY.md (write it, then show the user for approval)
```markdown
# <FILM NAME> — Story Bible
*Description line: style, number of scenes, VO language*

## Logline
<1 sentence>

## Characters (CANONICAL LOCK — copy verbatim into every prompt)
- **<NAME> (age, role):** <detailed appearance description + personality + arc>

## World & Style Lock
<World, visual style, 16:9 1280x720, sound, music, VO>

## Continuity Rule
**Last frame of Scene N = first frame of Scene N+1 (match cut).**

### Scene N — "<Scene name>"
- Beat: <dominant emotion>
- First frame: <description>
- Last frame: <description> (= first frame of scene N+1)
- VO: "<line>"
- Music: <how the music develops>
```

## Locking rules
- The **Characters (CANONICAL LOCK)** section must be detailed enough to paste verbatim into a prompt without editing.
- Every scene must have a clearly described first frame + last frame — these are the raw material for the keyframes in Stage 3.
- VO per scene is only 1–2 sentences, simple, universal (easy to translate).
- Only move to Stage 3 after the user has approved STORY.md. Changing the script after drawing has started = starting over from the beginning.
