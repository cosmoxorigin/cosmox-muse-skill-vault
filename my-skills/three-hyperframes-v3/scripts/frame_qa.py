#!/usr/bin/env python3
"""Decode full video, flag candidate black/freeze spans, measure audio, save probe."""
import json, subprocess, sys
from pathlib import Path

def run(args): return subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
if len(sys.argv)!=3: sys.exit('usage: frame_qa.py video.mp4 output_dir')
video=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
p=run(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(video)])
if p.returncode: sys.exit(p.stderr)
(out/'probe.json').write_text(p.stdout)
d=json.loads(p.stdout); vs=next((s for s in d['streams'] if s['codec_type']=='video'),None)
if not vs: sys.exit('no video stream')
check=run(['ffmpeg','-hide_banner','-nostats','-xerror','-i',str(video),'-map','0:v:0','-an','-vf','blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-60dB:d=0.5','-f','null','-'])
(out/'frame_decode.log').write_text(check.stderr)
flags=[line for line in check.stderr.splitlines() if 'black_start:' in line or 'freeze_start:' in line or 'freeze_end:' in line or 'freeze_duration:' in line]
au=run(['ffmpeg','-hide_banner','-nostats','-i',str(video),'-vn','-af','ebur128=peak=true','-f','null','-'])
(out/'audio_loudness.log').write_text(au.stderr)
summary={'width':vs.get('width'),'height':vs.get('height'),'fps':vs.get('avg_frame_rate'),'decoded_frames':vs.get('nb_read_frames'),'duration':vs.get('duration',d['format'].get('duration')),'video_decode_ok':check.returncode==0,'audio_analysis_ok':au.returncode==0,'candidate_flags':flags,'note':'Candidate flags require human review; not a full aesthetic or technical pass.'}
(out/'frame_qa_summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2)); sys.exit(0 if check.returncode==0 and au.returncode==0 else 1)
