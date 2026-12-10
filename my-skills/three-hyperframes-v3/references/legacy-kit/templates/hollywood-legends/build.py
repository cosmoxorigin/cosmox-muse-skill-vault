"""Hollywood Legends We Lost in 2026 — tribute. Word-synced shot list -> HyperFrames index.html.
NO captions (user rule). Only name/years title cards + a few keyword labels.
All times below are VO time (whisper small word timestamps); OFF shifts them past the cold open."""
import json
OFF = 5.5                      # cold open length before VO starts
VO_LEN = 494.52
VO_END = OFF + VO_LEN          # 500.02
TOT = 509.5                    # mosaic fade, applause, switch-off, ~3 s black
I = "assets/img/"; M = "assets/media/"
XF = 0.5                       # crossfade inside a person

# ---- shot list: (vo_time, kind, src, opts) ----
# kinds: F=full-frame still, P=portrait layout (blurred plate + framed photo, 2.5D parallax),
#        V=video, T=title card (P layout + name/years), Q=quick hard cut (montage)
S = []
def F(t, img, mot="push", **o): S.append((t, "F", img, dict(mot=mot, **o)))
def P(t, img, pos="C", **o): S.append((t, "P", img, dict(pos=pos, **o)))
def V(t, vid, **o): S.append((t, "V", vid, o))
def T(t, img, name, years, **o): S.append((t, "T", img, dict(name=name, years=years, pos="L", **o)))
def Q(t, img, **o): S.append((t, "Q", img, o))

# INTRO
V(0.0, "c_proj_reel", flt="sepia(.25) brightness(.8)")
F(2.4, "gen_seats", mot="push")
P(7.0, "mcbride_2", pos="C")
P(11.0, "caine_5", pos="C")
P(14.1, "stewart_7", pos="C")
F(16.2, "gen_imax", mot="pull", flt="saturate(.55) brightness(.75)")
F(18.9, "gen_projectors", mot="push")
V(21.9, "c_rewind", flt="sepia(.3) brightness(.85)")
V(25.0, "c_candles_a", flt="brightness(.85)")
# CHI McBRIDE
T(27.04, "mcbride_2", "Chi McBride", "1961 – 2026")
F(32.4, "pl_chicago", mot="panR")
P(35.98, "mcbride_4", pos="R")
F(37.36, "mcbride_1", mot="push", org="35% 35%")
F(38.6, "mcbride_3", mot="push", org="78% 35%")
P(40.6, "mcbride_5", pos="R")
P(43.7, "mcbride_2", pos="C", bw=True)
F(47.06, "pl_la", mot="panL")
P(52.6, "mcbride_4", pos="L", bw2c=True)
V(55.9, "c_proj_mech", flt="sepia(.35) brightness(.7)")
# MICHAEL CAINE
T(59.6, "caine_2", "Michael Caine", "1933 – 2026")
F(64.2, "caine_8", mot="push", org="45% 48%")
P(67.78, "caine_3", pos="C")
F(71.0, "caine_1", mot="push", org="35% 45%")
F(72.56, "caine_7", mot="push", org="50% 60%")
P(75.4, "caine_6", pos="R")
F(77.86, "pl_london", mot="panR")
P(82.52, "caine_10", pos="R", bw=True)
F(85.6, "caine_4", mot="pull", org="45% 40%")
P(88.6, "caine_5", pos="C", bw2c=True)
# PATRICK STEWART
T(92.06, "stewart_2", "Patrick Stewart", "1940 – 2026")
F(96.0, "pl_mirfield", mot="panR")
P(97.84, "stewart_1", pos="C")
F(102.72, "stewart_5", mot="push", org="72% 50%")
P(104.62, "stewart_3", pos="R")
F(107.86, "pl_hollywood", mot="push")
V(111.4, "c_stewart", flt="grayscale(1) contrast(1.05)")
F(115.96, "gen_abandoned", mot="push", flt="brightness(.7) saturate(.6)")
P(118.62, "stewart_7", pos="R", label="Avengers: Doomsday")
F(122.22, "stewart_8", mot="push")
# RJ MITTE
T(125.06, "mitte_5", "RJ Mitte", "1992 – 2026")
F(129.6, "pl_jackson", mot="panR", flt="brightness(.8)")
P(131.94, "mitte_3", pos="C")
P(136.22, "mitte_2", pos="R")
F(138.78, "gen_flames", mot="push")
P(143.78, "mitte_6", pos="C", bw=True)
F(146.74, "mitte_4", mot="push", org="50% 40%", label="Disability advocate")
P(151.66, "mitte_1", pos="L", bw2c=True)
F(156.08, "gen_seats", mot="pull", flt="brightness(.7)")
# PETER CULLEN
T(159.0, "cullen_7", "Peter Cullen", "1941 – 2026")
F(163.0, "pl_montreal", mot="panR")
P(165.46, "cullen_4", pos="C", label="The voice of Optimus Prime")
P(167.88, "cullen_3", pos="R")
P(169.9, "cullen_5", pos="C")
F(174.06, "cullen_1", mot="push", org="60% 40%", bw=True)
V(179.2, "c_proj_reel", flt="sepia(.35) brightness(.7)")
F(182.0, "gen_reel", mot="push")
F(185.18, "cullen_2", mot="push", org="55% 45%")
F(189.0, "cullen_6", mot="push", org="20% 45%")
P(192.7, "cullen_7", pos="R", bw=True)
P(195.0, "cullen_3", pos="L", bw2c=True)
# TIM CURRY
T(196.28, "curry_1", "Tim Curry", "1946 – 2026")
F(201.2, "pl_grappenhall", mot="panR")
P(204.04, "curry_2", pos="C")
F(207.52, "gen_abandoned", mot="push", flt="brightness(.55) saturate(.4)")
F(209.6, "curry_5", mot="push", org="35% 45%")
F(212.62, "pl_la", mot="panR", flt="brightness(.85)")
P(218.14, "curry_6", pos="C", bw=True)
P(222.3, "curry_1", pos="R", bw2c=True)
F(226.6, "gen_marquee", mot="push")
# HAYDEN PANETTIERE
T(230.02, "panettiere_3", "Hayden Panettiere", "1989 – 2026")
F(234.3, "pl_palisades", mot="push")
P(237.34, "panettiere_6", pos="C")
P(240.06, "panettiere_4", pos="R")
F(242.62, "pl_greenville", mot="panR")
P(247.94, "panettiere_5", pos="C", bw=True)
P(251.38, "panettiere_2", pos="L")
P(254.76, "panettiere_1", pos="C", bw2c=True)
# SAM NEILL
T(259.98, "neill_4", "Sam Neill", "1947 – 2026")
F(264.0, "pl_omagh", mot="push")
F(267.12, "neill_2", mot="push", org="40% 40%")
P(270.1, "neill_3", pos="R")
F(272.26, "pl_sydney", mot="panR")
P(276.72, "neill_5", pos="C", bw=True)
P(281.18, "neill_1", pos="L")
F(285.56, "neill_6", mot="push", org="50% 45%", flt="sepia(.2)")
P(288.94, "neill_4", pos="C", bw2c=True)
# CHUCK NORRIS
T(294.72, "norris_2", "Chuck Norris", "1940 – 2026")
F(298.4, "pl_oklahoma", mot="panR")
P(300.54, "norris_4", pos="C")
P(303.0, "norris_1", pos="R")
P(305.28, "norris_9", pos="C")
F(308.86, "norris_3", mot="push")
F(310.68, "pl_kauai", mot="panR")
F(317.32, "norris_5", mot="push", org="30% 35%", bw=True)
F(321.38, "norris_8", mot="push", org="82% 40%")
P(325.4, "norris_2", pos="C", bw2c=True)
# ERIC DANE
T(329.16, "dane_1", "Eric Dane", "1972 – 2026")
F(334.0, "pl_sanfran", mot="panR")
P(337.6, "dane_2", pos="C")
P(340.88, "dane_4", pos="R")
P(343.1, "dane_3", pos="C", bw=True)
V(349.14, "c_rain", flt="grayscale(.6) brightness(.8)")
P(355.58, "dane_6", pos="C", label="ALS advocate")
P(361.7, "dane_5", pos="R")
P(364.4, "dane_1", pos="C", bw2c=True)
# ROBERT DUVALL
T(367.48, "duvall_1", "Robert Duvall", "1931 – 2026")
F(371.6, "pl_sandiego", mot="panR")
F(373.54, "duvall_7", mot="o", org="45% 85%", s0=1.0, s1=1.25)
F(377.58, "duvall_1", mot="o", org="45% 30%", s0=1.25, s1=1.4, bw=True)
F(382.08, "pl_middleburg", mot="panR")
P(387.26, "duvall_3", pos="C", bw=True)
F(390.8, "duvall_5", mot="push", org="65% 40%")
F(394.5, "duvall_8", mot="push")
P(397.6, "duvall_6", pos="C", bw2c=True)
# JAMES VAN DER BEEK
T(400.7, "vdb_2", "James Van Der Beek", "1977 – 2026")
F(404.6, "pl_cheshire", mot="push", flt="sepia(.2)")
P(406.86, "vdb_4", pos="C")
P(409.36, "vdb_5", pos="R")
P(411.36, "vdb_1", pos="C")
P(415.0, "vdb_3", pos="C", bw=True)
V(422.28, "c_candles_b", flt="brightness(.8)")
P(427.5, "vdb_4", pos="R", bw=True)
P(431.8, "vdb_2", pos="C", bw2c=True)
# CATHERINE O'HARA
T(436.52, "ohara_3", "Catherine O'Hara", "1954 – 2026")
F(440.4, "pl_toronto", mot="panR")
P(442.4, "ohara_1", pos="C")
P(444.42, "ohara_4", pos="R")
F(447.1, "ohara_5", mot="push", org="50% 45%")
F(450.48, "ohara_7", mot="push", org="50% 50%")
F(455.06, "pl_hollywood", mot="pull", flt="brightness(.8)")
F(460.98, "ohara_2", mot="push", org="45% 40%", bw=True)
F(466.98, "ohara_6", mot="push")
P(469.4, "ohara_3", pos="C", bw2c=True)
# OUTRO: the year in reverse, 13 faces
FACES = ["mcbride_2", "caine_2", "stewart_2", "mitte_5", "cullen_7", "curry_1", "panettiere_3",
         "neill_4", "norris_2", "dane_1", "duvall_1", "vdb_2", "ohara_3"]
for k, f in enumerate(FACES): Q(472.44 + k * 0.55, f)
V(479.6, "c_screen", flt="sepia(.3) brightness(.8)")
V(482.4, "c_candles_c", flt="brightness(.85)")
V(487.6, "c_proj_reel", flt="sepia(.35) brightness(.75)")
SECTIONS = [27.04, 59.6, 92.06, 125.06, 159.0, 196.28, 230.02, 259.98, 294.72, 329.16, 367.48, 400.7, 436.52]
MOSAIC_T = 491.74
SWITCH = 505.6  # spotlight switch-off  # "Which performance will you return to first?"

# ---------------- HTML generation ----------------
els, A = [], []
a = A.append
z = 10
starts = [s[0] + OFF for s in S]
burn_at = set(round(x + OFF, 2) for x in SECTIONS) | {round(472.44 + OFF, 2)}
quick = [s[1] == "Q" for s in S]
POSX = {"L": 150, "C": None, "R": None}
for i, (t, kind, src, o) in enumerate(S):
    st = t + OFF
    en = starts[i + 1] if i + 1 < len(S) else MOSAIC_T + OFF + 1.2
    hard = round(st, 2) in burn_at or kind == "Q" or (i > 0 and quick[i - 1])
    s0 = st if hard else st - XF
    d = round(en - s0, 3); z += 2; sid = f"s{i}"
    flt = o.get("flt", "")
    if o.get("bw"): flt = (flt + " grayscale(1)").strip()
    if o.get("bw2c"): flt = (flt + " grayscale(1)").strip()
    stl = f"z-index:{z};" + (f"filter:{flt};" if flt else "")
    if kind == "V":
        els.append(f'<video id="{sid}" class="clip media vid" src="{M}{src}.mp4" muted playsinline data-start="{s0:.3f}" data-duration="{d}" data-track-index="{i+1}" style="{stl}"></video>')
        a(f'tl.fromTo("#{sid}",{{scale:1.0}},{{scale:1.06,duration:{d},ease:"none"}},{s0:.3f});')
    elif kind in ("F", "Q"):
        els.append(f'<img id="{sid}" class="clip media" src="{I}{src}.jpg" data-start="{s0:.3f}" data-duration="{d}" data-track-index="{i+1}" style="{stl}{"object-position:50% 28%;" if kind=="Q" else ""}"/>')
        mot = o.get("mot", "push"); org = o.get("org", "50% 50%")
        if kind == "Q":
            a(f'tl.fromTo("#{sid}",{{scale:1.08}},{{scale:1.0,duration:{d},ease:"none"}},{s0:.3f});')
        elif mot == "push":
            a(f'gsap.set("#{sid}",{{transformOrigin:"{org}"}});tl.fromTo("#{sid}",{{scale:1.0}},{{scale:1.12,duration:{d},ease:"none"}},{s0:.3f});')
        elif mot == "pull":
            a(f'gsap.set("#{sid}",{{transformOrigin:"{org}"}});tl.fromTo("#{sid}",{{scale:1.14}},{{scale:1.0,duration:{d},ease:"none"}},{s0:.3f});')
        elif mot in ("panL", "panR"):
            x0, x1 = (60, -60) if mot == "panR" else (-60, 60)
            a(f'tl.fromTo("#{sid}",{{scale:1.06,x:{x0}}},{{scale:1.1,x:{x1},duration:{d},ease:"none"}},{s0:.3f});')
        elif mot == "o":
            a(f'gsap.set("#{sid}",{{transformOrigin:"{org}"}});tl.fromTo("#{sid}",{{scale:{o["s0"]}}},{{scale:{o["s1"]},duration:{d},ease:"none"}},{s0:.3f});')
    else:  # P / T: blurred plate + framed photo, opposite drift = 2.5D parallax
        pos = o.get("pos", "C")
        els.append(f'<section id="{sid}" class="clip pl pos{pos}{' tcard' if kind=='T' else ''}" data-start="{s0:.3f}" data-duration="{d}" data-track-index="{i+1}" style="{stl}">'
                   f'<img class="pbg" src="{I}{src}_bg.jpg"/><div class="pfw"><img class="pfg" src="{I}{src}.jpg"/></div></section>')
        dx = {"L": 26, "C": 0, "R": -26}[pos]
        a(f'tl.fromTo("#{sid} .pbg",{{scale:1.1,x:{-dx-20}}},{{scale:1.18,x:{-dx+20},duration:{d},ease:"none"}},{s0:.3f});')
        a(f'tl.fromTo("#{sid} .pfw",{{scale:1.0,x:{dx},y:8}},{{scale:1.07,x:{-dx//2},y:-8,duration:{d},ease:"none"}},{s0:.3f});')
    if not hard:
        a(f'tl.fromTo("#{sid}",{{opacity:0}},{{opacity:1,duration:{XF},ease:"sine.inOut"}},{s0:.3f});')
    if o.get("bw2c"):
        base = o.get("flt", "")
        a(f'tl.fromTo("#{sid}",{{filter:"{base} grayscale(1)"}},{{filter:"{base} grayscale(0)",duration:2.6,ease:"sine.inOut"}},{st+0.6:.3f});')
    if kind == "T":  # name / years card on the right
        cid = f"c{i}"; cd = round(min(en - st, 4.6) - 0.3, 3)
        els.append(f'<section id="{cid}" class="clip card" data-start="{st+0.5:.3f}" data-duration="{cd}" data-track-index="{200+i}" style="z-index:{700+i}">'
                   f'<div class="cscrim"></div><div class="cbox"><div class="cline"></div><div class="cname">{o["name"]}</div><div class="cyears">{o["years"]}</div></div></section>')
        b = st + 0.5
        a(f'tl.fromTo("#{cid} .cscrim",{{opacity:0}},{{opacity:1,duration:0.6}},{b:.3f});')
        a(f'tl.fromTo("#{cid} .cline",{{scaleX:0}},{{scaleX:1,duration:0.9,ease:"power2.out"}},{b:.3f});')
        a(f'tl.fromTo("#{cid} .cname",{{opacity:0,y:24,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:1.0,ease:"power2.out"}},{b+0.15:.3f});')
        a(f'tl.fromTo("#{cid} .cyears",{{opacity:0,x:-18}},{{opacity:1,x:0,duration:1.2,ease:"power2.out"}},{b+0.55:.3f});')
        a(f'tl.to("#{cid} .cbox, #{cid} .cscrim",{{opacity:0,duration:0.6,ease:"sine.in"}},{b+cd-0.65:.3f});')
        # light leak drifting over the title card
        lid = f"lk{i}"
        els.append(f'<div id="{lid}" class="clip leak" data-start="{st:.3f}" data-duration="4.2" data-track-index="{400+i}" style="z-index:{650+i}"></div>')
        a(f'tl.fromTo("#{lid}",{{opacity:0,x:-260}},{{opacity:0.55,x:0,duration:1.6,ease:"sine.out"}},{st:.3f});tl.to("#{lid}",{{opacity:0,x:220,duration:2.4,ease:"sine.in"}},{st+1.7:.3f});')
    if o.get("label"):
        lid = f"lb{i}"; lst = st + 0.5; ld = round(min(en - lst, 3.4), 3)
        els.append(f'<section id="{lid}" class="clip lab" data-start="{lst:.3f}" data-duration="{ld}" data-track-index="{300+i}" style="z-index:{760+i}"><div class="lbox"><span class="lbar"></span>{o["label"]}</div></section>')
        a(f'tl.fromTo("#{lid} .lbox",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:0.7,ease:"power2.out"}},{lst:.3f});tl.to("#{lid} .lbox",{{opacity:0,duration:0.5}},{lst+ld-0.55:.3f});')

# ---- film-burn / projector-flicker transitions at person changes ----
for k, b in enumerate(sorted(burn_at)):
    bid = f"fb{k}"; x = 30 + (k * 37) % 45; y = 25 + (k * 23) % 50
    els.append(f'<div id="{bid}" class="clip burn" data-start="{b-0.55:.3f}" data-duration="1.3" data-track-index="{500+k}" style="z-index:880;--bx:{x}%;--by:{y}%"></div>')
    a(f'tl.fromTo("#{bid}",{{opacity:0,scale:0.25}},{{opacity:1,scale:2.6,duration:0.55,ease:"power2.in"}},{b-0.55:.3f});tl.to("#{bid}",{{opacity:0,scale:3.4,duration:0.7,ease:"power2.out"}},{b:.3f});')
flick = f'<div id="flk" class="clip fx" data-start="0" data-duration="{TOT}" data-track-index="600" style="background:#000;z-index:870;opacity:0"></div>'
els.append(flick)
for k, b in enumerate(sorted(burn_at)):
    for j, (dt, op) in enumerate([(0.0, 0.0), (0.05, 0.55), (0.11, 0.1), (0.17, 0.4), (0.24, 0.0)]):
        a(f'tl.set("#flk",{{opacity:{op}}},{b+0.05+dt:.3f});')

# ---- COLD OPEN (0 – OFF): black -> projector on -> flicker faces -> 13 LEGENDS. ONE YEAR. -> flare ----
CO = ["caine_2", "stewart_2", "curry_1", "norris_4", "ohara_1", "duvall_1", "neill_1", "panettiere_3"]
els.append(f'<section id="beam" class="clip fx" data-start="0.55" data-duration="3.3" data-track-index="700" style="z-index:5;background:radial-gradient(ellipse at 50% 50%,#2a2218 0%,#000 70%)"></section>')
for k, f in enumerate(CO):
    t0 = 0.7 + k * 0.4
    els.append(f'<img id="co{k}" class="clip media" src="{I}{f}.jpg" data-start="{t0:.2f}" data-duration="0.4" data-track-index="{710+k}" style="z-index:{8+k};object-position:50% 28%;filter:grayscale(1) contrast(1.15) brightness(.95)"/>')
    a(f'tl.fromTo("#co{k}",{{scale:1.12,opacity:0.35}},{{scale:1.02,opacity:1,duration:0.4,ease:"power2.out"}},{t0:.2f});')
    a(f'tl.set("#flk",{{opacity:0.45}},{t0+0.30:.2f});tl.set("#flk",{{opacity:0}},{t0+0.36:.2f});')
els.append('<section id="hook" class="clip scene" data-start="3.9" data-duration="1.75" data-track-index="730" style="z-index:900;background:#000"><div class="hk"><span class="h1">13 LEGENDS.</span> <span class="h2">ONE YEAR.</span></div></section>')
a('tl.fromTo("#hook .h1",{opacity:0,y:20,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:"power2.out"},3.95);')
a('tl.fromTo("#hook .h2",{opacity:0,y:20,filter:"blur(10px)"},{opacity:1,y:0,filter:"blur(0px)",duration:0.5,ease:"power2.out"},4.45);')
a('tl.to("#hook .hk",{scale:1.06,duration:1.6,ease:"none"},3.95);')
els.append(f'<div id="flare" class="clip fx flare" data-start="4.9" data-duration="1.3" data-track-index="731" style="z-index:950;opacity:0"></div>')
a('tl.fromTo("#flare",{opacity:0,scale:0.4},{opacity:1,scale:1.6,duration:0.55,ease:"power2.in"},4.9);tl.to("#flare",{opacity:0,scale:2.4,duration:0.7,ease:"power2.out"},5.45);')

# ---- ENDING: mosaic of 13 portraits, slow fade, switch-off, black ----
ms = MOSAIC_T + OFF - 0.6
md = round(TOT - 3.0 - ms, 3)
cells = "".join(f'<div class="mc"><img src="{I}{f}.jpg"/></div>' for f in reversed(FACES))  # Jan -> Dec reading order
els.append(f'<section id="mosaic" class="clip scene" data-start="{ms:.3f}" data-duration="{md}" data-track-index="740" style="z-index:860;background:#050403;opacity:0"><div class="mgrid">{cells}</div></section>')
a(f'tl.fromTo("#mosaic",{{opacity:0}},{{opacity:1,duration:1.2,ease:"sine.inOut"}},{ms:.3f});')
a(f'tl.fromTo("#mosaic .mc",{{opacity:0,scale:0.94}},{{opacity:1,scale:1,duration:0.9,stagger:0.12,ease:"power2.out"}},{ms+0.3:.3f});')
a(f'tl.fromTo("#mosaic .mgrid",{{scale:1.0}},{{scale:1.05,duration:{md},ease:"none"}},{ms:.3f});')
a(f'tl.fromTo("#mosaic .mc img",{{filter:"grayscale(0)"}},{{filter:"grayscale(1)",duration:4.0,ease:"sine.inOut"}},{VO_END-0.5:.3f});')
a(f'tl.to("#mosaic",{{opacity:0.4,duration:4.4,ease:"sine.in"}},{VO_END+1.0:.3f});tl.set("#mosaic",{{opacity:0.12}},{SWITCH:.3f});tl.to("#mosaic",{{opacity:0,duration:0.35}},{SWITCH+0.02:.3f});')
els.append(f'<div id="vig" class="clip fx vig" data-start="0" data-duration="{TOT}" data-track-index="800" style="z-index:990"></div>')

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
# export cue sheet for the mixer
json.dump(dict(OFF=OFF, TOT=TOT, VO_END=VO_END, sections=[x + OFF for x in SECTIONS], outro=472.44 + OFF,
               mosaic=MOSAIC_T + OFF, switch=SWITCH, shots=[(round(s[0] + OFF, 3), s[1], s[2]) for s in S]), open("cues.json", "w"), indent=0)
print("shots", len(S), "elements", len(els))
