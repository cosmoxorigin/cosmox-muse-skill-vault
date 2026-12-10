"""Writes CREDITS.md and DESCRIPTION_CREDITS.txt from the asset manifest + what index.html actually uses."""
import json, re, html
man = json.load(open("work/manifest.json"))
src = open("index.html").read()
clean = lambda a: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", a or ""))).strip()
LIC = {"CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
       "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
       "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY-SA 2.0 de": "https://creativecommons.org/licenses/by-sa/2.0/de/",
       "CC BY-SA 2.5": "https://creativecommons.org/licenses/by-sa/2.5/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
       "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/"}
def page(m): return "https://commons.wikimedia.org/wiki/" + m["title"].replace(" ", "_")
def author(k, m):
    a = clean(m["artist"])
    OV = {"mcbride_2": "Cameron Yee", "pl_cheshire": "Boston Public Library (maps.bpl.org)", "stewart_5": "Derek Springer & Patrick Caughey (derivative work)",
          "pl_london": "Diliff (derivative by IgnisFatuus)", "curry_1": "A&M Records", "curry_2": "Larry Williams / A&M Records",
          "pl_middleburg": "William Toti", "v_projector": "Gaëlle Courtois / La Fonderie", "v_candles": "Pixelmaniac pictures",
          "norris_5": "Sgt. Alicia J. Brito, USMC / DoD"}
    if k in OV: return OV[k]
    if not a and k == "caine_3": a = "Finnish Heritage Agency / JOKA press-photo archive (see file page)"
    return a[:150] or "see file page"
used = sorted(set(re.findall(r'assets/img/([a-z0-9_]+?)(?:_bg)?\.jpg', src)))
GROUPS = [("Chi McBride", "mcbride"), ("Michael Caine", "caine"), ("Patrick Stewart", "stewart"), ("RJ Mitte", "mitte"),
          ("Peter Cullen", "cullen"), ("Tim Curry", "curry"), ("Hayden Panettiere", "panettiere"), ("Sam Neill", "neill"),
          ("Chuck Norris", "norris"), ("Eric Dane", "dane"), ("Robert Duvall", "duvall"), ("James Van Der Beek", "vdb"),
          ("Catherine O'Hara", "ohara"), ("Places", "pl"), ("Cinema / mood stills", "gen")]
VIDS = {"c_proj_reel": "v_projector", "c_proj_mech": "v_projector", "c_rewind": "v_reels", "c_candles_a": "v_candles",
        "c_candles_b": "v_candles", "c_candles_c": "v_candles", "c_rain": "v_rain", "c_stewart": "v_stewart", "c_screen": "v_reversal"}
used_v = sorted(set(VIDS[v] for v in re.findall(r'assets/media/([a-z_]+)\.mp4', src)))
MUSIC_KM = ["Heartbreaking", "Lasting Hope", "Sad Trio", "Long Note Four"]
MUSIC_PD = ["mu_satie", "mu_chopin", "mu_chopin48", "mu_chopin15"]
SFX_C = ["sfx_projrun", "sfx_applause"]

md = ["# Credits — \"Hollywood Legends We Lost in 2026\"", "",
      "Everything in this video is public domain, CC0, or Creative Commons BY / BY-SA (no NC, no ND). No film, TV, trailer or broadcaster footage is used.",
      "Voice-over: user-supplied (final VO). Photos are shown with slow motion, crops, colour grade, grain and black-and-white treatment (adaptations); BY-SA material keeps its licence.", ""]
md.append("## Photographs (Wikimedia Commons)")
for g, p in GROUPS:
    items = [u for u in used if u.split("_")[0] == p]
    if not items: continue
    md.append(f"### {g} ({len(items)})")
    for u in items:
        m = man[u]; md.append(f"- {m['title'][5:]} — {author(u, m)} — {m['lic']} — {page(m)}")
md += ["", "## Video (Wikimedia Commons)"]
for v in used_v:
    m = man[v]; md.append(f"- {m['title'][5:]} — {author(v, m)} — {m['lic']} — {page(m)}")
md += ["", "## Music",
       *[f"- \"{t}\" — Kevin MacLeod (incompetech.com) — CC BY 4.0 — https://creativecommons.org/licenses/by/4.0/" for t in MUSIC_KM],
       *[f"- {man[k]['title'][5:]} — {author(k, man[k])} — {man[k]['lic']} (Musopen / Wikimedia Commons recording) — {page(man[k])}" for k in MUSIC_PD],
       "", "## Sound effects",
       *[f"- {man[k]['title'][5:]} — {author(k, man[k])} — {man[k]['lic']} — {page(man[k])}" for k in SFX_C],
       "- Projector switch-on, reel/gate clicks, film crackle, camera shutter, reverse swell, soft boom, soft whoosh, light flare, room tone/rain, spotlight switch-off: synthesised for this project (original, no third-party material).",
       "", "## Fonts", "- Playfair Display, Cormorant Garamond — SIL Open Font License (Google Fonts).",
       "", "## Facts", "- Names and dates follow the user's script; deaths verified against AP, NYT, Guardian, Deadline, E! Online (Dec 2026) and The Hollywood Reporter's 2026 notable-deaths list (see RESEARCH.md)."]
open("CREDITS.md", "w").write("\n".join(md) + "\n")

# ---- YouTube description block ----
d = ["CREDITS & LICENCES", "",
     "MUSIC",
     *[f"\"{t}\" Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0 License\nhttp://creativecommons.org/licenses/by/4.0/" for t in MUSIC_KM],
     "Erik Satie – Gymnopédie No. 1, performed by Robin Alciatore (Musopen) – Public Domain",
     "Frédéric Chopin – Nocturne Op. 9 No. 2, performed by Frank Lévy (Musopen) – Public Domain",
     "Frédéric Chopin – Nocturnes Op. 48 No. 2 and Op. 15 No. 2, performed by Luke Faulkner (Musopen) – Public Domain", "",
     "SOUND EFFECTS",
     *[f"{man[k]['title'][5:].rsplit('.',1)[0]} – {author(k, man[k])} – {man[k]['lic']} – {page(man[k])}" for k in SFX_C],
     "Other sound effects created for this video.", "",
     "VIDEO (Wikimedia Commons)",
     *[f"{man[v]['title'][5:].rsplit('.',1)[0]} – {author(v, man[v])} – {man[v]['lic']} – {page(man[v])}" for v in used_v], "",
     "PHOTOS (Wikimedia Commons; cropped, graded and animated)"]
for g, p in GROUPS:
    items = [u for u in used if u.split("_")[0] == p]
    if not items: continue
    d.append(f"{g}:")
    for u in items:
        m = man[u]; d.append(f"  {author(u, m)} – {m['lic']} – {page(m)}")
d += ["", "Licence texts: CC BY https://creativecommons.org/licenses/by/4.0/ · CC BY-SA https://creativecommons.org/licenses/by-sa/4.0/ (and the 2.0/2.5/3.0 versions named per item).",
      "Fonts: Playfair Display & Cormorant Garamond (SIL Open Font License)."]
open("DESCRIPTION_CREDITS_FULL.txt", "w").write("\n".join(d) + "\n")
# compact block for the YouTube description (5000-char limit): author + licence, links in the full list
from collections import OrderedDict
def short(a):
    a = re.sub(r" from [A-Z][^,]*(, [A-Za-z .]+)*$", "", a); a = re.sub(r"\(.*?\)|https?://\S+", "", a)
    return re.sub(r"\s+", " ", a).strip(" -/,")[:60]
c = ["CREDITS (all public domain / Creative Commons; no film or TV footage used)", "",
     "Music: \"Heartbreaking\", \"Lasting Hope\", \"Sad Trio\", \"Long Note Four\" – Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 License http://creativecommons.org/licenses/by/4.0/",
     "Satie – Gymnopédie No. 1 (Robin Alciatore); Chopin – Nocturnes Op. 9 No. 2 (Frank Lévy), Op. 48 No. 2 & Op. 15 No. 2 (Luke Faulkner) – Musopen recordings, Public Domain", "",
     "Sound: Projector running – Work With Sounds / La Fonderie (CC BY 4.0); Applause – Amada44 (CC0); other effects made for this video.", "",
     "Video (Wikimedia Commons): " + "; ".join(f"{man[v]['title'][5:].rsplit('.',1)[0]} – {short(author(v, man[v]))} ({man[v]['lic']})" for v in used_v), "",
     "Photos (Wikimedia Commons, cropped/graded/animated):"]
for g, p in GROUPS:
    items = [u for u in used if u.split("_")[0] == p]
    if not items: continue
    od = OrderedDict()
    for u in items:
        key = (short(author(u, man[u])), man[u]["lic"]); od[key] = od.get(key, 0) + 1
    c.append(f"{g}: " + "; ".join(f"{a} ({l})" + (f" x{n}" if n > 1 else "") for (a, l), n in od.items()))
c += ["", "Licences: creativecommons.org/licenses/by/4.0 · creativecommons.org/licenses/by-sa/4.0 (and the 2.0/2.5/3.0 versions as named). Source: Wikimedia Commons file pages for each author/title above."]
open("DESCRIPTION_CREDITS.txt", "w").write("\n".join(c) + "\n")
print("desc chars", len("\n".join(c)))
print("photos", len(used), "videos", used_v)
for g, p in GROUPS: print(g, len([u for u in used if u.split('_')[0] == p]))
