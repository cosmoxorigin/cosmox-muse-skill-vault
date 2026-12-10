#!/usr/bin/env python3
"""Import actual measured words from a Whisper-style segments/words JSON. Never invent timing."""
import argparse,json,math
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('timeline');p.add_argument('alignment');p.add_argument('audio');p.add_argument('output');a=p.parse_args();t=json.loads(Path(a.timeline).read_text());raw=json.loads(Path(a.alignment).read_text());words=raw if isinstance(raw,list) else raw.get('words') or [w for s in raw.get('segments',[]) for w in s.get('words',[])];out=[];prev=0
for w in words:
 text=str(w.get('word',w.get('text',''))).strip();start=float(w['start']);end=float(w['end']);
 if not text or not all(map(math.isfinite,[start,end])) or start<prev-1e-8 or end<=start or end>t['duration_frames']/t['fps']:raise SystemExit('Invalid timing; revise timeline or alignment, no clipping')
 out.append(dict(text=text,start=start,end=end));prev=end
if not out:raise SystemExit('No measured words')
import os
if not Path(a.audio).is_file():raise SystemExit('Audio missing')
t.update(words=out,audio=os.path.relpath(Path(a.audio).resolve(),Path(a.output).resolve().parent),timing_status='aligned');Path(a.output).write_text(json.dumps(t,ensure_ascii=False,indent=2));print('Imported timing; review transcript against approved VO before final build.')
