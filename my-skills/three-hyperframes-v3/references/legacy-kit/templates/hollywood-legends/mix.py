"""5-layer mix: VO / ambience / foley / SFX / music. Beds change every 2-3 people (solo piano under
Mitte, Panettiere, Dane, Van Der Beek), ducked under VO by sidechain. Two-pass loudnorm to -14 LUFS, TP -1."""
import json, subprocess, os, re
cues = json.load(open("cues.json"))
OFF, TOT, VO_END = cues["OFF"], cues["TOT"], cues["VO_END"]
SEC = cues["sections"]; OUTRO = cues["outro"]; MOS = cues["mosaic"]; SW = cues["switch"]
A = "assets/audio/"; X = "assets/sfx/"; CACHE = "work/norm/"
os.makedirs(CACHE, exist_ok=True)
VO = A + "vo.wav"
b = lambda k: SEC[k]  # section start (final time)
# music: (file, src_offset, start, end, gain, fade_in, fade_out)
MUS = [
 ("Heartbreaking.mp3", 0.0, 5.0, b(2) + 1.5, 1.0, 1.2, 3.0),          # intro, McBride, Caine
 ("Lasting Hope.mp3", 0.0, b(2) - 0.8, b(3) + 1.2, 0.95, 1.5, 2.5),     # Stewart
 ("mu_satie.ogg", 0.0, b(3) - 0.6, b(5) + 1.2, 1.15, 1.5, 2.5),        # Mitte, Cullen (solo piano)
 ("Sad Trio.mp3", 0.0, b(5) - 0.6, b(6) + 1.2, 0.95, 1.5, 2.5),        # Curry
 ("mu_chopin.flac", 0.0, b(6) - 0.6, b(8) + 1.2, 1.15, 1.5, 2.5),      # Panettiere, Neill (solo piano)
 ("Long Note Four.mp3", 0.0, b(8) - 0.6, b(9) + 1.2, 1.0, 1.5, 2.5),   # Norris
 ("mu_chopin48.flac", 0.0, b(9) - 0.6, b(11) + 1.2, 1.15, 1.5, 2.5),   # Dane, Duvall (solo piano)
 ("mu_chopin15.flac", 0.0, b(11) - 0.6, OUTRO + 1.0, 1.15, 1.5, 2.5),  # Van Der Beek, O'Hara (solo piano)
 ("Heartbreaking.mp3", 40.0, OUTRO - 0.5, SW - 0.2, 1.05, 2.0, 4.5),   # outro reprise -> fades under applause
]
S = []  # (time, file, vol, src_off, max_len)
def s(t, f, v, off=0, ml=None): S.append((t, f, v, off, ml))
# cold open
s(0.45, "projector_on.wav", .55)
s(0.6, "../audio/sfx_projrun.ogg", .35, 3.0, 3.4)
for k in range(8): s(0.7 + k * 0.4, "gate_click.wav", .35)
s(1.75, "reverse_swell.wav", .22)
s(3.95, "soft_boom.wav", .36)
s(4.85, "flare.wav", .18)
# person changes: reel click -> riser (reverse swell) -> soft whoosh -> soft boom on name, shutter on portrait
for k, t in enumerate(SEC):
    s(t - 2.2, "reverse_swell.wav", .12)
    s(t - 0.55, "soft_whoosh.wav", .10)
    s(t - 0.05, "reel_click.wav", .28)
    s(t + 0.05, "shutter.wav", .30)
    s(t + 0.5, "soft_boom.wav", .17)
s(OUTRO - 0.55, "soft_whoosh.wav", .10); s(OUTRO, "reel_click.wav", .3)
for k in range(13): s(OUTRO + k * 0.55, "gate_click.wav", .26)
s(MOS - 0.6, "shutter.wav", .26)
s(SW, "switch_off.wav", .45)
# ambience / foley beds: (file, start, dur, vol, src_off, lowpass)
AMB = [
 ("crackle.wav", 0.0, TOT - 3.2, .09, 0, 9000),                      # film crackle bed, whole film
 ("../audio/sfx_projrun.ogg", 5.5, 27.0, .07, 8.0, 3000),             # projector under intro
 ("../audio/sfx_projrun.ogg", OUTRO, MOS - OUTRO + 1, .07, 20.0, 3000),
 ("room_rain.wav", 349.14 + OFF - 0.5, 7.2, .07, 0, 6000),            # rain on window under Dane
 ("room_rain.wav", 482.4 + OFF, 10.0, .04, 10, 3000),                  # quiet room under outro candles
 ("../audio/sfx_applause.ogg", VO_END - 0.4, SW - VO_END + 0.5, .25, 2.0, 12000),
]
GAIN = {"soft_boom.wav": .8}

def norm(fn):
    out = CACHE + re.sub(r"[^A-Za-z0-9]", "_", fn) + ".wav"
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A + fn, "-af", "loudnorm=I=-20:TP=-2:LRA=11", "-ar", "48000", "-ac", "2", out], check=True)
    return out

inp = ["-i", VO]; f = []; n = 1; mus = []
for k, (fn, off, st, en, v, fi, fo) in enumerate(MUS):
    d = en - st
    inp += ["-ss", str(off), "-t", f"{d:.2f}", "-i", norm(fn)]
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,volume={v},afade=t=in:d={fi},afade=t=out:st={d-fo:.2f}:d={fo},adelay={int(st*1000)}:all=1[m{k}]")
    mus.append(f"[m{k}]"); n += 1
f.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0,atrim=0:{TOT},equalizer=f=2800:t=q:w=1.3:g=-4,volume=0.17[mus]")
f.append(f"[0]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(OFF*1000)}:all=1,apad=whole_dur={TOT},asplit=2[vo][key]")
f.append("[mus][key]sidechaincompress=threshold=0.02:ratio=5:attack=40:release=600:makeup=1[duck]")
labels = ["[vo]", "[duck]"]
for k, (fn, st, d, v, off, lp) in enumerate(AMB):
    inp += ["-stream_loop", "-1", "-ss", str(off), "-i", X + fn]
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d:.2f},lowpass=f={lp},volume={v},afade=t=in:d=0.8,afade=t=out:st={max(0.1,d-1.6):.2f}:d=1.6,adelay={int(st*1000)}:all=1[a{k}]")
    labels.append(f"[a{k}]"); n += 1
for k, (t, fn, v, off, ml) in enumerate(S):
    if off: inp += ["-ss", str(off)]
    if ml: inp += ["-t", str(ml)]
    inp += ["-i", X + fn]
    v = v * GAIN.get(fn, 1.0)
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,volume={v:.3f},adelay={max(0,int(t*1000))}:all=1[s{k}]")
    labels.append(f"[s{k}]"); n += 1
f.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,atrim=0:{TOT},alimiter=limit=0.8:level=false[pre]")
if os.environ.get("STEM"):
    f[-1] = f[-1].replace("[pre]", "[pre]")
    G = ";".join(f).replace("[mus][key]sidechaincompress", "[mus][key]sidechaincompress").replace("makeup=1[duck]", "makeup=1,asplit=2[duck][dstem]").replace("asplit=2[vo][key]", "asplit=3[vo][key][vstem]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", G, "-map", "[dstem]", "work/stem_music.wav", "-map", "[vstem]", "work/stem_vo.wav", "-map", "[pre]", "-f", "null", "-"], check=True)
    raise SystemExit("stems")
G = ";".join(f)
open("work/mix_graph.txt", "w").write(G)
pre = "work/premix.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", G, "-map", "[pre]", "-ar", "48000", "-ac", "2", pre], check=True)
# two-pass loudnorm
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", pre, "-af", af + ",alimiter=limit=0.84:level=false", "-ar", "48000", "-ac", "2", A + "final_mix.wav"], check=True)
print("mixed", len(S), "sfx;", len(MUS), "music beds; pass1", m["input_i"], m["input_tp"])
