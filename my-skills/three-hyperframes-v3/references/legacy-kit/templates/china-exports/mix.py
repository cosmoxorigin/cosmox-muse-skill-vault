"""5-layer mix: VO / ambience / foley / SFX / music. Music changes per section, ducked under VO,
silence before the twist (56.6-57.06). Target -14 LUFS, TP -1.5."""
import subprocess
A = "assets/audio/"; TOT = 84.5
VO = "/workspace/VideoProductionStudio/projects/v3work/vo.wav"
# (time, file, vol, src_offset, max_len)
S = [
 (0.00,"impact-bass-1.mp3",.5,0,None),(0.00,"whoosh.mp3",.4,0,None),
 (1.05,"whoosh-short.mp3",.35,0,None),(2.05,"impact-bass-1.mp3",.45,0,None),(2.94,"pop.mp3",.4,0,None),
 (4.96,"impact-bass-2.mp3",.55,0,None),
 (7.16,"click-soft.mp3",.4,0,None),(8.08,"glitch-1.mp3",.14,0,0.6),
 (6.22,"riser.mp3",.32,7.5,2.5),(8.70,"whoosh.mp3",.55,0,None),(8.70,"sparkle.mp3",.3,0,None),(9.06,"impact-bass-1.mp3",.55,0,None),
 (10.62,"whoosh-short.mp3",.28,0,None),(12.48,"whoosh-short.mp3",.28,0,None),
 (14.06,"pop.mp3",.35,0,None),(15.38,"pop.mp3",.35,0,None),
 (16.40,"door_slide.wav",.5,0,None),(16.87,"impact-bass-1.mp3",.35,0,None),(16.95,"door_slide.wav",.7,0,None),(14.50,"whoosh-cinematic.mp3",.32,0,None),
 (18.06,"click-soft.mp3",.4,0,None),
 (22.52,"whoosh-short.mp3",.35,0,None),(24.06,"whoosh.mp3",.32,0,None),(24.88,"whoosh-short.mp3",.32,0,None),(27.08,"whoosh.mp3",.28,0,None),
 (26.94,"riser.mp3",.35,7.5,2.5),(26.80,"whoosh-cinematic.mp3",.42,0,None),(29.86,"impact-bass-2.mp3",.6,0,None),
 (31.78,"pop.mp3",.4,0,None),(35.48,"click-soft.mp3",.35,0,None),
 (37.74,"whoosh-short.mp3",.3,0,None),(39.52,"pop.mp3",.35,0,None),(40.30,"impact-bass-1.mp3",.32,0,None),
 (41.84,"click-soft.mp3",.4,0,None),(42.84,"click-soft.mp3",.4,0,None),(43.82,"click-soft.mp3",.4,0,None),
 (44.98,"sub_boom.wav",.5,0,None),
 *[(45.0+0.5*k,"tick.wav",.28,0,None) for k in range(5)],
 (47.30,"riser.mp3",.38,5.4,4.6),(49.42,"counter_roll.wav",.28,1.1,2.5),
 (51.92,"impact-bass-2.mp3",.65,0,None),(51.92,"sparkle.mp3",.4,0,None),
 (53.86,"whoosh-short.mp3",.3,0,None),(54.40,"pop.mp3",.45,0,None),(55.70,"pop.mp3",.35,0,None),
 (57.06,"sub_boom.wav",.75,0,None),(57.06,"impact-bass-1.mp3",.4,0,None),
 (58.20,"click-soft.mp3",.3,0,None),(60.00,"click-soft.mp3",.3,0,None),
 (60.98,"glitch-1.mp3",.2,0,0.7),(60.98,"impact-bass-1.mp3",.45,0,None),
 (61.96,"whoosh.mp3",.35,0,None),(64.50,"counter_roll.wav",.28,2.4,1.2),(65.66,"pop.mp3",.45,0,None),
 (67.40,"whoosh.mp3",.4,0,None),(68.00,"counter_roll.wav",.28,2.9,0.7),(68.72,"impact-bass-1.mp3",.45,0,None),
 (70.22,"whoosh-short.mp3",.22,0,None),
 (72.10,"click-soft.mp3",.33,0,None),(72.92,"click-soft.mp3",.33,0,None),(73.66,"click-soft.mp3",.33,0,None),(75.16,"click-soft.mp3",.33,0,None),
 (76.96,"whoosh.mp3",.28,0,None),(79.22,"whoosh-short.mp3",.22,0,None),(80.34,"sparkle.mp3",.28,0,None),(82.90,"chime.mp3",.35,0,None),
]
# music: (file, src_offset, start, end, vol, fade_in, fade_out)
MUS = [
 ("Volatile Reaction.mp3", 4.0, 0.0, 29.4, .55, 0.6, 0.8),
 ("Impact Prelude.mp3", 0.0, 29.2, 56.6, .6, 0.5, 0.12),
 ("Ossuary 6 - Air.mp3", 2.0, 57.0, 70.8, .7, 0.25, 1.2),
 ("Heartbreaking.mp3", 0.0, 70.0, TOT, .6, 1.2, 2.0),
]
# ambience/foley beds: (file, start, dur, vol, lowpass)
AMB = [("water_amb.wav", 1.05, 4.9, .28, 400), ("water_amb.wav", 22.5, 6.9, .28, 400),
       ("factory_hum.wav", 20.3, 2.3, .18, 400), ("factory_hum.wav", 43.8, 1.2, .2, 400)]
GAIN = {"impact-bass-1.mp3": .35, "impact-bass-2.mp3": .25, "pop.mp3": 1.6, "click-soft.mp3": 1.3}
inp = ["-i", VO]; f = []; n = 1
mus = []
for k, (fn, off, s, e, v, fi, fo) in enumerate(MUS):
    d = e - s
    inp += ["-ss", str(off), "-t", f"{d:.2f}", "-i", A + fn]
    extra = ""
    if fn.startswith("Impact"):  # dip during 'according to the WTO' tension beat
        extra = f",volume='if(between(t,{44.98-s:.2f},{47.3-s:.2f}),0.35,1)':eval=frame"
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,volume={v}{extra},afade=t=in:d={fi},afade=t=out:st={d-fo:.2f}:d={fo},adelay={int(s*1000)}:all=1[m{k}]")
    mus.append(f"[m{k}]"); n += 1
f.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0,atrim=0:{TOT},equalizer=f=2500:t=q:w=1.2:g=-4[mus]")
f.append("[0]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=" + str(TOT) + ",asplit=2[vo][key]")
f.append("[mus][key]sidechaincompress=threshold=0.025:ratio=7:attack=15:release=380[duck]")
labels = ["[vo]", "[duck]"]
for k, (fn, s, d, v, lp) in enumerate(AMB):
    inp += ["-stream_loop", "-1", "-i", A + fn]
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d},lowpass=f={lp},volume={v},afade=t=in:d=0.4,afade=t=out:st={d-0.6:.2f}:d=0.6,adelay={int(s*1000)}:all=1[a{k}]")
    labels.append(f"[a{k}]"); n += 1
for k, (t, fn, v, off, ml) in enumerate(S):
    if off: inp += ["-ss", str(off)]
    if ml: inp += ["-t", str(ml)]
    inp += ["-i", A + fn]
    v = v * GAIN.get(fn, 1.0); fade = ",afade=t=out:st=0.9:d=0.9" if fn.startswith("impact") else ""
    f.append(f"[{n}]aformat=sample_rates=48000:channel_layouts=stereo,volume={v:.3f}{fade},adelay={max(0,int(t*1000))}:all=1[s{k}]")
    labels.append(f"[s{k}]"); n += 1
f.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,atrim=0:{TOT},alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(f), "-map", "[out]", "-ar", "48000", "-ac", "2", "assets/audio/final_mix.wav"], check=True)
print("mixed", len(S), "sfx")
