# Daily AI Story Reel — CosmoX Origin (SKILL.md)

Build the daily AI story reel for @cosmox_origin end to end: pick a fresh AI topic,
write a Hindi script, render real Three.js 3D visuals frame-by-frame in JavaScript,
add Helio voiceover + word-synced Hinglish captions, QA it, and publish to
Instagram + Facebook + Threads (+ Pinterest video pin).

Built from the real 2026-12-08 pipeline in this directory:
`2026-12-08-agent-alphaxiv/` (v1 text-card reel + v2 animated rebuild) and
`2026-12-08-anyshot-robot/` (full Three.js 3D reel). **Read those two run dirs
before starting a new reel** — they are the working reference, this file is the
map to them. Never invent a value this file does not give: if a value is not
here and not in the run dirs, mark it "confirm from the build dir".

---

## 1. Purpose + schedule

- **What:** one NEW AI story reel per day, in the style of the "99 phones in one
  bag" Google Maps reel (see `~/workspace/content-watch/googlemaps99/NOTES.md`).
- **When:** daily **19:00 Asia/Kolkata**. Cron id `cosmox-daily-ai-story-reel`
  (definition:
  `~/workspace/goals/1m-revenue-by-dec-2026/crons/daily/cosmox-daily-ai-story-reel__daily@19:00:00.md`,
  owner `goal:1m-revenue-by-dec-2026`, reports to chat
  `289bb5b0-a4a5-4791-9a6a-a05197bb8a21`).
- **Length/format:** 60–90 seconds, **9:16 vertical, 1080x1920, 30fps**,
  H.264 `yuv420p` + AAC. Filename MUST end with day and time:
  `<name>_DD-MMM-YYYY_HH-MM-AMPM.mp4`
  (e.g. `ai-story-anyshot-robot_08-Dec-2026_06-15-PM.mp4`).
- **Audio:** Hindi voiceover (Helio) + Hinglish on-screen captions.
- **Structure (99-phones):** hook question in the first 3 seconds, the story in
  simple words, a **twist or surprising payoff at the end**, one plain follow CTA
  ("Follow @cosmox_origin for one new AI story every day."). No DM/comment-for-
  resource promises. No invented stats, quotes, or dates.

## 2. Accounts + IDs (copy exactly)

| Destination | ID / handle |
|---|---|
| Instagram | @cosmox_origin — account-id `17841408371126983` |
| Facebook Page | CosmoX Origin — page-id `324872101219371` |
| Threads | @cosmox_origin — account-id `17841475949982054` |
| Pinterest | main @cosmoxorigin, board **"Cosmox Origin"** (video pin, after IG is live) |

Never show Facebook internal IDs to the user. Never post to any other account.

## 3. Topic picking (never repeat)

1. Pick ONE fresh NEW AI topic: a new AI tool, experiment, update, or a true AI
   story (like the 99-phones Google Maps experiment, Agent AlphaXiv, AnyShot).
2. Check `~/workspace/content-watch/daily-ai-reels/used-topics.json` FIRST.
   Already used (2026-12-08): **Agent AlphaXiv — "A Society of AI Scientists"**
   (published v2 on IG/FB/Threads 2026-12-08 17:30 IST) and **AnyShot robot**
   (built 2026-12-08, v1 + v2 — confirm publish state in the run dir before
   reusing).
3. Also check today's Cosmox articles and Sanskaar/EditByNilesh remakes so the
   topic never duplicates them.
4. Verify every core fact from **at least one credible source** (preprint,
   university page, reputable news/science outlet) before writing. Never copy
   source text verbatim.
5. **Log rule:** append the topic to `used-topics.json` ONLY after a confirmed
   publish, with `topic`, `date`, `status`, `video` path, and `ig`/`fb`/`threads`
   URLs. Format (copy from the existing file):
   ```json
   {"topic": "Agent AlphaXiv - A Society of AI Scientists",
    "date": "2026-12-08",
    "status": "published v2 on IG/FB/Threads 2026-12-08 17:30 IST",
    "video": "2026-12-08-agent-alphaxiv/ai-story-agent-alphaxiv_08-Dec-2026_05-03-PM.mp4",
    "ig": "https://www.instagram.com/reel/Dgr89edu64y/",
    "fb": "https://facebook.com/reel/1456702633285782/",
    "threads": "https://www.threads.net/t/18060152153807494"}
   ```
6. If no genuinely fresh, verifiable AI topic exists: post nothing and report
   honestly. Never pad with stale or invented content.

## 4. Script rules

- Write in your own words, Hindi/Hinglish, spoken style (not written Hindi).
  Reference scripts: `2026-12-08-anyshot-robot/script-hindi.txt` (8 sentences,
  ~71s) and `2026-12-08-agent-alphaxiv/script-hindi.txt` (16 sentences, ~90s).
- One strong angle only. Hook first ("Ek robot ne basketball mein pachas baar
  shot maara, aur ek bhi miss nahi hua."). Explain simply. Twist at the end
  (e.g. "basketball sirf ek demo hai — asli baat ye hai ki robot ab hawa mein
  aati cheez ko dekh kar, samajh kar, react kar sakta hai").
- Numbers: write Hindi words in the voiceover script ("pachas", not "50") —
  the on-screen captions may show digits.
- Keep abbreviations safe when splitting sentences (e.g. "MIT" must not split
  on the dot). The proven splitter is in `tts_chunks.py`:
  `re.split(r'(?<=[।.])\s+', text)`.
- Save as `script-hindi.txt` in the run dir.

## 5. Voiceover (Helio)

- Voice: **Helio**, voice id `avocado_v2:MAI_03`, language Hindi (`hi`),
  speed `105`. CLI: `/opt/hatch/bin/tts speak`.
- Chunk by sentence (see `2026-12-08-anyshot-robot/tts_chunks.py` — copy it,
  it is the working script). Per sentence:
  ```bash
  /opt/hatch/bin/tts speak --text "<sentence>" --voice avocado_v2:MAI_03 \
      --language hi --speed 105 --output voice/chunk_00.mp3
  ```
  Chunks are named `voice/chunk_00.mp3`, `voice/chunk_01.mp3`, … Skip a chunk
  only if the file already exists and is >1000 bytes. Any failure: print the
  last 500 chars of stderr, do not silently continue.
- Assemble `voice_full.mp3` with the ffmpeg concat demuxer. The run dirs use a
  `concat.txt` that alternates each chunk with a **0.1s silence** file
  (`silence.mp3`, duration 0.100000s, verified by ffprobe):
  ```
  file 'voice/chunk_00.mp3'
  file 'silence.mp3'
  file 'voice/chunk_01.mp3'
  file 'silence.mp3'
  ...
  ```
  Standard concat command (pattern used in this workspace):
  ```bash
  ffmpeg -y -f concat -safe 0 -i concat.txt -c copy voice_full.mp3
  ```
- TTS output is 24kHz. Convert to 44.1kHz mono WAV before caption timing and
  before any mix (voiceover-reel rule: never mix sample rates in one ffmpeg
  amix — resample everything to 44100 first, or mix in PCM):
  ```bash
  ffmpeg -y -i voice_full.mp3 -ar 44100 -ac 1 voice_full.wav
  ```
- **Timing source of truth:** use the DECODED WAV length for the timeline, not
  the MP3 ffprobe duration (MP3 estimates run ~0.7% short — the 99-phones
  build needed a x1.0074 caption scale for this reason).

## 6. Word timings + captions

- **Word timestamps:** faster-whisper, `base` model (fast; `small` is ~0.08x
  realtime on this VM — do NOT use `small` for long audio). Model path:
  `/home/hatch/workspace/reel-tx/models/base`, `device="cpu"`,
  `compute_type="int8"`, `language="hi"`, `word_timestamps=True`.
  Run with the venv Python: `~/workspace/.venvs/tx/bin/python`.
  Working script: `2026-12-08-agent-alphaxiv/whisper_words.py` (copy it):
  ```python
  from faster_whisper import WhisperModel
  model = WhisperModel("/home/hatch/workspace/reel-tx/models/base",
                       device="cpu", compute_type="int8")
  segments, info = model.transcribe("voice_full.wav", language="hi",
                                    word_timestamps=True)
  # -> word_times.json: {"duration": ..., "words": [{"word","start","end"}...],
  #                     "segments": [...]}
  ```
- **Captions file** `captions.json`: `{"sentences": [{"emoji": "🏀",
  "toks": ["Ek","robot",...], "w": [0, 15]}, ...]}` where `w` is the
  [first_word_index, last_word_index] into `word_times.json["words"]`.
  One emoji per sentence, matched to the spoken word. Build it from the script
  sentences (copy the structure from `2026-12-08-anyshot-robot/captions.json`).
- **Caption rendering (from `render.py`):** Gotham Bold 46, white rounded box
  (alpha 235, outline `(230,225,215)`, radius 36) at the bottom
  (`box_y0 = 1920 - 130 - box_h`), max line width 900px, chunk split at 78
  chars, line height 62, slide-up 24px over the first 0.18s of each chunk.
  Current spoken word is **orange** `(232,89,12)`, other words ink
  `(26,26,26)`. Emoji (50px, Noto Color Emoji) at the end of the last line.
  Word-to-token timing is interpolated from the sentence's word range
  (`tok_times` in `render.py` — copy that function, do not re-derive it).
- Captions sit at the BOTTOM ONLY. See §7 standing rules: no text at the top.
- Zero em dashes and zero en dashes in captions, scripts, and caption files.

## 7. THREE.JS 3D VISUALS (core — read this whole section)

This is what makes the reel: **real JavaScript-coded Three.js WebGL scenes,
rendered offline frame-by-frame. NOT AI-generated stills, NOT text cards.**

### 7.1 Why offline (do not try live capture)

- Live CDP screencast of WebGL on this VM (SwiftShader, no GPU) runs at
  **~0.3 fps** — impossible. Proven on the Lily videos
  (`~/workspace/lily-videos/`, see `render_frames.js`).
- Working method: deterministic `window.renderAt(sceneIdx, tLocal, tGlobal)`
  that poses EVERYTHING from time only, then renders ONE frame. A Puppeteer
  script sets `t`, waits, screenshots, repeats. No animation loop.

### 7.2 The scene file (`threejs/scene.html`)

Copy `2026-12-08-anyshot-robot/threejs/scene.html` as the template. Its
structure (adapt the objects to the new story, keep the architecture):

- `three.min.js` loaded locally from the same dir (do NOT use a CDN — the
  proxy blocks it; the file is `threejs/three.min.js` in the run dir).
- Renderer: `THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true})`,
  `outputColorSpace = THREE.SRGBColorSpace`. Viewport in v1: **540x380**;
  v2 (full-screen): **540x960** — see §7.6.
- Scene: `THREE.Scene` with background colour + `THREE.Fog`.
  Lights: `HemisphereLight` + `DirectionalLight` (sun) + a coloured rim light.
- Materials: `MeshStandardMaterial` palette — white `0xf2f2f0`, dark
  `0x2a2d34`, orange `0xe8590c` (Cosmox orange), grey `0x8a8d94`.
- Helpers in the file (reuse verbatim): `clamp`, `smooth` (smoothstep),
  `lerp`, `lerp3`, `parabola(p0, p1, h, t)` for ball/projectile arcs.
- **Robot builder** `buildRobot(darkBody)`: capsule torso, sphere head with
  glowing visor (`emissive 0x66ccff`), articulated shoulder/elbow/hip/knee
  groups, shadow circle on the floor. Joints are named groups (`J.shL`,
  `J.elR`, `J.hipL`, `J.knR`, `J.neck`, `J.torso`, `J.root`) so poses are
  pure rotation values.
- **Poses as data:** `NEUTRAL`, `SHOOT`, `CROUCH`, `CATCH`, `FADE`, `WAVE`,
  `CARRY` — each a dict of joint rotations. `mixPose(a, b, t)` interpolates;
  `poseAt([[t, pose], ...], ph)` keyframes a pose over a scene's progress
  `ph` (0→1). This is how the robot moves: keyframed poses, never a static
  model.
- **Scene definitions** `SCENES[i]`: each has
  - `cam(ph, t)` — returns `{pos: [x,y,z], look: [x,y,z]}`; the camera MUST
    move in every scene (orbit, dolly, pan, or sine drift — never a fixed
    camera),
  - `pose(ph)` — keyframed joint pose,
  - `ball(ph)` — projectile position via `parabola(...)`, or `null`,
  - `robot: [x, y, z]` base position, optional `robot2`, `traj` (trajectory
    dots), `env: 'arena' | 'home' | 'outdoor'`, `carryBox`.
  - `setEnv(mode)` switches background/fog/lighting per environment and
    toggles arena/home/scoreboard visibility.
- `SCENE_DUR`: per-scene durations in seconds (AnyShot:
  `[5.32, 9.20, 10.36, 8.06, 11.08, 12.56, 8.08, 6.15]`, total 70.81s).
  `scene_bounds.json` holds the same as `[[start, end], ...]` cumulative
  bounds — the renderer reads it to pick the scene for time `t`.
- Warm-up render `renderAt(0, 0, 0)` once so shaders compile, then set
  `window.__ready = true`. The render script waits for `__ready`.
- **Probe first:** `threejs/probe.js` loads the page, renders one frame per
  scene (`window.renderAt(si, tl, ...)`, 500ms settle, screenshot
  `threejs/probe-s{si}.jpg`), logs ms per scene. Look at the 8 probe frames
  before the full render — if a scene looks wrong, fix `scene.html`, never
  render 1000 frames of a broken scene.

### 7.3 The frame renderer (`threejs/render_threejs.js`)

Copy `2026-12-08-anyshot-robot/threejs/render_threejs.js`. Key values:

- Puppeteer: `require('/home/hatch/workspace/.test-tools/node_modules/puppeteer-core')`,
  `executablePath: '/home/hatch/.cache/ms-playwright/chromium-1243/chrome-linux64/chrome'`,
  `headless: true`, args:
  `['--no-sandbox', '--hide-scrollbars', '--mute-audio',
  '--force-device-scale-factor=1', '--enable-unsafe-swiftshader',
  '--window-size=540,380']` (v2 full-screen: `'--window-size=540,960'`).
- `page.setViewport({width: 540, height: 380})` — v2: `{width: 540, height: 960}`.
- Serve the run dir over HTTP (Chromium cannot load the page from disk
  reliably for this pipeline): from the run dir run
  `python3 -m http.server 8767` (port 8767 in the AnyShot build; Lily used
  8765 — any free port works, keep the URL in the script consistent),
  then `page.goto('http://127.0.0.1:8767/threejs/scene.html',
  {waitUntil: 'load', timeout: 120000})`, then
  `page.waitForFunction('window.__ready === true', {timeout: 60000})`.
- **Render at 15fps:** `FPS = 15`, `N = Math.floor(TOTAL_SECONDS * FPS)`
  (AnyShot: 1062 frames for 70.81s). Per frame:
  ```js
  const t = i / FPS;
  const si = sceneAt(t);                    // from scene_bounds.json
  const tl = Math.max(0, t - BOUNDS[si][0]);
  await page.evaluate((s, v, g) => window.renderAt(s, v, g), si, tl, t);
  await new Promise(r => setTimeout(r, WAIT));   // WAIT = 300 (ms)
  await page.screenshot({path: `threejs/frames/tj-${String(i).padStart(4,'0')}.jpg`,
                         type: 'jpeg', quality: 85});
  ```
- **Resume-safe:** skip any frame whose file already exists
  (`if (fs.existsSync(path)) { skipped++; continue; }`). If the VM restarts
  mid-render, just re-run the script — it resumes from the next missing
  frame. (Lily v3 died at 122/200 on a VM replacement; the resume loop
  restarted from the next missing frame, not from 0.)
- Observed speed on 2026-12-08: 1062 frames in ~25–30 min wall time.
  Budget ~30–45 min for a 60–90s reel. Do not promise it faster.
- Stop the HTTP server after the render.

### 7.4 Compositing (`render.py`)

Copy `2026-12-08-anyshot-robot/render.py` (or `render_v2.py` in the
AlphaXiv dir for the PIL-only variant). Architecture:

- Constants: `W, H = 1080, 1920`, `FPS = 30`. Palette:
  `CREAM (244,239,228)`, `INK (26,26,26)`, `ORANGE (232,89,12)`,
  `DARK (34,34,34)`, `GREY (120,116,108)`, `CARD (255,255,255)`.
- Fonts: `~/workspace/content-watch/fonts/` — `Gotham-Black.ttf`,
  `Gotham-Bold.ttf`, `Gotham-Medium.ttf` (Gotham-Book is `.otf`).
  Emoji: `/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf`.
- `TOTAL = <voiceover seconds> + 0.45`, `NFRAMES = int(TOTAL * FPS)`.
  `SCENES` maps sentence indices → scene (each with `start`/`end` derived
  from `captions.json` + `word_times.json`).
- Three.js frames are 15fps; the video is 30fps: each TJ frame is held for
  2 video frames — `tj = min(fi // 2, TJ_N - 1)` in `tj_big(fi)`.
  Frames are upscaled to a 1.18x Ken Burns layer (LANCZOS) and cropped with
  a moving window (`ken_burns`: even scenes zoom 1.00→1.06, odd scenes
  1.06→1.00, ±16px pan — copy the function; **never crop so the zoom-1.0
  frame cuts the subject**: the v2 QA caught a Ken Burns crop cutting ~58px
  off the visual top/bottom and fixed it so zoom 1.0 shows the full visual).
- Scene fades are **baked into the frames** (0.4s fade through cream at
  scene edges, `fade` in `render_frame`). Do NOT add an ffmpeg xfade on top
  — it would double-fade and drift captions (99-phones lesson). Also put
  `format=yuv420p` AFTER any xfade chain if one is ever used (xfade
  upconverts to yuv444p, which most phone players refuse).
- Extra motion (copy from `render.py`): 12 drifting dots + 4 rising
  plus-sparkles, stat count-up pills (e.g. `50/50`, `100%` over 1.1s with
  pop scale), expanding pulse ring on key reveals (1.2s).
- Render frames in parallel ranges if needed: `render.py <start> <end>`
  (the AnyShot build used 4 parallel ranges, `render_p1..p4.log`).
  Frames go to `frames/f{fi:05d}.png`.
- **Mux** (workspace-standard pattern; the 99-phones build used a single
  encode from PNGs, CRF 16, preset slow):
  ```bash
  ffmpeg -y -framerate 30 -i frames/f%05d.png -i voice_full.mp3 \
      -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p \
      -c:a aac -shortest <name>_DD-MMM-YYYY_HH-MM-AMPM.mp4
  ```
  Verify the result with ffprobe (§8). If the file's bitrate/quality looks
  off, re-check CRF against the v1/v2 outputs in the run dirs before
  changing it.
- **Cover:** hook frame at 1.2s (AlphaXiv pattern):
  ```bash
  ffmpeg -y -ss 1.2 -i <video> -frames:v 1 <name>-cover.jpg
  ```

### 7.5 HTTP server + viewport traps

- `page.setViewport()` alone can race with capture: also send the CDP
  `Emulation.setDeviceMetricsOverride` and pass `--window-size=W,H`, then
  `evaluate` `window.innerWidth/innerHeight` and abort on mismatch
  (proven on the Rose-Animation recorder, `~/workspace/rose-videos/`).
- Never `pkill -f "http.server 8765"` from a command containing that literal
  (it SIGTERMs itself) — kill by PID or use a pattern that does not match
  the calling shell.
- Chromium path: `/opt/meta-chromium/chrome` is BROKEN from exec. Always use
  the Playwright Chromium above.

### 7.6 STANDING VISUAL RULES (user's words — these override v1/v2 defaults)

These were set by Abhishek during the 2026-12-08 builds and are now the law
for every reel:

1. **Visuals must SHOW what's happening** ("jse wo dikhe kya ho rha h").
   Every scene is a 3D visualisation of its story beat (robot catching the
   ball, ball arcing into the hoop, scoreboard, home scene). No text-only
   scenes, no plain headline cards. If a scene does not show its beat, it
   is a defect.
2. **FULL-SCREEN animation** ("full screen animation try kro"). The Three.js
   scene fills the whole 1080x1920 frame edge-to-edge. The v2 full-screen
   renderer is `threejs/render_threejs_v2.js` + `threejs/scene_v2.html`
   (viewport 540x960). **The v1/v2 inset-card 3D frame treatment
   (`draw_frame_3d`: raised card behind the visual zone y 560..1320,
   trapezoid border, corner brackets) is SUPERSEDED — do NOT use it in new
   reels.** The visual zone is the full frame now.
3. **Subject moves in EVERY frame** ("Har frame robot movement kre").
   Robot (or the scene's subject) is never in a static pose: continuous
   keyframed motion + continuously moving camera. QA must prove it with a
   motion check (§8) — consecutive frames must visibly differ.
4. **NO text at the top** ("Ar uper se text hatao"). No headline, no title,
   no top branding in the video. The v1/v2 `draw_headline` (headline + sub
   at y~170) is REMOVED in current reels. Only the bottom Hinglish captions
   remain.
5. **Hyperframe:** subtle only — triple orange glow outline + a spark
   travelling the top edge, pulsing 0.9s on scene change
   (`draw_hyperframe` in `render.py`), and ONLY if it does not shrink the
   scene. If it conflicts with full-screen, drop it.
6. Captions stay readable: bottom overlay box only; if the 3D scene is busy
   behind the caption area, add a subtle gradient scrim behind the caption
   box, never over the subject.
7. Never AI-generate faces of real people. Real screenshots/visuals where
   the story needs them; designed 3D where it does not.

## 8. QA checklist (all must pass before any publish)

1. **Specs:** `ffprobe` the final MP4: 1080x1920, 30fps, H.264 yuv420p,
   AAC, duration = voiceover + ~0.45s, size sane (AlphaXiv v2: 89.85s,
   9.7 MB; AnyShot v1: 70.74s, 11 MB).
2. **Settled-frame sampling:** build a contact sheet (15–20 frames across
   all scenes, e.g. AlphaXiv `qa/contact_sheet.jpg`, `qa_v2/`). Check every
   scene: shows its story beat, no overlap, no cut-off text, captions
   readable and synced, no pill/card touching text.
3. **Motion check:** sample consecutive frames (e.g. 375 samples @2fps in
   the 99-phones QA). Median/mean frame diff must be >0 mid-scene; large
   jumps only at scene boundaries. A scene with no visible change between
   consecutive frames FAILS (§7.6 rule 3).
4. **Re-transcription:** extract audio and re-transcribe with faster-whisper
   `base` (see `qa_transcribe.py` in either run dir — copy it). Check:
   first words match the script hook, last words match the CTA
   ("...follow karo Cosmox Origin"), **no gaps >2.5s** between segments,
   last segment ends at the video end. If a gap is flagged, re-transcribe
   the slice before declaring it missing (99-phones: 3 flagged gaps all
   proved to be Whisper artifacts).
5. **Cover:** cover.jpg is the 1.2s hook frame, subject visible, no cut-off.
6. Fix every defect and re-render the affected range. Never upload a broken
   video. After any re-render, copy slides/frames to NEW filenames before
   attaching, to avoid attachment-cache confusion.
7. **Stat pills and scoreboards:** every stat pill, scoreboard, and count-up must show its FULL text in the contact sheet. The AnyShot v2 defect (Scene 4 scoreboard cut to '100% ACCURA') came from a pill touching the frame edge. Check all four edges of every pill before publishing.

## 9. Publishing (exact commands)

Post in order: **Instagram → Facebook → Threads**, then Pinterest.
Use `--retries 0` for instagram-cli writes. On a 429, stop ALL
instagram-cli calls.

### Instagram reel
```bash
instagram-cli post-feed --account-id 17841408371126983 --retries 0 \
  --file <abs path to mp4> --cover <abs path to cover.jpg> \
  --video-thumbnail-playback-offset-ms 1200 \
  --caption "$(cat caption-ig.txt)"
```
Verify live (do not report success from the submit alone):
```bash
instagram-cli post --account-id 17841408371126983 --id <media_fbid>
```
The returned JSON must show the caption, `visibility: public`, and the
`url` (e.g. `https://www.instagram.com/reel/Dgr89edu64y/`).

### Facebook Page
```bash
facebook-cli pages posts create --page-id 324872101219371 \
  --text "$(cat caption-fb.txt)" --privacy PUBLIC \
  --file <abs path to mp4>
```
Run as a SEPARATE exec call from Threads. FB caption must stay **<1,024
chars**. Verify the returned `post_url` (a `facebook.com/reel/<id>/` URL)
and `state: published`.

### Threads
```bash
threads-cli publish-post --account-id 17841475949982054 \
  --text "$(cat caption-threads.txt)" \
  --media-item '{"file":"<abs path to mp4>","cover":"<abs path to cover.jpg>"}'
```
Threads caption **~500 chars max**. Verify via profile listing (numeric
`t/` URLs may fail direct lookup with HTTP 400):
```bash
threads-cli profile-threads --account-id 17841475949982054 --limit 3
```
The newest entry must be the new post
(e.g. `https://www.threads.net/t/18060152153807494`).
**Threads first-hashtag rule (by design, NOT a bug):** Threads converts the
FIRST hashtag into its single topic tag and drops the `#`. Put the most
important hashtag FIRST. Never delete+repost for a missing `#` on the first
hashtag — reposting reproduces it exactly.

### LinkedIn mirror (immediately in the same run)

Mirror the reel to the Cosmox Origin LinkedIn Page (ID 14635473) as the Page, never the personal profile. Caption must read human, not AI-written, zero em dashes, max 3-5 hashtags. Never Stories. Any carousel slides need 1080x1080 square re-layouts for LinkedIn (feed crops 4:5 portrait slides top/bottom), never center-crop.

### Captions (write these files in the run dir first)

- `caption-ig.txt` — hook line + 2–3 line summary + "Follow @cosmox_origin
  for one new AI story every day." + hashtags (AlphaXiv IG caption is the
  template; AnyShot IG caption is the 3D-era template).
- `caption-fb.txt` — same minus hashtags, <1,024 chars.
- `caption-threads.txt` — compressed to ~500 chars, most important hashtag
  first (e.g. `#AI #Robotics #HumanoidRobot`).

### If a publish call fails or times out

Check that account's recent posts FIRST before any retry. If it is already
live, do NOT post again. Never create a duplicate to resolve uncertainty.
Track each destination separately (one may succeed while another fails).

### Pinterest video pin (after IG is verified live)

Pinterest has no CLI pin here — do it in the **browser** (main
@cosmoxorigin account, already signed in; never sign in to another
account): upload the actual MP4 as a **VIDEO pin**, board **"Cosmox
Origin"**, title = topic hook (e.g. "936 AI Agents Wrote 936 Research
Papers"), description = 2–3 lines + "Watch the full reel on Instagram
@cosmox_origin", link = the IG reel URL. Verify on the live pin page
(video plays, title/board correct) and report the pin URL
(e.g. `https://in.pinterest.com/pin/283656476528384089/`).
Then watermark it in
`~/workspace/goals/1m-revenue-by-dec-2026/hidden_files/pinterest-pinned-videos.json`
(copy the existing entries' shape; AlphaXiv is entry 15).

## 10. Publish tap rule (do not get this wrong)

- One-off posts need the user's **fresh explicit tap**: "OK" / "Krdo" /
  "oky" / "Upload" answering a direct "Post karun?". The daily 7 PM cron
  run itself is standing-authorized auto-post (no tap needed per run).
- A **declined approval card = final-declined**. Do NOT retry, do NOT post
  to the other destinations either. Only a fresh explicit retry/post
  instruction reopens it. A bare "Okay" does NOT re-authorize.
- When an approval card exists, only the in-app tap counts.
- Proven 2026-12-08: AlphaXiv v1's IG publish was declined on the card, so
  v1 stayed unpublished; v2 was posted only after his fresh "krdo upload".

## 11. Tools inventory (paths — copy exactly)

| Tool | Path / command |
|---|---|
| Instagram CLI | `instagram-cli` (post-feed, post, posts) |
| Facebook CLI | `facebook-cli` (pages posts create) |
| Threads CLI | `threads-cli` (publish-post, profile-threads) |
| TTS (Helio) | `/opt/hatch/bin/tts speak --voice avocado_v2:MAI_03 --language hi --speed 105` |
| Whisper | `~/workspace/.venvs/tx/bin/python` + faster-whisper, model `~/workspace/reel-tx/models/base` (base; `small` is at `.../models/small` — too slow, do not use) |
| Video | `ffmpeg`, `ffprobe` |
| Three.js render | `node` + `puppeteer-core` at `~/workspace/.test-tools/node_modules/puppeteer-core`, Chromium `~/.cache/ms-playwright/chromium-1243/chrome-linux64/chrome` (`/opt/meta-chromium/chrome` is BROKEN from exec — never use it) |
| HTTP server | `python3 -m http.server <port>` from the run dir (8767 AnyShot, 8765 Lily) |
| Fonts | `~/workspace/content-watch/fonts/` (Gotham-Black/Bold/Medium .ttf, Gotham-Book .otf); emoji `/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf` |
| Downloads (if needed) | `curl -k` (proxy needs `-k`); `yt-dlp --no-check-certificate` at `~/workspace/.venvs/tx/bin/yt-dlp` |

**Environment quirks (standing):**
- Work under `~/workspace`, NEVER `/tmp` (`/tmp` is a 512 MB tmpfs that
  fills fast).
- Proxy env vars can break httpx/huggingface_hub URL parsing (bracketed IPv6
  in `no_proxy` crashes httpx). `curl` and `yt-dlp` handle the proxy fine;
  download model files with `curl -L`, never let faster-whisper download.
- Bash: write `${i}` when a digit/underscore follows; write check scripts
  to a `.py` file, not nested heredoc one-liners; use Python `re.sub`
  instead of `sed` when the replacement contains `&`.
- Never pipe a Puppeteer shoot script's stdout to `head` (SIGPIPE kills
  node mid-run but exec still reports success) — redirect to a log file and
  confirm counts.
- A service restart can kill an exec mid-publish. Always verify live
  feed/stories before assuming success or retrying.
- `instagram-cli posts` listing can return stale data and more than
  `--limit`; rely on `used-topics.json` + direct post lookup. Its
  `created_at` timestamps are unreliable — trust media match.

## 12. File layout + naming

```
~/workspace/content-watch/daily-ai-reels/
  SKILL.md                     <- this file
  used-topics.json             <- append only after confirmed publish (§3.5)
  <YYYY-MM-DD>-<slug>/         e.g. 2026-12-08-anyshot-robot/
    script-hindi.txt           Hindi voiceover script (sentences)
    sentences.json             sentences list (from tts_chunks.py)
    voice/chunk_00.mp3 ...     Helio TTS chunks (sentence per chunk)
    voice_full.mp3 / .wav      assembled voiceover (44.1kHz wav for timing)
    silence.mp3                0.1s silence used between chunks
    concat.txt                 ffmpeg concat list (chunk, silence, chunk, ...)
    word_times.json            faster-whisper word timestamps
    captions.json              {sentences: [{emoji, toks, w:[a,b]}]}
    threejs/
      scene.html               Three.js scene (copy template, adapt objects)
      scene_v2.html            full-screen variant (540x960 viewport)
      three.min.js             local Three.js (never CDN)
      scene_bounds.json        [[start,end],...] per scene
      probe.js                 per-scene probe renderer
      probe-s0.jpg ...         probe frames (check before full render)
      render_threejs.js        offline frame renderer @15fps (540x380)
      render_threejs_v2.js     full-screen variant (540x960)
      frames/tj-0000.jpg ...   rendered TJ frames (resume-safe)
      frames_v2/               full-screen TJ frames
    render.py                  PIL compositor (frames + captions + fx)
    frames/f00000.png ...      composited 1080x1920 frames @30fps
    qa/                        contact sheets, transcripts, checks
    qa_transcribe.py           re-transcription QA script (copy it)
    caption-ig.txt / caption-fb.txt / caption-threads.txt
    <name>_DD-MMM-YYYY_HH-MM-AMPM.mp4        final video
    <name>_DD-MMM-YYYY_HH-MM-AMPM-cover.jpg  cover (1.2s hook frame)
```

**Order of work (checklist):** topic → verify facts → script → TTS chunks →
assemble voice → word timings → captions.json → Three.js scene → probe →
render TJ frames → composite frames → mux + cover → QA (§8) → publish
IG → FB → Threads → verify all live → Pinterest pin → used-topics.json →
log in `~/memory/YYYY-MM-DD.md` → report (video attached + 3 live links).

**Known history (do not repeat):** v1 AlphaXiv was text-card only (user:
"abi bs usme text lga hua h"); v2 added animation + 3D frame + hyperframe;
AnyShot v1 moved visuals to real Three.js but kept the inset frame + top
headline; AnyShot v2 (in progress 2026-12-08 evening) is the current
standard: full-screen, subject moving every frame, no top text
(`scene_v2.html`, `render_threejs_v2.js`, `frames_v2/` — verify state in
the run dir before reusing).
