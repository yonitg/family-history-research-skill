---
name: family-history-research
description: >-
  End-to-end genealogy research, oral-testimony transcription, skeptical archival
  verification, offline archive outreach, single-source-of-truth family data
  modeling, and bilingual (Hebrew RTL + English LTR) offline interactive family
  history website building with AES-256-GCM password publishing for GitHub Pages.
  Use when the user asks to research family ancestors, transcribe family or
  Yad Vashem testimony videos, mine archives, draft archive emails, or build
  a private interactive family-tree website.
---

# Family History Research & Bilingual Archive Site

A repeatable 7-phase workflow distilled from building a verified multi-branch
family archive and private bilingual web app. Works for any family background
(Ashkenazi, Sephardi, Mizrahi, Yemenite, North African, Ottoman, or Eretz Yisrael).

## Core Ground Rules

- **Skeptical by default:** Link every claim to a source. Label oral traditions
  explicitly as `family_memory` / *זיכרון משפחתי*. Record discrepancies and open
  questions instead of smoothing them over. Never merge same-surname families
  without documentary proof — mark unverified leads clearly (`link_confirmed: false`).
- **Source Independence & Record-Gap Discipline:** Track `independence_group` so
  an index + its own scan or derivative trees from one packet count as ONE
  chain. Run a Record-Gap Audit (book survival & index year coverage) before
  claiming "not found", separate namesakes with a for/against table, and note
  Hebrew sunset rollover (1-day Gregorian gravestone shifts are review cues, not
  automatic contradictions).
- **Strict living-person privacy:** For every living relative, store and display
  **name and relation only** — never ID numbers, full birth dates/years, street
  addresses, phone numbers, or emails. Never scrape private social profiles.
- **No access-control or CAPTCHA bypass:** Whenever an archive shows a CAPTCHA,
  bot check, or login wall, pause immediately and ask the user to complete it
  directly in the browser pane.
- **User-assisted CAPTCHA loop:** Never silently abandon a bot-checked portal.
  Keep the verification tab focused and visible, alert the user immediately
  with the exact URL, and resume on the **same open tab** after clearance.
  Use targeted queries instead of broad multi-page pagination to minimize
  re-challenges; if a site re-challenges every click (e.g., rotating IPv6),
  pause cleanly and hand the user a short copy-paste query list.
- **Drafts before sending:** When generating archival inquiry emails, always
  instruct any Gmail agent to create **Drafts only** and wait for explicit user
  approval before sending. Never invent phone numbers, IDs, or addresses.

## 7-Phase Workflow

### Phase 1: Intake & Spelling Matrix
1. Gather **every** known family fragment (names, nicknames, towns, immigration
   dates, marriages, stories, photos, PDFs, videos, living leads). Messy notes are fine.
2. Build a **spelling-variant matrix** before searching:
   - Hebrew / Yiddish / Arabic / Ladino / Russian / Ukrainian / Polish / French /
     Turkish / English transliterations, diminutives, and patronymics.
   - Check mother's maiden name too (civil records often used the mother's surname
     when parents had religious-only marriages).
3. Save the plan to `research/ACTION_PLAN.md` with parallel tracks (older
   generations, wartime/migration records, Israeli branch mapping, maternal/other
   sides, living relatives).

### Phase 2: Media & Oral Testimony Ingestion
- **PDF packets & scans:** If native PDF reading is unavailable, render pages to
  high-res PNGs via macOS Swift `PDFKit` and inspect visually with `read_file`.
- **Testimony videos (long MP4 / YouTube):**
  - For online videos (including Unlisted Yad Vashem embeds), fetch audio-only
    with `uvx yt-dlp -x --audio-format mp3` (NEVER use `--write-auto-sub` or
    trust YouTube auto-ASR, which mangles names and heritage words in Yiddish,
    Ladino, Arabic, Polish, or Russian).
  - Slice locally with `ffmpeg` (`imageio_ffmpeg` fallback if system `ffmpeg` is
    missing) into 10-minute mono 16 kHz MP3s (`-ac 1 -ar 16000 -b:a 32k`).
  - **Transcribe directly from audio** across parallel workers using absolute
    `[MM:SS]`/`[H:MM:SS]` timestamps, glossing heritage phrases inline in `[...]`,
    and write transcripts straight to `transcripts/`.
  - **Bilingual parity & biography:** Translate transcripts 1:1 into English
    (`*_en.md`) and verify exact ordered timestamp parity programmatically with
    Python. Optionally rewrite long oral testimonies into a faithful, multi-chapter
    literary biography in Hebrew & English (bracket archival cross-checks `[...]`,
    strictly omit birth years/dates/addresses of living relatives).
  - **Web-compressed video & portrait icon:** Compress talking-head testimony
    MP4s strictly under GitHub's 100 MB limit with `-movflags +faststart`
    (recipes in [site_and_data_spec.md](./references/site_and_data_spec.md)) for
    native synced playback. Extract a clean portrait still with
    `ffmpeg -frames:v 1 -q:v 2`, inspect visually, and crop a circular `64×64`
    PNG favicon + `favicon.ico` + `180×180` `apple-touch-icon.png` via `PIL`.

### Phase 3: Parallel Skeptical Archive Mining
- Read [archives_and_emails.md](./references/archives_and_emails.md) for verified
  Israeli & global portals (Yad Vashem, CZA, ISA, JPress, JewishGen, IGRA,
  GraveZ/BillionGraves, DARO/DAVO, and Sephardi/Mizrahi/Yemeni strategies).
- Apply the **5-Avenue Stalled-Line Rule** (variants, neighboring registers,
  **FAN** witnesses/neighbors/siblings, shiva notices/directories/PDF finding
  aids, and migration/tracing/compensation/probate) across the pre-1917
  Imperial, Ukraine (`Routes to Roots`, `Archium`, `Wikisource API`,
  `Duck Inspector`), Poland (`Polona`, `CBJ`), `JDC`, `Maapilim`, and Haifa
  Chevra Kadisha portals documented in `references/archives_and_emails.md`.
- Use the `browser` subagent (`Model: "flash"`) for JS-heavy archives such as
  Yad Vashem Names, Photos, and Testimonies. Search both **Latin and
  Hebrew/native scripts** (they can return different records — e.g., Soviet
  Extraordinary State Commission lists).
- **Check `collections.yadvashem.org` directly for video testimonies (`O.3`):**
  many official Yad Vashem YouTube videos are **Unlisted** and invisible to
  YouTube search — only the catalog record exposes the playable video and
  scanned transcript PDF. Also check `O.33` affidavits and municipal Holocaust
  center YouTube channels (`תיעוד שואה <עיר>`).
- **Always read original handwritten scans at high resolution.** Database metadata
  regularly introduces OCR/indexing errors (e.g., handwritten `כלתו` misindexed
  as `Son-in-law`, or female siblings misindexed as `Male`).
- Download relevant archival images locally into structured `assets/` folders
  (`direct_family/`, `documents/`, `places_and_maps/`, `unverified_branches/`,
  archive folder) and index every verified file in `assets/media_manifest.json`
  after checking with `PIL.Image`.

### Phase 4: Canonical Single-Source-of-Truth Data
- Follow the schema and privacy rules in
  [site_and_data_spec.md](./references/site_and_data_spec.md).
- Maintain **one** canonical file: `data/family_data.json` (`meta`, `branches`,
  `places`, `sources`, `people`, `research_leads`).
- Validate after every edit: `python3 -m json.tool data/family_data.json > /dev/null`.

### Phase 5: Offline Archive Outreach & Gmail Agent Pack
- For records withheld online (privacy-restricted survivor forms, 1945 arrival
  lists, unindexed vital records in Ukraine/Poland/Morocco/Yemen/etc.), draft
  focused inquiries using **only verified official emails** (or mark web-form-only
  organizations clearly without guessing addresses).
- Produce `research/GEMINI_EMAIL_AGENT_PROMPT.md` with copy-pasteable Draft-only
  instructions for the user's Gmail agent (template in
  [archives_and_emails.md](./references/archives_and_emails.md)).
- Log sent dates in `data/family_data.json` (`research_leads`).

### Phase 6: Approval-Gated Bilingual 7-View Offline Website
- Read [site_and_data_spec.md](./references/site_and_data_spec.md) and apply
  **modern-web-guidance** (`color-scheme`, `light-dark()` + fallback, `<dialog closedby="any">` + Safari fallback, CSS Grid + logical properties).
- **Approval gate:** FIRST generate a compact single-file preview with **1 person,
  1 annotated document (calibrated PIL highlight overlays), and 1 chapter**. Get
  explicit user approval on style and tone before building the full site.
- **Heirloom archival visual design:** Warm parchment palette (`#F9F7F2` /
  `#141311`), serif display headings, frosted sticky museum masthead with crest,
  clickable 5-stat overview plaques, and subtle CSS/SVG animations disabled under
  `prefers-reduced-motion: reduce`. Optionally generate decorative watercolor art
  (e.g., Nano Banana / Stitch ideation), labeled explicitly as decorative so
  archival records remain unmistakably distinct.
- Build the full single-file offline HTML (`site/<family>_archive_offline.html`)
  with **all 7 synchronized views reading from the same embedded JSON**:
  1. **Interactive Family Tree (3 modes)** — **Generation Tree** (cubic Bézier
     connectors, circular portrait avatars/monograms, generation lanes, gravestone
     indicator dots), **220° Radial Fan Chart** (Descendants & Ancestors with
     auto-upright tangential/radial labels), and **List & Search** — with
     **Pan & Zoom**, floating glass pill dock, and an **in-flow docked 4-tab
     Person Profile Drawer** (`Story | Family | Documents | Sources`) using CSS
     Grid (`.tree-shell`) + `position: sticky` on desktop (`> 920px`) and an
     inset bottom sheet on mobile (`≤ 920px`). Never use `position: fixed` for
     desktop side drawers in RTL/zoomed windows.
  2. Chaptered Story (mode switcher: Archive chapters + **Full Rewritten
     Survivor Biography**)
  3. Timeline (filterable by branch)
  4. **Real-Geography Offline World & Regional Journey Map** (stitched **Esri
     ArcGIS** Web Mercator basemaps — label-free `World_Physical_Map` for the
     macro journey + `World_Topo_Map` for regional closeups — embedded as
     compact JPEGs with shared `mx0/mx1/my0/my1` JSON bounds, halo-cased routes,
     curved sea arcs, dark-mode brightness dimming, and Esri attribution)
  5. Annotated Document Gallery (highlight selector, transcription, translation,
     *What it proves*)
  6. **Testimonies & Synced Video Tab** (native `<video>` with click-to-seek
     `[MM:SS]` timestamps, live `timeupdate` bilingual line highlighting, search,
     auto-scroll toggle, and automatic `youtube-nocookie.com` offline fallback)
  7. **Cemeteries & Gravestones Tab** (schematic SVG plot maps, downloaded
     headstone photos, verbatim inscriptions + translations, GraveZ/Waze/Google
     Maps navigation links, bidi-safe `<bdi dir="ltr">` date ranges)
- Include a **1-click Local Copy Download Modal** (`#downloadBtn` + `<dialog>`)
  offering a standalone offline HTML snapshot, sanitized JSON, printable
  Story+Transcripts TXT, and MP4 video download links.
- Support `?lang=en` / `?lang=he` direct URLs, embed the portrait favicon as a
  base64 data-URI in `<head>` (avoiding `file://` 404s), and apply
  `direction="ltr"` on `<svg>` plus `<bdi dir="ltr">` around year ranges and
  timestamps.
- **Important sharing finding:** Google Drive Preview executes JS on desktop Chrome
  for single-file HTML, **but Google Drive mobile app blocks JS** — always test
  phone delivery via hosted HTTPS (Phase 7).
- Verify with Playwright on **Desktop (`1440×900`, `1024×768`, `921×760`) &
  Mobile (`390×844`)** in **both Hebrew RTL & English LTR (`?lang=en`)**, Light
  & Dark: 0 console errors, all images loaded, `scrollWidth <= innerWidth + 2`
  across all **7** tabs, docked drawer bounds (no clipping, no header/stage
  overlap), basemap images & pins in bounds, live `<video>` duration/seek check,
  favicon checks, living-person privacy checked, and visually inspect
  screenshots with `read_file`.

### Phase 7: Dual-Repo Private Publishing (GitHub Pages) & WhatsApp Sharing
- Maintain **two separate repositories**:
  1. **Private full archive repo** (`<family>-family-archive`): stores data,
     assets, research, transcripts, and scripts (gitignore `*.mp4`, `*.mp3`,
     `*.m4a`, `*.wav`, `*.webm`, `site/videos/`, `site/publish/`).
  2. **Public encrypted GitHub Pages repo** (`<family>-family-site`): upload
     **only** `.nojekyll`, `robots.txt`, `favicon.ico`, `favicon.png`,
     `apple-touch-icon.png`, AES-256-GCM encrypted `index.html`, and optional
     web-compressed public testimony `videos/*.mp4` (`<100 MB` each).
- Run [encrypt_for_github_pages.py](./scripts/encrypt_for_github_pages.py)
  (AES-256-GCM + PBKDF2-SHA256 250k iterations, remember-on-device, embedded
  `--favicon`, and `?lang=en`/`?lang=he` gate detection persisted via
  `sessionStorage` through `document.write()` decryption).
- Keep the unencrypted `site/<family>_archive_offline.html` locally and in Google
  Drive as a permanent offline backup. Verify `ZERO_PLAINTEXT_LEAKS_OK` on
  `site/publish/index.html`, test wrong/right password on live HTTPS (`/` and
  `/?lang=en`), and provide ready-to-copy **Hebrew & English WhatsApp messages**.
