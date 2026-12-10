# Three.js × HyperFrames Studio v2.0

Reusable agent skill, upgraded from VIDEO_MASTER_KIT. Not a finished video or preinstalled rendering engine.

## Install / use
Unzip the folder. For agents supporting filesystem skills, place the folder in that agent's configured skills location (verify its installation instructions); otherwise upload the ZIP to a project and ask the agent to extract it and read SKILL.md. Installation has not been performed remotely. The legacy source kit is preserved under references/legacy-kit; its 16:9 and no-caption instructions are superseded.

Paste this prompt:

> Load three-hyperframes-studio/SKILL.md and its references. Create a premium 9:16 video from the topic below. Work through all gates: research, five hook options, voiceover script, narration alignment, frame-accurate shot list, Three.js visuals, cinematic camera, animation, engaging word-highlight captions, sound mix, HyperFrames render, QA and revision. Deliver the actual video and editable source if the environment supports rendering. Do not stop at a plan when I request production. Topic: [topic]. Audience: [optional]. Language: [optional]. Duration: [optional]. Brand/assets: [optional].

## Included
- SKILL.md — master workflow, defaults and output contract.
- references/direction.md — scripting, retention, camera, typography, captions and publishing copy.
- references/engineering.md — seek-based rendering architecture, illustrative Three.js code and verified documentation pointers.
- references/quality.md — quality rubric, frame inspection, audio checks and revision loop.
- templates/timeline.example.json — example 15s shot plan; estimated timing, not a rendered video or actual aligned captions. The caption field is a creative cue, not a final subtitle transcript.
- scripts/validate_timeline.py — structural validator.
- scripts/frame_qa.py — FFmpeg/ffprobe full decode and candidate flags, plus loudness log.
- references/legacy-kit/ — unmodified source archive content, including past examples and knowledge notes.

## Run checks
`python scripts/validate_timeline.py templates/timeline.example.json`

`python scripts/frame_qa.py path/to/master.mp4 path/to/qa`

Requires Python 3; second command needs FFmpeg/ffprobe. Browser rendering requires separately installed HyperFrames, Three.js, GSAP and compatible Chromium; voiceover requires user audio or authorized TTS. This package is an instruction skill with utilities, not a turn-key video renderer. Runtime Three.js/HyperFrames integration must be implemented and smoke-tested per project.
