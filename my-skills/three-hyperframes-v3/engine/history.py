#!/usr/bin/env python3
"""Append observed metrics; no simulated retention or claims of causation."""
import argparse,json,datetime
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('record');p.add_argument('--history',default='production-history.jsonl');a=p.parse_args();r=json.loads(Path(a.record).read_text());required=['video_id','platform','hook_id','published_at','observed_at','views'];
if any(k not in r for k in required):raise SystemExit('Missing required fields')
if not isinstance(r['views'],int) or r['views']<0:raise SystemExit('Invalid views')
for k in ['hold_3s','completion_rate']:
 if k in r and not 0<=r[k]<=1:raise SystemExit(k+' must be a fraction')
with open(a.history,'a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
