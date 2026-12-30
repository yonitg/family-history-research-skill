# Canonical Data Schema, Highlight Calibration & 7-View Offline Site Spec

## 1. Canonical Data File (`data/family_data.json`)
Top-level keys:
- `meta`: `{ title_en, title_he, last_updated, research_status, privacy_policy }`
- `branches`: `[{ id, name_en, name_he, color, confirmed_link }]`
- `places`: `[{ id, name_en, name_he, lat, lng, country }]`
- `sources`: `[{ id, title_en, title_he, evidence_type, url?, file? }]`
  - Standard `evidence_type` values: `family_memory`, `oral_testimony`, `written_testimony`, `eyewitness_testimony`, `eyewitness_yizkor`, `yizkor_book`, `family_packet_and_map`, `yad_vashem_pot`, `yad_vashem_survivor_form`, `yad_vashem_list`, `memorial_list`, `archive_photo_collection`.
- `people`: `[{ id, name_en, name_he, branch, living, relation_to_editor_he, parents?, spouse_ids?, places?, sources?, birth_year?, birth_year_approx?, death_year?, death_year_approx?, death_date?, death_place?, note_he?, open_questions_he? }]`
- `research_leads`: `[{ id, track, title_he, url?, status }]`

### Programmatic Privacy Enforcement
Inside `build_site.py`, whenever `person.get("living") is True`:
- **Strip** `birth_year`, `birth_place`, `death_year`, `note_he`, `years`, `places`, and any address/phone/ID fields.
- Output **only** `id`, `name_he`, `name_en`, `branch`, `living: true`, `gen`, `relation_he`, `relation_en`, and `parents`.
- Avoid putting birth years inside visible strings (and assert in Playwright that living profiles contain no birth years, IDs, or addresses).

## 2. Highlight Box Calibration (`PIL.ImageDraw`)
Never guess CSS percentage overlays blind:
1. Draw labeled percentage rectangles onto a scratch copy (`scratch/calib_<doc>.jpg`).
2. Inspect the image with `read_file`.
3. Adjust `left`, `top`, `width`, `height` percentages until every box frames the exact handwritten line cleanly (especially avoiding any private address lines on scanned forms).

## 3. Single-File Offline HTML Requirements
- **Zero external resource loads** (no CDNs, Google Fonts, external images, or external map tiles) — embed optimized JPEG `data:image/jpeg;base64,...` URIs once inside an `images` dictionary in `<script id="archiveData">`.
- Keep total unencrypted HTML compact (~1.0–2.5 MB; resize images via `PIL` to ~480–900 px wide, JPEG quality ~62–72).
- **Modern Web Guidance:**
  - `<meta name="color-scheme" content="light dark">` + `:root { color-scheme: light dark; }`.
  - `light-dark()` tokens with `@supports not (color: light-dark(white, black))` fallbacks.
  - Native `<dialog id="zoomDialog" closedby="any" aria-labelledby="zoomTitle">` with `!('closedBy' in HTMLDialogElement.prototype)` click-outside fallback for Safari.
  - Accessible tabs (`role="tablist"`, `role="tab"`, `aria-selected`), `:focus-visible`, `@media (prefers-reduced-motion: reduce)`.
- **RTL & Bilingual Parity:**
  - Toggle `document.documentElement.lang` (`he`/`en`) and `dir` (`rtl`/`ltr`) instantly across all 5 views.
  - Wrap numeric ranges (e.g., `~1903–1985`, `?–1942`) in `<bdi dir="ltr">...</bdi>` so Hebrew RTL doesn't reverse them.
- **Offline SVG Journey Map:**
  - Compute positions directly from `places` lat/lng.
  - Provide both **Full Journey** (macro hubs only, explicit collision-free `[dx, dy, anchor]` label offsets!) and **Regional Closeup** (all local towns/villages).

## 4. Playwright Verification Checklist
Test with real headless Chrome/Chromium before finishing:
- **Desktop (`1440×900`, `1024×768`, `921×760`)** & **Mobile (`390×844`)** in **both Hebrew (RTL) & English (LTR via `?lang=en`)** + **Light & Dark**.
- Assert `0` console errors & `0` page errors.
- Assert every visible `<img>` (with non-empty `getAttribute('src')`) has `complete === true && naturalWidth > 0`.
- Assert `document.documentElement.scrollWidth <= window.innerWidth + 2` across all **7** views on mobile 390px in both languages.
- **Docked Drawer Bounds Check (`diagram` & `fan` modes, Jacob/root profile open):**
  - Desktop (`> 920px`): `drRect.left >= 8`, `drRect.right <= innerWidth - 8`, `drRect.top >= hdrRect.bottom - 2`, and `drRect.right <= stageRect.left + 2` (RTL) / `drRect.left >= stageRect.right - 2` (LTR).
  - Mobile (`≤ 920px`): bottom sheet `drRect.left >= 6`, `drRect.right <= innerWidth - 6`, scrim visible.
- **Map Basemap Check:** Verify both Full Journey and Regional Closeup render `<image class="map-basemap">` with a `data:image/jpeg;base64,...` href and all pins fall inside `[0..900, 0..600]`.
- Click through all 7 views, SVG tree & Fan Chart nodes, living-person privacy cards, Story ↔ Survivor Biography toggle, map mode toggles, document highlight buttons, `<dialog>` zoom & download copy modals, Cemeteries plot pins, and Testimonies search/seek.
- Assert favicon `<link rel="icon">` data-URI exists on both gate & archive (no relative `favicon.ico` 404s under `file://`), and `/favicon.ico` + `/apple-touch-icon.png` return HTTP `200` live.
- Test encrypted `index.html` on live HTTPS: `?lang=en` gate renders English LTR, wrong password shows error cleanly, correct password decrypts in the requested language, and `<video>` loads (`readyState >= 1`, `duration > 0`) and seeks (`currentTime`) on `[MM:SS]` click!
- Capture and visually inspect screenshots via `read_file` to catch overlapping map labels, RTL clipping, dark-mode contrast issues, or watermarked basemap tiles.

## 5. GitHub Pages Private Publishing
```bash
python3 scripts/encrypt_for_github_pages.py \
  --input site/<family>_archive_offline.html \
  --output site/publish/index.html \
  --password "<YOUR_FAMILY_PASSWORD>" \
  --title-he "ארכיון משפחת ..." \
  --title-en "... Family Archive" \
  --favicon assets/direct_family/<portrait>_favicon_64.png
```
Upload **only** `.nojekyll`, `robots.txt`, `favicon.ico`, `favicon.png`, `apple-touch-icon.png`, encrypted `site/publish/index.html` → `index.html`, and optional compressed public testimony `videos/*.mp4` (`<100 MB` each) to the public Pages repo (`main` branch root). Never commit plaintext HTML, `family_data.json`, raw `assets/`, or the password itself. Verify `ZERO_PLAINTEXT_LEAKS_OK` before pushing.

## 6. Visual SVG Tree, Fan Chart, Docked Drawer, Real Basemaps & Heirloom UI
- **Prevent CSS Grid horizontal overflow on `390px` mobile:** Apply `min-width: 0` on `.tree-shell > *, .tree-layout > *, .map-layout > *, .doc-viewer > *, .bio-hero > *, .cem-layout > *`, and `overflow-wrap: anywhere` on drawer/transcript paragraphs.
- **3-Mode Interactive Family Tree + Pan & Zoom Pill Dock:**
  - **Generation Tree:** Cubic Bézier connectors, horizontal archival generation lanes, circular portrait avatars (with crisp initials monograms fallback), double-line marriage rings, dashed lead borders, and golden indicator dots for people with gravestone photos.
  - **220° Radial Fan Chart (`descendants` & `ancestors`):** Sweeping upward arch centered on the founder couple's dual portraits. Automatically switch steep side-wedge labels (`|tangentialAngle| > 65°`) to radial orientation so text stays upright and legible.
  - **List & Search:** Branch filter chips + instant search box.
  - Provide pointer-drag panning + zoom buttons (`− / % / +`) + `Ctrl/Cmd`+wheel zoom inside a floating bottom frosted pill dock (`backdrop-filter: blur(12px)`). Hide hover tooltips whenever the drawer is open.
- **Docked 4-Tab Person Profile Drawer (CRITICAL RTL Guardrail):**
  - **Never use `position: fixed` for desktop side drawers** — in RTL or zoomed Chrome windows it floats over the sticky masthead and clips off the left edge!
  - Instead, render `#personDrawer` inside `#view-tree` within a `.tree-shell` CSS Grid inside a wide page container (`max-width: 1560px` on `.hdr-top`, `.tabs-wrap`, `main`, keeping `.chapter { max-width: 74ch; }` for readable prose): `minmax(0, 1fr)` closed → `minmax(0, 1fr) minmax(290px, 340px)` with `.with-drawer` so multi-generation SVG trees stay large and readable beside the drawer.
  - Desktop (`> 920px`): `position: sticky; top: calc(var(--hdr-h, 132px) + 10px); max-height: min(640px, calc(100vh - var(--hdr-h, 132px) - 24px));` — measure `.hdr` height into `--hdr-h` on render & `resize`. Set `overflow-x: clip;` on `body` (NOT `overflow-x: hidden`) and `animation-fill-mode: backwards` on `.panel` / `.person-drawer` so no lingering `transform` breaks `sticky`.
  - Mobile (`≤ 920px`): single-column grid + inset bottom sheet (`position: fixed; top: auto; bottom: 0; inset-inline: 8px; width: auto; max-width: calc(100vw - 16px); max-height: 82dvh; z-index: 45;`), with scrim shown only when `window.innerWidth <= 920`.
  - Tabs: `Story | Family | Documents | Sources`, plus `Escape` key dismiss.
- **RTL inside `<svg>`:** Always set `direction="ltr"` on `<svg>` containers (otherwise Hebrew `dir="rtl"` clips `text-anchor` labels and reverses numeric ranges). Wrap year ranges (`~1903–1985`) and timestamps (`[04:20]`) in `<bdi dir="ltr">...</bdi>` in HTML cards.
- **Real-Geography Offline World & Regional Basemaps (Web Mercator `EPSG:3857`):**
  - **CartoDB warning:** `basemaps.cartocdn.com` tiles now return watermarked `"API KEY REQUIRED"` tiles — avoid them unless the user supplies a key.
  - **Verified free keyless Esri ArcGIS REST tiles** (`TILE_SIZE = 256`, URL order **`{z}/{y}/{x}`**, NOT `{z}/{x}/{y}`!):
    - **Macro / Full Journey (`full`):** `World_Physical_Map` (`z=6`, **completely label-free** warm parchment/blue relief — zero English label clash in Hebrew mode!). Attribution: `© Esri, USGS, NOAA`.
    - **Regional Closeup:** `World_Topo_Map` (`z=10`, crisp rivers, roads, rail corridors, and town silhouettes). Attribution: `© Esri, HERE, Garmin`.
  - Stitch tiles at build time into exact `1.5:1` (`900×600`) JPEG basemaps (`assets/places_and_maps/*.jpg`) + write exact normalized Web Mercator bounds (`mx0, mx1, my0, my1, w, h`) into `basemaps_meta.json`. Embed both JPEGs (~60–100 KB each) inside `<script id="archiveData">` for 100% offline use.
  - In JS `renderMap()`, project every `(lat, lng)` with exact Web Mercator `mercX`/`mercY`, render `<image class="map-basemap" preserveAspectRatio="none"/>`, dim it softly in dark mode (`filter: brightness(0.76) contrast(1.08) saturate(0.86)` — **never** `invert()`!), add a subtle `var(--map-halo)` casing underneath route lines with a gentle quadratic Bezier (`Q`) for sea crossings, use `paint-order: stroke; stroke: var(--map-halo);` on bilingual labels with collision-free `[dx, dy, anchor]` offsets, and always visually inspect the stitched JPEGs with `read_file` for watermarks or blank tiles.
- **Heirloom Archival Aesthetic & View 7 (Cemeteries):**
  - Warm archival parchment tokens (`#F9F7F2` / `#141311`), serif display typography (`Frank Ruhl Libre` / `Georgia`), frosted sticky masthead with crest, clickable 5-stat overview plaques, subtle animations (`heroDrift`, `drawPath`, `pinPulse`, `drawerIn`, `fadeRise`) disabled under `prefers-reduced-motion: reduce`.
  - Optionally explore layouts via Stitch MCP and generate **decorative** watercolor illustrations (clearly labeled decorative so verified archival records stay unmistakable).
  - **View 7 (`בתי העלמין` / `Cemeteries`):** Schematic SVG plot maps per cemetery, downloaded headstone photos (click-to-zoom), verbatim Hebrew inscriptions + English translations, plot/row/spot coords, and GraveZ / Waze / Google Maps links.
- **1-Click Local Copy Download Modal (`#downloadBtn` + `<dialog closedby="any">`):**
  - Generate fresh Blob downloads client-side with dynamic counts (`D.people.length`, `D.documents.length`): (1) standalone offline HTML snapshot (cloned DOM with cleared tab containers & reset dialogs), (2) sanitized JSON data (without base64 `images` blob), (3) Story & Transcripts TXT, and (4) direct download links for local/hosted MP4s.
- **Inline Base64 Favicons:** Embed `64×64` PNG and `180×180` touch-icon as `data:image/png;base64,...` URIs in `<head>` (avoid relative `favicon.ico` links that produce console 404 errors when opened via `file://`).

## 7. Synced Testimony Videos, Compression Recipes, Favicon & `?lang=en` Handoff
- **GitHub 100 MB limit — verified `ffmpeg` streaming recipes (`+faststart`):**
  - **55–65 min talking-head (`480×360`):**
    `-c:v libx264 -crf 28 -preset fast -maxrate 145k -bufsize 290k -pix_fmt yuv420p -movflags +faststart -c:a aac -ac 1 -ar 44100 -b:a 48k` → ~61–72 MB.
  - **90–120 min talking-head:**
    `-vf "scale='min(480,iw)':-2" -r 15 -c:v libx264 -crf 30 -preset fast -maxrate 68k -bufsize 136k -pix_fmt yuv420p -movflags +faststart -c:a aac -ac 1 -ar 22050 -b:a 36k` → ~72–85 MB.
- **Synced `<video>` + transcript JS contract:**
  - Native `<video id="testimonyVideo" controls playsinline preload="metadata" poster="...">` pointing to `videos/<file>.mp4`.
  - Click on `[data-seek="<sec>"]` sets `video.currentTime = sec; video.play();`.
  - `timeupdate` listener highlights the matching `.tr-row[data-sec]` in the active language, with an opt-in auto-scroll checkbox (`scrollIntoView({block:'nearest'})`).
  - Attach `error` listener on `<video>` and `<source>` to swap in a `youtube-nocookie.com/embed/<YT_ID>` iframe automatically when opened offline without the `videos/` folder.
  - Note: Python's `SimpleHTTPRequestHandler` ignores HTTP `Range` headers; always test seeking (`currentTime`) against GitHub Pages HTTPS (or a Range-capable server).
- **Timestamp parity regex (supports ranges like `[55:00–55:09]`):**
  `r"^\[(\d{1,2}:\d{2}(?::\d{2})?)(?:[–-]\d{1,2}:\d{2}(?::\d{2})?)?\]\s*(.+)$"`
- **`?lang=en` / `?lang=he` handoff across decryption:** Parse `new URLSearchParams(window.location.search).get("lang")` on the password gate, save to `sessionStorage.setItem("family_archive_lang_v1", lang)` before `document.open(); document.write(html); document.close();`, and read both query param and `sessionStorage` inside the decrypted archive. Update `history.replaceState` when toggling languages.
- **Custom portrait favicon (`PIL`):** Crop a tight square centered on the face, save a `180×180` full-bleed PNG (`apple-touch-icon.png`), an anti-aliased circular-masked `64×64` RGBA PNG (base64 data-URI embedded in both gate and archive `<head>`), and a multi-size `favicon.ico` (`[(16,16),(32,32),(48,48)]`).
