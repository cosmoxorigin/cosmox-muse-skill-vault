"""China exports explainer (v1). No captions (user rule 2026-12-02). Keyword labels only.
Timings are word-synced to the HeyGen VO (whisper small word timestamps)."""
import json
TOT = 84.5
P = "assets/plates/"; M = "assets/media/"
# (start, end, src, kind, motion, css-filter)
SHOTS = [
 (0.00, 1.05, M+"bund_a.mp4", "video", "punch", ""),
 (1.05, 2.05, P+"yangshan.jpg", "img", "push", ""),
 (2.05, 5.94, P+"cosco.jpg", "img", "push", ""),
 (5.94, 8.72, P+"foxconn.jpg", "img", "push", "grayscale(.4) brightness(.85)"),
 (8.72, 10.62, P+"deng1.jpg", "img", "o:42% 42%:1.0:1.12", "sepia(.35) contrast(1.1)"),
 (10.62, 12.48, P+"deng2.jpg", "img", "o:41% 40%:1.35:1.48", "sepia(.35) contrast(1.1)"),
 (12.48, 14.92, P+"coupons1980s.jpg", "img", "o:30% 50%:1.05:1.18", "sepia(.15)"),
 (14.92, 16.90, P+"usd100.jpg", "img", "o:30% 50%:1.0:1.15", ""),
 (16.90, 20.30, P+"futian_pano.jpg", "pano", "pan", ""),
 (20.30, 22.52, P+"elec_factory.jpg", "img", "push", ""),
 (22.52, 24.06, P+"maersk.jpg", "img", "push", ""),
 (24.06, 24.88, P+"highway.jpg", "img", "punch", ""),
 (24.88, 27.08, P+"crh.jpg", "img", "push", ""),
 (27.08, 29.44, P+"cargo_aerial.jpg", "img", "pull", ""),
 (29.44, 34.76, P+"pudong_pano.jpg", "pano", "pan", "brightness(.5)"),
 (34.76, 37.74, P+"yangshan.jpg", "img", "o:70% 60%:1.25:1.05", ""),
 (37.74, 40.30, P+"garment.jpg", "img", "push", ""),
 (40.30, 41.84, P+"madeinchina.jpg", "img", "punch", ""),
 (41.84, 43.82, P+"elec_factory.jpg", "img", "o:25% 55%:1.5:1.7", ""),
 (43.82, 44.98, M+"assembly.mp4", "video", "push", ""),
 (44.98, 47.30, P+"sz_night.jpg", "img", "push", "brightness(.55)"),
 (47.30, 53.86, M+"bund_b.mp4", "video", "none", "brightness(.4) blur(4px)"),
 (53.86, 57.06, P+"cosco.jpg", "img", "none", "brightness(.3) blur(8px)"),
 (57.06, 61.96, P+"farmer.jpg", "img", "push", "grayscale(.75) brightness(.6) contrast(1.1)"),
 (70.22, 72.10, P+"futian_pano.jpg", "pano", "pan", ""),
 (72.10, 72.92, P+"deng2.jpg", "img", "o:41% 40%:1.3:1.38", "sepia(.35)"),
 (72.92, 73.66, P+"usd100.jpg", "img", "push", ""),
 (73.66, 75.16, P+"crh.jpg", "img", "push", ""),
 (75.16, 76.96, P+"maersk.jpg", "img", "pull", ""),
 (76.96, 79.22, P+"pudong_pano.jpg", "pano", "pan", ""),
 (79.22, TOT, P+"farmer.jpg", "img", "o:50% 55%:1.0:1.14", "saturate(.8) brightness(.8)"),
]
PANO_W = {"futian_pano": 3534, "pudong_pano": 2376, "manhattan_pano": 4292}
# keyword overlays: (start, end, html, anim)
T = [
 (2.05, 5.94, '<div class="hscrim"></div><div class="hook"><div class="hk1">CHINA</div><div class="hk2">WORLD\'S <b>#1</b> EXPORTER</div></div>', "hook"),
 (4.96, 5.94, '<div class="how">HOW?</div>', "stamp"),
 (7.16, 8.72, '<div class="chipwrap tl"><span class="chip strike">ONE FACTORY</span></div>', "chip"),
 (9.06, 12.48, '<div class="year y1">1978</div>', "stamp"),
 (10.62, 12.48, '<div class="sub low s1">Reform &amp; Opening Up</div>', "up"),
 (14.06, 16.90, '<div class="chipwrap bl"><span class="chip">TRADE</span></div>', "chip"),
 (15.38, 16.90, '<div class="chipwrap bl2"><span class="chip hl">+ FOREIGN INVESTMENT</span></div>', "chip"),
 (18.06, 20.30, '<div class="label"><div class="lk">SPECIAL ECONOMIC ZONES</div><div class="ls">Shenzhen</div></div>', "up"),
 (22.52, 24.06, '<div class="chipwrap tl"><span class="chip">PORTS</span></div>', "chip"),
 (24.06, 24.88, '<div class="chipwrap tl"><span class="chip">ROADS</span></div>', "chip"),
 (24.88, 27.08, '<div class="chipwrap tl"><span class="chip">TRANSPORT</span></div>', "chip"),
 (29.86, 34.76, '<div class="year y2">2001</div>', "stamp"),
 (31.78, 34.76, '<div class="sub low big">JOINS THE <b>WTO</b></div>', "up"),
 (35.48, 37.74, '<div class="chipwrap tl"><span class="chip">GLOBAL SUPPLY CHAIN</span></div>', "chip"),
 (39.52, 41.84, '<div class="chipwrap tl"><span class="chip">EVERYDAY GOODS</span></div>', "chip"),
 (41.84, 44.98, '<div class="chiprow"><span class="chip c1">ELECTRONICS</span><span class="chip c2">COMPUTERS</span><span class="chip c3">MACHINERY</span></div>', "row"),
 (45.38, 47.30, '<div class="sub mid">According to the <b>WTO</b>…</div>', "up"),
 (47.30, 53.86, '<div class="bign"><div class="kick">CHINA\'S EXPORTS · 2025</div><div class="num"><span id="cnt1">$0.00</span><span class="unit"> TRILLION</span></div></div>', "up"),
 (53.86, 57.06, '<div class="bars"><div class="bar b1"><div class="fill f1"></div><div class="bl">CHINA</div><div class="badge">#1</div></div><div class="bar b2"><div class="fill f2"></div><div class="bl">USA</div></div></div>', "none"),
 (57.80, 61.96, '<div class="neq"><div class="n1">BIGGEST EXPORTER</div><div class="ne">≠</div><div class="n2">RICHEST COUNTRY</div></div>', "none"),
 (72.10, 72.92, '<div class="chipwrap bl"><span class="chip">REFORM</span></div>', "chip"),
 (72.92, 73.66, '<div class="chipwrap bl"><span class="chip">INVESTMENT</span></div>', "chip"),
 (73.66, 75.16, '<div class="chipwrap bl"><span class="chip">INFRASTRUCTURE</span></div>', "chip"),
 (75.16, 76.96, '<div class="chipwrap bl"><span class="chip hl">GLOBAL MARKETS</span></div>', "chip"),
 (79.22, TOT, '<div class="endc"><div class="e1">WORLD\'S #1 EXPORTER</div><div class="e2">PROSPERITY FOR <b>EVERYONE?</b></div></div>', "none"),
]
els, A = [], []
a = A.append
def motion(sel, kind, mot, s, d, pano=None):
    if kind == "pano":
        w = PANO_W[pano]; a(f'tl.fromTo("{sel}",{{x:0}},{{x:{-(w-1920)},duration:{d},ease:"sine.inOut"}},{s});'); return
    if mot == "push": a(f'tl.fromTo("{sel}",{{scale:1.0}},{{scale:1.12,duration:{d},ease:"none"}},{s});')
    elif mot == "pull": a(f'tl.fromTo("{sel}",{{scale:1.18}},{{scale:1.0,duration:{d},ease:"none"}},{s});')
    elif mot == "punch":
        a(f'tl.fromTo("{sel}",{{scale:1.14}},{{scale:1.04,duration:0.35,ease:"power3.out"}},{s});')
        a(f'tl.to("{sel}",{{scale:1.0,duration:{max(0.1,d-0.35):.3f},ease:"none"}},{s+0.35:.3f});')
    elif mot.startswith("o:"):
        _, org, s0, s1 = mot.split(":")
        a(f'gsap.set("{sel}",{{transformOrigin:"{org}"}}); tl.fromTo("{sel}",{{scale:{s0}}},{{scale:{s1},duration:{d},ease:"none"}},{s});')
z = 10
for i, (s, e, src, kind, mot, flt) in enumerate(SHOTS):
    d = round(e - s, 3); z += 2; sid = f"s{i}"
    st = f'z-index:{z};' + (f'filter:{flt};' if flt else '')
    if kind == "video":
        els.append(f'<video id="{sid}" class="clip media" src="{src}" muted playsinline data-start="{s}" data-duration="{d}" data-track-index="{i+1}" style="{st}"></video>')
    else:
        cls = "media pano" if kind == "pano" else "media"
        els.append(f'<img id="{sid}" class="clip {cls}" src="{src}" data-start="{s}" data-duration="{d}" data-track-index="{i+1}" style="{st}"/>')
    pano = src.split("/")[-1][:-4] if kind == "pano" else None
    motion("#" + sid, kind, mot, s, d, pano)
IDX = {round(s, 2): i for i, (s, *_r) in enumerate(SHOTS)}
# ---- split panel scene 61.96-70.22 (GDP per person) ----
s0, e0 = 61.96, 70.22
els.append(f'''<section id="gdp" class="clip scene" data-start="{s0}" data-duration="{round(e0-s0,3)}" data-track-index="60" style="z-index:{z+2};background:#05070b">
<div id="pl" class="panel"><img class="pimg" src="{P}sz_night.jpg" style="filter:brightness(.55)"/><div class="ptxt"><div class="pk">CHINA</div><div class="pn" id="cnt2">$0</div><div class="ps">GDP per person · 2025</div><div class="pbar"><div class="pfill pf1"></div></div></div></div>
<div id="pr" class="panel right"><img class="pimg" src="{P}manhattan_pano.jpg" style="filter:brightness(.55);object-position:60% 50%"/><div class="ptxt"><div class="pk">USA</div><div class="pn" id="cnt3">$0</div><div class="ps">GDP per person · 2025</div><div class="pbar"><div class="pfill pf2"></div></div></div></div>
</section>''')
a(f'tl.fromTo("#pl .pimg",{{scale:1.0}},{{scale:1.1,duration:{e0-s0:.2f},ease:"none"}},{s0});')
a(f'tl.fromTo("#pl .ptxt",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.5,ease:"power3.out"}},{s0+0.1:.2f});')
a('tl.fromTo("#cnt2",{opacity:0},{opacity:1,duration:0.15},64.5); tl.fromTo("#cnt3",{opacity:0},{opacity:1,duration:0.15},68.0);')
a('const c2={v:0}; tl.to(c2,{v:13900,duration:1.16,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt2").textContent="$"+(Math.round(c2.v/100)*100).toLocaleString("en-US")}},64.5);')
a('tl.fromTo(".pf1",{width:0},{width:108,duration:0.6,ease:"power3.out"},65.66);')
a('tl.fromTo("#pl",{width:1920},{width:960,duration:0.5,ease:"power2.inOut"},67.4);')
a('tl.fromTo("#pr",{xPercent:100},{xPercent:0,duration:0.5,ease:"power2.inOut"},67.4);')
a('const c3={v:0}; tl.to(c3,{v:90000,duration:0.72,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt3").textContent="$"+(Math.round(c3.v/1000)*1000).toLocaleString("en-US")}},68.0);')
a('tl.fromTo(".pf2",{width:0},{width:700,duration:0.8,ease:"power3.out"},68.72);')
a('tl.fromTo("#pr .pimg",{scale:1.0},{scale:1.08,duration:2.8,ease:"none"},67.4);')
a('tl.fromTo("#gdp",{scale:1.0},{scale:1.04,duration:0.3,ease:"power3.out"},68.72);')
# ---- overlays ----
for k, (s, e, html, anim) in enumerate(T):
    tid = f"t{k}"; zz = 500 + k
    els.append(f'<section id="{tid}" class="clip scene" data-start="{s}" data-duration="{round(e-s,3)}" data-track-index="{100+k}" style="z-index:{zz}">{html}</section>')
    if anim == "stamp": a(f'tl.fromTo("#{tid} > *",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"power4.out"}},{s});')
    elif anim == "up": a(f'tl.fromTo("#{tid} > *",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:"power3.out"}},{s});')
    elif anim == "chip": a(f'tl.fromTo("#{tid} .chip",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"}},{s});')
    elif anim == "hook":
        a(f'tl.fromTo("#{tid} .hk1",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"power4.out"}},{s});')
        a(f'tl.fromTo("#{tid} .hk2",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},2.94);')
    elif anim == "row":
        for j, t0 in enumerate((41.84, 42.84, 43.82), 1):
            a(f'tl.fromTo("#{tid} .c{j}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2)"}},{t0});')
# specific overlay anims
a('tl.fromTo(".strike",{"--strike":0},{"--strike":1,duration:0.3,ease:"power2.out"},8.08);')
a('tl.to(".hook",{y:-120,duration:0.3,ease:"power2.out"},4.96);')
a('const c1={v:0}; tl.to(c1,{v:3.77,duration:2.5,ease:"power2.out",onUpdate:()=>{document.getElementById("cnt1").textContent="$"+c1.v.toFixed(2)}},49.42);')
a('tl.fromTo(".bign .num",{scale:1},{scale:1.12,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"},51.92);')
a('tl.fromTo(".f1",{height:0},{height:640,duration:0.9,ease:"power3.out"},53.9);')
a('tl.fromTo(".badge",{scale:0,opacity:0},{scale:1,opacity:1,duration:0.35,ease:"back.out(2.5)"},54.4);')
a('tl.fromTo(".f2",{height:0},{height:360,duration:0.9,ease:"power3.out"},55.7);')
a('tl.fromTo(".bars .bl",{opacity:0},{opacity:1,duration:0.3},53.9);')
a('tl.fromTo(".n1",{opacity:0,y:40},{opacity:1,y:0,duration:0.45,ease:"power3.out"},58.2);')
a('tl.fromTo(".n2",{opacity:0,y:40},{opacity:1,y:0,duration:0.45,ease:"power3.out"},60.0);')
a('tl.fromTo(".ne",{scale:3,opacity:0},{scale:1,opacity:1,duration:0.3,ease:"power4.out"},60.98);')
a('tl.fromTo(".e1",{opacity:0,y:30},{opacity:0.75,y:0,duration:0.5,ease:"power3.out"},79.4);')
a('tl.fromTo(".e2",{opacity:0,y:40},{opacity:1,y:0,duration:0.6,ease:"power3.out"},80.34);')
# ---- section transitions ----
def sh(t): return "#s" + str(IDX[round(t, 2)])
els.append(f'<div id="flash" class="clip fx" data-start="0" data-duration="{TOT}" data-track-index="300" style="background:#fff;z-index:900;opacity:0"></div>')
els.append(f'<div id="dip" class="clip fx" data-start="0" data-duration="{TOT}" data-track-index="301" style="background:#000;z-index:901;opacity:0"></div>')
els.append(f'<div id="vig" class="clip fx vig" data-start="0" data-duration="{TOT}" data-track-index="302" style="z-index:450"></div>')
# 8.72 flash + whip into 1978
a('tl.fromTo("#flash",{opacity:0},{opacity:0.9,duration:0.08},8.66); tl.to("#flash",{opacity:0,duration:0.45},8.76);')
a(f'tl.fromTo("{sh(8.72)}",{{x:260,filter:"sepia(.35) contrast(1.1) blur(20px)"}},{{x:0,filter:"sepia(.35) contrast(1.1) blur(0px)",duration:0.4,ease:"power3.out"}},8.72);')
# 16.9 doors open
els.append('<div id="doors" class="clip fx" data-start="16.4" data-duration="1.4" data-track-index="303" style="z-index:700"><div class="door dl"></div><div class="door dr"></div></div>')
a('tl.fromTo("#doors .dl",{xPercent:-100},{xPercent:0,duration:0.45,ease:"power3.in"},16.42); tl.fromTo("#doors .dr",{xPercent:100},{xPercent:0,duration:0.45,ease:"power3.in"},16.42);')
a('tl.to("#doors .dl",{xPercent:-100,duration:0.75,ease:"power2.inOut"},16.95); tl.to("#doors .dr",{xPercent:100,duration:0.75,ease:"power2.inOut"},16.95);')
# 29.44 zoom-through
a(f'tl.to("{sh(27.08)}",{{scale:2.4,opacity:0,duration:0.4,ease:"power3.in"}},29.1);')
a(f'tl.fromTo("{sh(29.44)}",{{opacity:0}},{{opacity:1,duration:0.25}},29.44);')
# 44.98 dip
a(f'tl.fromTo("{sh(44.98)}",{{opacity:0}},{{opacity:1,duration:0.7,ease:"power1.out"}},44.98);')
# 61.96 push into gdp
a('tl.fromTo("#gdp",{xPercent:100},{xPercent:0,duration:0.45,ease:"power3.out"},61.96);')
# 70.22 blur dissolve
a(f'tl.fromTo("{sh(70.22)}",{{opacity:0,filter:"blur(16px)"}},{{opacity:1,filter:"blur(0px)",duration:0.8,ease:"power2.out"}},70.22);')
# end fade
a('tl.to("#dip",{opacity:1,duration:1.1,ease:"power1.in"},83.4);')

CSS = open("style.css").read()
html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOT}" data-width="1920" data-height="1080" data-fps="30">
{chr(10).join(els)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(A)}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
open("index.html", "w").write(html)
print("ok shots", len(SHOTS), "overlays", len(T))
