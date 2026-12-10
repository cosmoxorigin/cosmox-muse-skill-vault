---
name: rtpl-916-continuous-video
description: Make a proper continuous 9:16 vertical video in Muse — one story, same scene, same look, no jumps. Use for RTPL bridge / construction films, and any long vertical video built from many short AI clips. Gives the continuity lock, scene-prompt formula, segment plan, voiceover rule and ffmpeg join.
category: creative-design
---

# RTPL 9:16 Continuous Video Skill

Goal: ek lambi 9:16 video jo ek hi kahani lage — alag-alag clips jode hue na lagein.

## 1. Golden Rules (todna mana hai)

1. **Ek hi Master Image / Master Description har clip me.** Har prompt ki shuruaat ek hi CONTINUITY LOCK block se karo. Scene badlo, lock mat badlo.
2. **Image-anchored, snapshot-chained NAHI.** Har clip ORIGINAL reference image se banao, pichle clip ke last frame se nahi — chaining se morphing/drift aata hai.
3. **Ek hi waqt, ek hi roshni, ek hi jagah.** Poori video me same time-of-day, same weather, same river, same bridge design.
4. **Camera sirf aage badhe, kabhi jump na kare.** Har clip ka end shot agle clip ke start shot se match kare (same angle / same direction).
5. **9:16 hamesha:** 1080x1920, 30fps, vertical. Horizontal clip ko crop karke 9:16 mat banao — prompt me hi `vertical 9:16` likho.
6. **Clip length:** ek clip 5-8 second. 8s se lamba ek prompt me mat mango — model tod deta hai.
7. **No text in video.** AI video me text bigadta hai. Text/caption/RTPL logo baad me edit me lagao, video-gen me nahi.
8. **No face close-up.** Workers/engineers hamesha helmet + door se / peeche se — face morphing se bacho.
9. **AI VOICEOVER — MANDATORY, video generate karte waqt hi.** Jo bhi video bane, woh AI voiceover ke saath bane — video-gen ke time par hi awaaz bane. Alag se koi audio / TTS / voiceover file banakar mix NAHI karni. Har clip ke prompt me hi narration likhi hogi, aur model video ke saath hi Hindi voiceover generate karega. Silent video = incomplete video.

## 2. Continuity Lock (har prompt me copy-paste karo)

```
CONTINUITY LOCK — use in EVERY clip, word for word:
Vertical 9:16 video, 1080x1920, 30fps, photorealistic cinematic.
Same wide river in India, muddy green water, same modern concrete
bridge under construction across it, grey concrete piers, steel
girders, yellow tower cranes, orange safety helmets, golden-hour
warm light, clear sky, dusty construction site on both banks.
Same bridge, same river, same light in every shot. No text, no
watermark, no logo in the frame. Smooth continuous camera motion,
no jump cuts, no morphing.
```

## 3. Prompt Formula (har scene ke liye)

```
[CONTINUITY LOCK]
Scene: [kya ho raha hai, 1 line]
Camera: [slow push-in / slow orbit left / slow pull-back / crane up / tracking]
Action: [machine/worker kya kar raha hai, slow and clear]
Mood: [epic / calm / tense]
Duration: 8 seconds
```

Camera rotation (repeat karo, bore mat karo):
Clip 1 push-in → 2 orbit left → 3 pull-back → 4 crane up → 5 tracking right → 6 push-in (repeat)

## 4. Segment Plan — RTPL Bridge Film (12 clips x 8s = 96s)

| # | Scene | Camera |
|---|---|---|
| 1 | Behti nadi, do kinare, door se bridge ka silhouette | slow drone push-in |
| 2 | Survey team, theodolite, drawings haath me | slow orbit left |
| 3 | Soil testing, engineer mitti check kar raha | slow pull-back |
| 4 | Heavy machines site par aa rahi hain | tracking right |
| 5 | Piling machine zameen me ja rahi hai | crane up, slow |
| 6 | Steel reinforcement cage lag raha hai | slow push-in |
| 7 | Concrete casting, mixer se concrete gir raha | slow orbit right |
| 8 | Badalta mausam, halki baarish, workers kaam jaari | slow pull-back |
| 9 | Pile caps aur piers upar uth rahe hain | crane up |
| 10 | Girder crane se uth kar jagah par lag raha hai | slow push-in, tense |
| 11 | Deck slab, road surface, barriers lag rahe | tracking left |
| 12 | Poora bridge, gaadiyan cross kar rahi, sunset | slow drone pull-back |

Har clip ke beech 1 second ka overlap rakho — join ke waqt kaam aayega.

## 5. AI Voiceover Rule — MANDATORY (in-video, alag se nahi)

- **Har video AI voiceover ke saath banti hai, video generate karte waqt hi. Silent video = incomplete video.**
- **Alag se koi audio nahi.** Na alag TTS file, na alag voiceover MP3, na baad me ffmpeg mix. Voiceover video-gen model ke andar hi banta hai, video ke saath.
- Har clip ke prompt me ye AUDIO block likho, prompt ke andar hi:
  ```
  AUDIO (generate with video, in Hindi, native audio):
  A deep, calm male Hindi narrator speaks clearly over the visuals:
  "[us clip ki Hindi line, Devanagari me]"
  Natural Hindi pronunciation, slow cinematic pace, no background music over the voice.
  ```
- Language: Hindi (Devanagari me likho, taaki model sahi pronounce kare). Pace: slow, cinematic. Ek clip me sirf 1-2 lines (20-25 shabd, 8 sec me bolne layak).
- Voice same rakho har clip me: prompt me har baar likho `same deep calm male Hindi narrator voice in every clip`.
- Music: sirf halka epic bed, video-gen ke andar hi, voiceover se neeche — music kabhi voiceover ko dabaaye nahi.
- Agar kisi clip me awaaz na aaye ya galat bole, to us clip ko dobara banao — alag se awaaz daal kar fix mat karo.
- Final check: video ko bina dekhe sirf suno — agar kahani sirf awaaz se samajh aa jaye, to voiceover sahi hai.

## 6. Join — Continuous Kaise Banaye (ffmpeg)

```bash
# 1. Sab clips ko same format me lao
for f in clip*.mp4; do
  ffmpeg -i "$f" -vf "scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -crf 16 -c:a aac "norm_$f"
done

# 2. 1s crossfade se jodo (xfade ke BAAD format=yuv420p zaroori hai,
#    warna phone par video nahi chalegi — xfade 4:4:4 bana deta hai)
ffmpeg -i norm_clip01.mp4 -i norm_clip02.mp4 \
  -filter_complex "[0][1]xfade=transition=fade:duration=1:offset=7,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 16 -pix_fmt yuv420p out_01_02.mp4
# har agle clip ke liye repeat karo, ya concat + xfade script use karo

# 3. Final: voiceover + music mix
ffmpeg -i video_no_audio.mp4 -i voiceover.wav -i music.mp3 \
  -filter_complex "[1:a][2:a]amix=inputs=2:duration=first[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -shortest final_916.mp4
```

Checklist before export:
- [ ] 1080x1920, 30fps, yuv420p
- [ ] Koi clip 4:4:4 me nahi (ffprobe se check karo)
- [ ] Join par koi jump / flash nahi
- [ ] File name: `<name>_<DD-MMM-YYYY>_<HH-MM-AMPM>.mp4`

## 7. Muse Me Banane Ke Steps

1. Pehle Master Image banao (bridge + river, 9:16) — yehi har clip ka reference rahega.
2. Upar wale 12 prompts ek-ek karke Muse video me daalo, har baar wahi Master Image + Continuity Lock.
3. Har clip ko dekh kar check karo: bridge same hai? roshni same hai? Agar nahi, to prompt mat badlo — seed/reference wahi rakh kar dobara banao.
4. Sab clips ko ffmpeg se jodo (Section 6) — audio ke saath, audio ko alag se mat chhedo.
5. RTPL end card (logo + tagline) last me lagao. Voiceover pehle se hi har clip ke andar hai, isliye alag se voiceover banane/mix karne ka koi step nahi hai.
6. Post karne se pehle poori video ek baar phone par dekh lo.
