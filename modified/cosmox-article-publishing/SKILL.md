---
name: cosmox-article-publishing
description: >-
  Standard operating procedure, SEO scoring rules, anti-AI humanization doctrine,
  HTML component templates, and publishing guidelines for CosmoX Origin technical journal articles.
  Use whenever writing, drafting, formatting, uploading, or optimizing blog posts for CosmoX Studio.
---

# CosmoX Origin Article Publishing & Anti-AI Humanization Skill

This skill enforces technical depth, anti-AI human voice, HTML formatting standards, and mathematical SEO scoring for publishing articles on CosmoX Origin (`cosmoxorigin.com/blog`).

---

## 1. Anti-AI Writing Doctrine (How to Sound 100% Human & Authoritative)

Articles must read like senior systems architects dissecting real production software, not an LLM reciting a summary.

### A. The Banned AI Vocabulary (Zero Tolerance)
Never use these generic AI marker words and phrases:
- **Banned Openers**: *"In today's fast-paced digital world..."*, *"In the ever-evolving landscape of..."*, *"As technology continues to grow..."*, *"Have you ever wondered..."*
- **Banned Fillers**: *"Delve"*, *"Tapestry"*, *"Beacon"*, *"Testament"*, *"Crucial"*, *"Pivotal"*, *"Paramount"*, *"Furthermore"*, *"Moreover"*, *"Additionally"*, *"In a nutshell"*, *"Game-changer"*, *"Revolutionize"*, *"Seamlessly"*, *"Harnessing the power of..."*
- **Banned Conclusions**: *"In conclusion..."*, *"To wrap it up..."*, *"As we look to the future..."*, *"The future is bright..."*, *"Only time will tell..."*
- **Banned Hedging**: *"It is worth noting that..."*, *"It is important to remember that..."*, *"While some may argue X, others feel Y..."*

### B. The 5 Rules of Human Technical Voice
1. **Lead with the Wreckage / Reality**: Open directly on the technical problem, real dollar cost, or production failure mode in line 1. No warm-up rhetoric.
2. **Inject Hard Specifics**: Instead of *"high memory usage"*, write *"a 14.2 GB RSS leak in the worker pool after 6 hours"*. Instead of *"fast response"*, write *"dropping p99 API latency from 480ms to 38ms"*.
3. **Take Concrete Architectural Stances**: AI always stays neutral and lists 5 pros and 5 cons. Human engineers take sides: *"For 90% of SaaS startups, microservices are a multi-thousand-dollar self-inflicted wound. Stick to a monolith until database throughput forces your hand."*
4. **Sentence Burstiness & Rhythm**: Mix short, blunt sentences with long, detailed technical analyses.
   - *Example*: *"Kafka is great. But running a 3-node cluster for 200 jobs a minute is operational suicide. Redis Streams or Postgres SKIP LOCKED handles this cleanly without a dedicated DevOps hire."*
5. **Real Engineering Trade-offs**: Every design decision has a price. Always state what you sacrifice (e.g., eventual consistency, memory consumption, replay complexity).

### C. Zero Em/En Dashes (15 Nov 2026, his word: all 57 live articles were flagging 86% AI-generated, and em dashes were everywhere)
- **NEVER use an em dash (U+2014) or en dash (U+2013) anywhere** in an article: not in the headline, editorial summary, body, headings, image alt text, SEO title, or meta description. Use commas, periods, colons, or parentheses instead.
- This applies to the Prompt Vault banner too: its alt text must use a plain hyphen ("The Cosmox Prompt Vault - 10,000 Original AI Prompts"), never an em dash.
- **Banned AI transitions (add to section A)**: "That is the short version", "The interesting version is", "It's worth noting", "It's important to note", "As we navigate".
- **Pre-publish check**: before publishing, grep the full text (headline plus summary plus body plus alt texts plus SEO fields) for em/en dashes and remove every one. A single dash is a detector tell.

---

## 2. Mathematical 100/100 SEO Formula

The scoring engine in `app/Models/Blog.php` computes scores ($0–100$) based on 6 deterministic criteria:

| Metric | Target / Rule | Score Points |
| :--- | :--- | :--- |
| **Focus Keyword** | Must be explicitly defined (e.g., `saas margin optimization`) | **+20 pts** |
| **Keyword in Title** | `seo_title` or `title` must contain `focus_keyword` (case-insensitive) | **+20 pts** |
| **SEO Title Length** | Exactly **35 to 60 characters** inclusive | **+20 pts** |
| **Meta Description Length** | Exactly **120 to 160 characters** inclusive | **+20 pts** |
| **Excerpt & Body** | Both `excerpt` (summary) and `body` (HTML content) must be non-empty | **+10 pts** |
| **Cover Image** | Either uploaded `image` (featured) or `og_image` URL provided | **+10 pts** |
| **Total Maximum** | All 6 criteria satisfied | **100/100** |

---

## 3. High-Signal Article Structure Template

Every CosmoX Origin article follows this 5-part architecture:

1. **Executive Summary / Direct Thesis** (1–2 paragraphs):
   - What broke, what changed in industry pricing/architecture, and what decision founders must make today.
2. **The Hidden Cost / Bottleneck**:
   - The real engineering or economic problem illustrated with concrete data or numbers.
3. **Technical Deep-Dive / Comparison Grid**:
   - Two-column trade-offs (`✔ What Improves` vs `⚠ Operational Overhead`) and architecture breakdown.
4. **The Implementation Pattern / Production Code**:
   - Clean, real code snippet, SQL query, or pipeline definition with zero pseudocode stubs.
5. **Actionable Checklist / Operating Takeaway**:
   - 3–4 practical steps an engineering team can execute in production on Monday morning.

---

## 4. Design Heading & Component Library (HTML)

### H2 — Major Section Heading
```html
<h2>1. Architectural Bottlenecks in Production Pipelines</h2>
```

### Lead Paragraph (High-Impact Opener)
```html
<p class="text-lg leading-relaxed text-slate-700 font-medium">
  When scaling background worker pools past 10,000 tasks per minute, traditional database-backed queues lock rows faster than workers can process them.
</p>
```

### Highlight Callout Box (Key Takeaway)
```html
<div class="callout callout-accent my-8 rounded-2xl border border-orange-200 bg-orange-50/70 p-6">
  <strong class="text-orange-950 font-bold block mb-1">Key Architectural Rule:</strong>
  <p class="text-sm text-orange-900 leading-relaxed mb-0">
    Never perform synchronous third-party API calls inside database transactions. Always push external operations to an idempotent message queue with explicit dead-letter replay mechanisms.
  </p>
</div>
```

### Two-Column Comparison Grid
```html
<div class="my-8 grid gap-5 sm:grid-cols-2">
  <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
    <div class="flex items-center gap-2 text-emerald-700 font-extrabold text-sm mb-3">
      <span>✔</span>
      <span>What Improves</span>
    </div>
    <ul class="space-y-2 text-xs sm:text-sm text-slate-700">
      <li><strong>Sub-second Latency:</strong> In-memory queues bypass relational row-locking overhead.</li>
      <li><strong>Automatic Backoff:</strong> Exponential retries prevent vendor rate-limit cascade.</li>
    </ul>
  </div>

  <div class="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
    <div class="flex items-center gap-2 text-amber-700 font-extrabold text-sm mb-3">
      <span>⚠</span>
      <span>Operational Overhead</span>
    </div>
    <ul class="space-y-2 text-xs sm:text-sm text-slate-700">
      <li><strong>State Drift:</strong> Eventual consistency requires background reconciler daemons.</li>
      <li><strong>Memory Sizing:</strong> Redis clusters require memory eviction alarms.</li>
    </ul>
  </div>
</div>
```

### Technical Specification Table
```html
<div class="my-8 overflow-x-auto rounded-2xl border border-slate-200 bg-white">
  <table class="w-full text-left text-xs sm:text-sm">
    <thead>
      <tr class="border-b border-slate-200 bg-slate-50 font-extrabold text-slate-900">
        <th class="p-4">Pattern</th>
        <th class="p-4">Throughput Limit</th>
        <th class="p-4">Delivery Guarantee</th>
        <th class="p-4">Failure Recovery</th>
      </tr>
    </thead>
    <tbody class="divide-y divide-slate-100 text-slate-700">
      <tr>
        <td class="p-4 font-bold">PostgreSQL SKIP LOCKED</td>
        <td class="p-4">~2,500 jobs/sec</td>
        <td class="p-4">At-least-once</td>
        <td class="p-4">Transaction Rollback</td>
      </tr>
      <tr>
        <td class="p-4 font-bold">Redis Streams + Consumer Groups</td>
        <td class="p-4">~60,000 jobs/sec</td>
        <td class="p-4">At-least-once</td>
        <td class="p-4">Pending Entries List (PEL)</td>
      </tr>
    </tbody>
  </table>
</div>
```

---

## 5. Article Images — Designed Graphics Only (standing rule, 14 Nov 2026 — his word)

Every CosmoX article image is a DESIGNED graphic built as an HTML card and rendered with Puppeteer — NEVER an AI-generated illustration or photo.

- **Hero (featured):** dark card, 1600x900, Gotham font, big headline (white + one gradient word), short sub-line, 2–3 info chips, orange tag pill, star accent, "COSMOX ORIGIN" footer.
- **In-body:** light editorial cards on cream `#f4efe4` (timeline, flow, comparison, or stat cards — Gotham, dark text, coloured pills), wherever a section needs one (at least 1–2).
- **Safe margins (listing crop + category pill):** the blog listing crops the cover into a ~1.66-ratio card (cuts ~7% of a 16:9 image's width) AND overlays its own dark category pill at the top-left. Keep ALL hero text inside the central ~75% (210px side margins on 1600px wide) and below y~170px (top padding 176px). Verify each image against a simulated centered 1.66-ratio crop AND a top-left category-pill overlay before publishing — no text may be cut or covered.
- **Build:** HTML at 1600x900, Puppeteer screenshot at deviceScaleFactor 2, PIL Lanczos downscale to 1600x900, WebP q82, UNDER 100 KB each. Templates: `~/workspace/cosmox-articles/2026-11-14-krypton/hero.html` (dark hero) and `~/workspace/cosmox-articles/2026-11-14-daybreak/hero.html` + `flow.html` (dark hero + light flow card).
- Never upload a raw/uncompressed image, never a JPEG over 100 KB.
- **HERO PICTURE + HOOK RULE (24 Nov 2026, his word):** Every article hero MUST carry a real picture of the person or subject wherever the story has one — like the Jensen Huang hero (real photo, 'JENSEN IS BACK.' thumbnail that earns the click). No picture-less heroes: a designed card with no real photo is not enough (the 24 Nov Claude Ship hero was exactly that gap — designed card, no photo). Where the story has no person, use a real screenshot or product visual, never an AI-generated photo. The hero must also carry a HOOK that compels people to read — curiosity-driven, not a plain descriptive headline.

## 6. Pre-Publish Checklist

1. [ ] No banned AI words (no "tapestry", "delve", "game-changer", "in conclusion").
2. [ ] Contains at least 3 concrete numbers, benchmarks, or specific technical tools.
3. [ ] Takes an opinionated stance on trade-offs instead of neutral generalities.
4. [ ] SEO Title between 35 and 60 chars containing focus keyword.
5. [ ] Meta description between 120 and 160 chars.
6. [ ] Form shows **SEO 100/100** score.
7. [ ] Prompt Vault banner present in BOTH spots (after 1st paragraph + at end).
8. [ ] No apostrophes in the SEO title (CMS escapes `'` to `&#039;`).
9. [ ] Edit page (not just the live page) shows SEO 100/100 after publishing.


---

## 7. Abhishek Standing Rules, baked in (Dec 2026, Cosmox Muse Skill Vault modification)

These are Abhishek's locked rules, added to this copy so they travel with the skill. They override any conflicting default in sections 1-6.

- **Fully English, always.** Articles are written in English only.
- **Heading rule:** use the heading "What Actually Happened", never the Hinglish equivalent.
- **Prompt Vault banner in BOTH spots on every article:** after the first paragraph AND at the end. A banner in only one spot is a defect.
- **No apostrophes in SEO titles:** the CMS escapes `'` to `&#039;`, so keep apostrophes out of every SEO title.
- **SEO trap:** the "Keyword in Title" check needs the EXACT focus-keyword phrase inside the SEO title. After every publish, open the Edit page and confirm it shows SEO 100/100. A live article alone does not prove it.
- **No code blocks** unless Abhishek explicitly asks for them.
- **CMS sanitizer strips `<script>` and `<iframe>`:** no TradingView or other embeds work in articles.
- **Indexing status (Dec 2026):** zero articles indexed on Google. Sitemap pings are dead (Google 404, Bing 410). Google Search Console submission is pending on Abhishek. Never assume a new article gets indexed.
- **Design is locked to light editorial:** hero dark 1600x900 Gotham, in-body light cards on cream #f4efe4, all WebP under 100 KB, every hero carries a real photo of the person or subject plus a compelling hook. No picture-less heroes.
