# Stage 7 — Assemble the Film with ffmpeg

## Purpose
Join the clips into 1 finished film, mix the VO at the correct timecodes, and export the final file to standard.

## Step 1 — Check the original audio of each clip
```bash
ffprobe -v error -show_entries stream=index,codec_type -of csv <clip.mp4>
```
- The clip has background audio (wind, music...) → **keep it**, duck it low under the VO.
- The clip is silent → mix the VO directly.

## Step 2 — Normalise all clips to the same standard
Resolution follows the ratio locked in Stage 0: 16:9 → 1280×720; 9:16 → 720×1280.
```bash
# 16:9:
ffmpeg -i <clip>.mp4 -vf "scale=1280:720,fps=24" \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 48000 <clip>_norm.mp4
# 9:16:
ffmpeg -i <clip>.mp4 -vf "scale=720:1280,fps=24" \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 48000 <clip>_norm.mp4
```
All clips must be the same 1280×720, 24 fps, AAC 48kHz audio before joining.

## Step 3 — Join the scenes
```bash
# list.txt: one line per clip: file '<clip>_norm.mp4' in scene order 1→N
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```
Thanks to the match-cut rule (last frame of N = first frame of N+1) the joins are almost invisible. If a shared frame lingers too long at a join, trim it with `-ss`/`-t` before joining.

## Step 4 — Mix the VO at the correct timecodes
Scene N (each scene D seconds) → VO placed at offset = (N-1)×D + 1 second:
```bash
ffmpeg -i joined.mp4 -i vo_scene1.mp3 -i vo_scene2.mp3 \
 -filter_complex "[1:a]adelay=1000|1000[a1];[2:a]adelay=11000|11000[a2]; \
 [0:a][a1][a2]amix=inputs=3:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac final.mp4
```
(`adelay` is in milliseconds: scene 2 starts at second 11 → delay 11000.)

## Step 5 — Verify the final file
```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height,r_frame_rate -of default=noprint_wrappers=1 final.mp4
ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1 final.mp4
```
Checklist: 1280×720 ✓, 24 fps ✓, both video + audio streams present ✓, total duration = N×D ✓. Watch it once from start to finish before handing it over.
