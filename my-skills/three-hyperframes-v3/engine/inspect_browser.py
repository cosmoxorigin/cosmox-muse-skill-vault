#!/usr/bin/env python3
"""Inspect deterministic browser frames. Requires pip install playwright pillow; chromium installed."""
import argparse, hashlib, json, threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
ap=argparse.ArgumentParser();ap.add_argument('--project',default=str(Path(__file__).parent/'project'));ap.add_argument('--chromium');ap.add_argument('--all',action='store_true');ap.add_argument('--out',default='browser-qa');a=ap.parse_args();project=Path(a.project).resolve();p=json.loads((project/'timeline.json').read_text());out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(project)));threading.Thread(target=server.serve_forever,daemon=True).start();issues=[];count=0
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=a.chromium,args=['--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader']);page=browser.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1);page.on('pageerror',lambda e:issues.append({'page_error':str(e)}));page.goto(f'http://127.0.0.1:{server.server_port}/index.html');page.wait_for_function('typeof window.__studioRenderAt === "function"');page.evaluate('document.fonts.ready');
  def seek(f):
   return page.evaluate('(t)=>{window.__studioRenderAt(t);return window.__studioDiagnostics}',f/p['fps'])
  def grab(f):
   seek(f);return page.screenshot(animations='allow')
  mid=p['duration_frames']//2;first=grab(mid);grab(0);grab(p['duration_frames']-1);second=grab(mid)
  if hashlib.sha256(first).digest()!=hashlib.sha256(second).digest():issues.append({'frame':mid,'defect':'seek regression: different pixels'})
  samples=set([0,p['duration_frames']-1]);
  for s in p['shots']:samples.update([s['start_frame'],(s['start_frame']+s['end_frame'])//2,s['end_frame']-1]);
  for w in p['words']:samples.add(min(p['duration_frames']-1,int(w['start']*p['fps'])))
  for f in (range(p['duration_frames']) if a.all else sorted(samples)):
   d=seek(f);count+=1
   if not d['captionFits'] or not d['headlineFits']:issues.append({'frame':f,'defect':'text overflow','details':d});page.screenshot(path=str(out/f'flag-{f:06}.png'))
   elif f in samples:page.screenshot(path=str(out/f'frame-{f:06}.png'))
  browser.close()
finally:server.shutdown()
report={'checked_frames':count,'all_frame_mode':a.all,'issues':issues,'scope':'DOM overflow and arbitrary-seek screenshot equality; not semantic aesthetic review or HyperFrames render verification'};(out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2));raise SystemExit(bool(issues))
