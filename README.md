# Cosmox Muse Skill Vault

Abhishek's own skill library for Muse: a complete clone of the community
catalog **cosmoxorigin/cosmox-muse-skill-vault** (branch `main`, cloned 10 Dec 2026),
plus his own custom skills, plus modified versions of his Cosmox skills with his
standing rules baked in.

Public repo: https://github.com/cosmoxorigin/cosmox-muse-skill-vault

## Folder structure

```
cosmox-muse-skill-vault/
  README.md                  <- this file
  README-upstream.md         <- the original cosmox-muse-skill-vault README (preserved)
  LICENSE                    <- upstream license
  CONTRIBUTING.md            <- upstream contributing guide
  skills/                    <- 901 curated upstream skills
  skills-imported/           <- 2,573 imported upstream skills
  skills.json                <- upstream catalog (901 entries)
  skills-imported.json       <- upstream catalog (2,560 entries)
  assets/  scripts/  website/  <- upstream supporting files
  my-skills/                 <- Abhishek's OWN custom skills (26)
  modified/                  <- customized copies of his Cosmox skills (3)
    MODIFICATIONS.md         <- exactly what changed in each modified skill
    cosmox-article-publishing/
    daily-ai-story-reel/
    rtpl-muse-article-publishing/
```

## Counts

| Part | Count |
|---|---|
| Cloned upstream skills | 3,474 (901 curated + 2,573 imported) |
| my-skills (his own) | 26 |
| modified (customized copies) | 3 |
| Total skills in the vault | 3,503 |

## my-skills (26)

His own skills, copied from `~/workspace/custom-skills/` as they stood before
the install: ai-story-reel, animated-short-film, antigravity-podcast-shorts,
awesome-opus5-5-videos, cosmox-article-publishing, creative-effects,
daily-ai-story-reel, faceless-shorts, founder_os_telegram,
gumroad-pinterest-muse-ai-business-model, humanize-writing-skill,
instagram_linked_account_check, lemo-opuscar,
pinterest-affiliate-account-setup, pinterest-affiliate-marketing,
pinterest-muse-ai-login-and-pin-scheduling, post_watch_attribution_check,
recovered-skill-notes, rtpl-916-continuous-video, rtpl-muse-article-publishing,
scriptwriter, social_publishing_qa_gate, telegram_group_messaging,
three-hyperframes-v3, what-if-video-plugin, youtube-shorts-algorithm-0-views-fix.

14 of his other skills were NOT copied here because a skill of the same name
already exists in the upstream repo (and is therefore already in this clone):
ai-video-prompts, character-designer, ffmpeg-pro, humanizer,
lead-research-assistant, motion-designer, social-media-manager,
storyboard-artist, subtitle-pro, thumbnail-maker, video-editor, video-marketer,
video-pro, viral-animation-prompting. His own versions of those 14 were kept
untouched in `~/workspace/custom-skills/` during the install.

## modified (3)

Copies of his Cosmox skills with his standing rules baked in (light editorial
style, Gotham font, zero em dashes, brand voice, schedules, LinkedIn mirrors).
The originals were NOT changed; only these copies carry the edits. See
`modified/MODIFICATIONS.md` for the exact change list per skill.

1. cosmox-article-publishing — new Section 7 standing rules (fully English,
   "What Actually Happened" heading, Prompt Vault banner in both spots, no
   apostrophes in SEO titles, exact focus-keyword SEO trap, no code blocks,
   CMS strips script/iframe, indexing status) + 3 new pre-publish checklist items.
2. daily-ai-story-reel — LinkedIn mirror step, QA item for stat pills /
   scoreboards not being cut off (AnyShot v2 "100% ACCURA" defect), zero
   em/en dash rule for captions.
3. rtpl-muse-article-publishing — new Section 14 standing rules (5 articles/day
   auto schedule, 00:30 UTC publish timestamp, /storage/media/ image URLs with
   HTTP 200 check, zero em dashes, LinkedIn mirror to RTPL Page 81288200,
   never invent prices) + one new Gate D item.

## Safety note (install scan, 10 Dec 2026)

The upstream repo describes itself as "curated, safety-reviewed". That claim
was NOT taken on trust: every file (9,862) was grep-scanned and the hits were
manually triaged. Full log: `~/workspace/cosmox-muse-skill-vault/INSTALL_LOG.md`.

7 offensive-security skills were **NOT installed** into
`~/workspace/custom-skills/` (they contain working attack payloads):
linux-privilege-escalation, metasploit-framework, pentest-commands,
ssh-penetration-testing, wordpress-penetration-testing, file-path-traversal,
cloud-penetration-testing.

IMPORTANT: this vault is a COMPLETE clone, so those 7 skills ARE present here
under `skills-imported/` (unfiltered, as upstream ships them). They were only
excluded from the installed `~/workspace/custom-skills/` set. No live secrets
were found anywhere in the repo (0 real API keys / private keys), no
exfiltration code, no binaries, no crypto miners as code.

## Install summary (for reference)

- Installed into `~/workspace/custom-skills/`: 3,357 skills.
- Skipped: 14 name collisions (user's versions kept), 96 imported duplicates
  of curated skills, 7 safety-flagged (listed above).
- Total in `~/workspace/custom-skills/` after install: 3,397 (40 pre-existing + 3,357 new).
- Install log: `~/workspace/cosmox-muse-skill-vault/INSTALL_LOG.md`
- Source download: `~/workspace/cosmox-muse-skill-vault.tar.gz` (+ extracted copy
  at `~/workspace/cosmox-muse-skill-vault/` with the scan outputs in `scan/`).
