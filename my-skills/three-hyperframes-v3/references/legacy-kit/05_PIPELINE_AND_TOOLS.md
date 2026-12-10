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
