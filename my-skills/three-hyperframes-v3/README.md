# Three.js × HyperFrames Studio V3

Reusable agent skill plus executable-source starter kit. Default 9:16 / 1080×1920 / 30fps. All original V2 references and legacy knowledge retained. Creative guidance in SKILL.md and references/v3-director.md.

## Setup
Use Node >=22.19, FFmpeg/ffprobe and a supported Chromium/headless shell. From `engine/`:

```sh
npm install
npm test
npm run build -- --draft
npx hyperframes --help
npx hyperframes browser ensure
cd project
npx hyperframes lint
npx hyperframes check --help
npx hyperframes render --help
npx hyperframes render
```

Check CLI flags against installed release. Commit generated package-lock after successful dependency resolution. Package pins are proposed, not verified in this environment. The demo is a silent 15-second schematic draft with provisional words, NOT a final narrated video. For production create timeline based on examples/demo.json; obtain licensed/authorized VO and measured word timestamps, import via `python import_alignment.py timeline.json alignment.json voice.wav aligned.json`, review script and timing, then `npm run build -- aligned.json`. Build rejects unaligned final input and duration mismatches. Add actual music/SFX and final mix using V2 engineering/audio guidance, either within HyperFrames or external mix (not both).

## QA
From engine: `pip install playwright pillow`; `python inspect_browser.py --chromium /path/to/chromium --all` (optional all-frame DOM check, snapshots at sampled and flagged frames). This is a standalone browser test, not HyperFrames render certification. Run `scripts/frame_qa.py --help` from skill root to inspect actual encoded video. Review full playback, aesthetic defects and caption positioning manually. Revise source, render again, compare results. Browser diagnostics check text overflow and seek repeatability; no automatic object recognition or semantic scoring. `history.py` appends user-supplied observed performance metrics.

## Included
- Eight procedural scene types: assembly, network, comparison, building, product, timeline, particles, blueprint.
- Eight camera poses, five easing functions, six color/lighting style palettes, four caption treatments. These are simple configurable starters, not photorealistic production models.
- JSON validation, frame-based timing, adaptive caption fitting, SRT, audio duration checks, alignment import, browser inspector, original FFmpeg QA, metric log and six unit tests.
- Ten-hook creative playbook, narration direction, audio and rights rules, bounded agent-led repair loop.

## Verification and limitations
Six Node unit tests passed and JS syntax checked locally. npm registry DNS unavailable here; no dependencies installed, no lockfile generated, no actual Three.js or HyperFrames rendering tested. No MP4 or generated VO included. Advanced semantic auto-repair, object-aware camera/captions, live analytics, TTS API integration and large 50-scene library are roadmap items, not implemented. The sample timeline is provisional. Verify font availability and local HyperFrames compatibility before relying on final export.

Official reference: https://github.com/heygen-com/hyperframes and https://hyperframes.heygen.com/ ; paused GSAP timeline https://github.com/heygen-com/hyperframes/blob/main/docs/guides/gsap-animation.mdx ; Three.js seek integration should be verified against installed runtime, see https://github.com/heygen-com/hyperframes/issues/584 .
