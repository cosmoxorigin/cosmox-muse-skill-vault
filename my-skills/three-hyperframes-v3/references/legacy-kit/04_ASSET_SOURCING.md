# 04: Asset Sourcing (copyright-free, monetization-safe)

## Licence whitelist
✅ Public Domain · CC0 · CC BY (credit) · CC BY-SA (credit, same licence) · Pixabay Content Licence · Pexels Licence · Mixkit Licence · US Government works (NASA, DoD, NARA, Library of Congress "no known restrictions")
❌ CC BY-NC · CC BY-ND · "Editorial use only" · Getty, Shutterstock or AP previews · movie, TV, trailer or news footage · fan edits · anything with a watermark · images whose licence you cannot verify

**There is no "5-second fair-use rule."** Short clips of films still trigger Content ID and can demonetize. Do not use them on a monetized channel.

## Where to find what
| Need | Best sources | How |
|---|---|---|
| Real people (actors, leaders, scientists) | **Wikimedia Commons** (convention/red-carpet photos by Gage Skidmore and others, government photos, PD archives) | MediaWiki API: `list=search` in namespace 6, or `list=categorymembers` on `Category:<Name>`. Then `prop=imageinfo&iiprop=url|size|extmetadata` gives the licence, artist and URL. |
| Historic events, maps, documents | Wikimedia Commons, Library of Congress (loc.gov "free to use"), NARA, NASA, Internet Archive (PD films: prelinger, pre-1929) | Check each item's rights statement. |
| Cinematic B-roll (cities, nature, abstract, candles, film projectors, crowds, factories, ships) | **Pexels Videos**, **Pixabay Videos**, **Mixkit**, Coverr, Videvo (only items marked free + commercial) | Pexels API (free key) `api.pexels.com/videos/search?query=`, and Pixabay API (free key) `pixabay.com/api/videos/`. Download the 1920 or 4K file. |
| Stock photos (landscape, high quality) | Unsplash (Unsplash licence), Pexels, Pixabay | Prefer landscape orientation for 16:9. |
| World maps / flags | Natural Earth (PD), Wikimedia SVG maps | Animate the routes yourself with SVG + GSAP. |
| Data for charts | World Bank, IMF, UN Comtrade, official stats | Cite them in the video description. |
| Fonts | Google Fonts (OFL): Anton, Bebas Neue, Inter, Playfair Display, Cormorant | Bundle them locally. |

## Wikimedia Commons API etiquette (important)
- Send a descriptive **User-Agent** with contact information, or you get 403s.
- **Sleep 4–5 s between calls.** On HTTP 429, back off 20 s × attempt (up to 6 tries). Strip `?utm…` from file URLs and extensions.
- Ask for `iiurlwidth=1920` to get a thumbnail sized for video.
- Script: templates/commons.py (`cat` and `search` modes, which write JSON with url/licence/artist).

## Quality filter (reject list)
Reject: below 1000 px on the short side (unless the only option and the history is important), blurry, heavy JPEG artifacts, watermarks, people cut at the frame edge, eyes closed or awkward faces, dull composition, tiny subject.
Prefer: landscape, the subject large in frame, interesting light, depth, and **motion** for footage.

## Bookkeeping
- Append a row to CREDITS.md **when downloading**: file, author, licence, source URL, and for video the in/out timestamps used and length.
- At the end, generate DESCRIPTION_CREDITS.txt (paste-ready for YouTube) grouped by Music / Sound / Video / Photos, with licence links.

## Volume targets per video (about 8 min)
- 4–10 photos per main person or topic, plus 20–40 B-roll clips, plus 10–20 graphics (maps, counters, charts).
- Pull about 1.5× and pick the best on a contact sheet.
