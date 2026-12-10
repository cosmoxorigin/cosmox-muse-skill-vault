# 03: Sound Design and Mix (detailed)

Main source: a 2h52m SFX workshop + a 20-min sound-design tutorial (notes in knowledge/sources/sfx-01, edit-04), plus user feedback.

## 1. The five layers (always all five)
| Layer | What | Typical level |
|---|---|---|
| VO | The narrator. Owns the mid range. | ≈ −6 dB peak, leveled |
| Ambience | Room tone, city, rain, wind, crowd, projector hum. Changes per location or mood. Fade in and out over 1–2 s. | −30 to −24 dB |
| Foley | Small real actions: paper, camera shutter, typewriter, footsteps, door, pen | −18 to −12 dB |
| SFX | Whooshes, impacts, risers, clicks and pops for text, map draws, ticks | −12 to −5 dB |
| Music | The emotional "climate" bed | ≈ −18 dB under VO, up to −10 dB in gaps |

## 2. What goes where (cue rules)
- **Every cut or photo change:** a subtle soft whoosh, swish or paper slide (vary them, never the same one twice in a row).
- **Text or keyword pop:** a soft click, pop or typewriter key.
- **Name / title card:** a low soft hit (felt boom), plus a piano note or chime if elegiac.
- **Map line drawing, counter rolling:** a pen scratch, mechanical tick, or digital counter roll.
- **Section change:** riser → whoosh → impact. Always resolve a riser into a hit.
- **Big reveal:** drop ALL sound 0.4–0.8 s before it (silence), then hit (impact + sub-boom + music re-entry).
- **Tension:** a ticking clock or low drone, not louder music.
- **Archive photo or film look:** projector whir or film-reel clatter ambience, with a shutter click on photo drops.
- **Ending:** a music reverb tail plus fade. Never a hard chop. Applause or a spotlight switch-off for tributes.

## 3. Sound palette
Use one "sound universe" per video: the same family of whooshes and hits throughout.
- Lows = power or danger. Highs = fragility or tension.
- Instrument map: **solo piano = memory**, **high strings = longing**, **solo trumpet = isolation**, **synth drone = unease**, drums = pace.

## 4. Where to get REAL professional SFX (commercial-OK)
| Source | Licence | Notes |
|---|---|---|
| **Sonniss GDC Game Audio Bundles** (sonniss.com/gameaudiogdc) | Royalty-free, commercial, no attribution | Tens of GB of pro recordings (Boom Library, etc.). Best quality. Download the yearly torrents/zips and pick by name. |
| **Pixabay Sound Effects** (pixabay.com/sound-effects) | Pixabay Content Licence: free commercial, no attribution | Good whooshes, risers, impacts, cinematic hits. **Pixabay impacts are often very hot (RMS −3…−5 dB): scale them to about 0.3 and normalize each SFX file before use.** |
| **Freesound** (freesound.org) | Filter **CC0 only** (or CC BY with credit) | Huge foley library. Search for "foley paper", "camera shutter", "projector", "room tone". Needs a free API key for downloads. |
| **Mixkit SFX** (mixkit.co/free-sound-effects) | Mixkit licence, free commercial | Clean UI clicks and whooshes. |
| **BBC Sound Effects** | RemArc licence = **non-commercial**: **DO NOT USE on a monetized channel** | — |
| **YouTube Audio Library** | Free for YouTube use | Download manually from YouTube Studio if the user can provide files. |

**Never** synthesize SFX with code (sine sweeps, noise bursts). They sound fake ("AI-like"). Never use AI-generated tunes or stingers.

## 5. Music (copyright-free, Content ID-safe as far as possible)
| Source | Licence | Use |
|---|---|---|
| **Kevin MacLeod / incompetech.com** | CC BY 4.0, credit required | Emotional: "Heartbreaking", "Lasting Hope", "Sad Trio", "Long Note Four", "Dark Times". Explainer: "Inspired", "Sovereign", "Volatile Reaction". Occasionally gets false Content ID claims; dispute using the licence. |
| **Musopen** (musopen.org) | PD recordings | Satie Gymnopédie No.1, Chopin Nocturnes (Op.9 No.2, Op.48, Op.15): classic tribute piano. |
| **Pixabay Music** | Pixabay licence | Cinematic, documentary, ambient. Check that each track's page has no "Content ID registered" note. |
| **Free Music Archive** | Per track. Use only CC BY / CC0 | — |
| **YouTube Audio Library** | Safe on YouTube | Best Content ID safety. |
Avoid: NC tracks, "No Copyright Sounds" tracks with Content ID, Epidemic/Artlist (paid licences tied to accounts).

**Music editing:** change the track whenever the section changes or the energy sags. Fade the new track up so it is noticed, then settle to bed level. Cut visuals on its beats in montage parts.

## 6. The mix recipe (ffmpeg, see templates/mix.py)
1. **Normalize every SFX file first** (peak about −6 dB) so one hot file cannot jump. Keep a per-file GAIN table.
2. **Level the VO** before mixing: `highpass=f=80, acompressor=threshold=-20dB:ratio=3:attack=5:release=120, dynaudnorm=f=250:g=15` (gentle), so the narrator has an even level.
3. **Music under VO:** carve space for the voice with a −3 dB EQ dip at 1–3 kHz on the music (`equalizer=f=2000:t=q:w=1:g=-3`). For dense VO stretches with busy music, a low-pass around 400 Hz on the music gives strong separation (playbook rule). Duck with a **gentle** `sidechaincompress=threshold=0.05:ratio=3:attack=80:release=900` (NOT ratio 5+/fast release, which pumps).
4. **Crossfade music sections** with `acrossfade=d=3` (2–4 s), with each bed pre-normalized to the same loudness (for example −20 LUFS) so changes do not jump.
5. amix all layers with `normalize=0`, then `alimiter=limit=0.8`.
6. **Two-pass loudnorm** to I=−14, TP=−1, LRA=11 (linear=true).
7. **QA:** run `ebur128` and inspect the short-term (S) values. Outside intentional silences or hits, S should not jump more than about 3 LU between neighbouring seconds, and VO sections should sit within about ±2 LU of each other.
