#!/usr/bin/env python3
"""Dependency-free structural timeline validation; no subjective QA claims."""
import json, sys
from pathlib import Path

def validate(d):
    errors=[]
    w,h,fps,total=(d.get(k) for k in ('width','height','fps','duration_frames'))
    if not all(type(x) is int and x>0 for x in (w,h,fps,total)):
        return ['width, height, fps, duration_frames must be positive integers']
    if w*16!=h*9 and not d.get('aspect_override_reason'):
        errors.append('non-9:16 requires aspect_override_reason')
    if d.get('timing_status') not in ('provisional','aligned'):
        errors.append('timing_status must be provisional or aligned')
    shots=d.get('shots',[]); last=0; ids=set()
    required='id vo anchor subject layers visual_change camera animation caption caption_region transition sfx purpose'.split()
    for i,s in enumerate(shots):
        label=f'shot {i+1}'
        for k in required:
            if k not in s or s[k] is None or s[k]=='': errors.append(f'{label}: missing {k}')
        sid=s.get('id')
        if sid in ids: errors.append(f'{label}: duplicate id')
        ids.add(sid)
        a,b=s.get('start_frame'),s.get('end_frame')
        if type(a) is not int or type(b) is not int or a!=last or b<=a or b>total:
            errors.append(f'{label}: invalid/noncontiguous interval [{a}, {b})')
        if type(b) is int: last=b
        cam=s.get('camera',{})
        if not isinstance(cam,dict) or any(k not in cam for k in ('lens','position','target','motion')): errors.append(f'{label}: incomplete camera')
        r=s.get('caption_region')
        if not isinstance(r,list) or len(r)!=4 or not all(type(x) in (int,float) for x in r): errors.append(f'{label}: invalid caption region')
        else:
            x,y,rw,rh=r
            if min(x,y)<0 or min(rw,rh)<=0 or x+rw>w or y+rh>h: errors.append(f'{label}: caption outside canvas')
            if w==1080 and h==1920 and (x<90 or x+rw>900 or y<220 or y+rh>1500) and not s.get('safe_zone_override_reason'): errors.append(f'{label}: caption outside default safe area')
    if not shots or last!=total: errors.append('shots must cover entire timeline')
    return errors

if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit('usage: validate_timeline.py timeline.json')
    try: errors=validate(json.loads(Path(sys.argv[1]).read_text()))
    except (ValueError, TypeError, OSError, AttributeError) as e: sys.exit(f'Invalid timeline: {e}')
    print('\n'.join(errors) if errors else 'PASS: structural timeline checks only')
    sys.exit(bool(errors))
