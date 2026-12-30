# Verified Archives, Regional Strategies & Gmail Draft Template

## Core Israeli Archives (Verified Contacts)
- **Yad Vashem Archives** (`collections.yadvashem.org`)
  - Official web form (preferred — avoids Salesforce Email-to-Case errors on long subjects): `https://forms.yadvashem.org/contact-us`
  - Reference / privacy-restricted survivor forms (direct descendants): `ref@yadvashem.org.il` (also `collect@yadvashem.org.il`; note `names.research@yadvashem.org.il` Salesforce Email-to-Case may fail to process emails — keep subjects short or use the web form!)
  - Testimonies / donations: `testimonies@yadvashem.org.il`
  - **Discovery tip:** Many `O.3` video testimonies are hosted as **Unlisted YouTube embeds** that do NOT appear in YouTube search — search `collections.yadvashem.org` directly (`O.3` video + scanned transcripts, `O.33` written affidavits). Also search YouTube for municipal Holocaust centers (`תיעוד שואה <עיר>`).
  - Pages of Testimony: `names.proj@yadvashem.org.il`
- **Central Zionist Archives (CZA)** — Aliyah lists, Jewish Agency cards, Betar/HeHalutz files
  - Family research: `familyresearch@wzo.org.il` (CC: `cza@wzo.org.il`) | `zionistarchives.org.il`
- **Israel State Archives (ISA)** — Mandate entry permits, ship lists, naturalization files
  - **Web Form ONLY** (`https://www.archives.gov.il` → "צור קשר", phone `02-5680680`). Legacy mailboxes (`research@archives.gov.il`, `isa@archives.gov.il`, `reading_hall@archives.gov.il`) are inactive/bounced as of Dec 2026.
- **National Library of Israel / Historical Jewish Press (JPress)** — `nli.org.il/he/newspapers` — search **shiva & condolence notices (`מודעות שבעה / ניחום אבלים`)** alongside obituaries; shiva notices often list married sisters' surnames, cousins, and grandchildren omitted from brief obituaries.
- **IGRA (Israel Genealogy Research Association)** — `genealogy.org.il` (free registration; pause for user login/CAPTCHA)
- **Cemeteries & Gravestones:** `gravez.me`, `billiongraves.com`, local **Chevra Kadisha** (ask for exact plot + father's name on stone)
- **Haifa Chevra Kadisha** (`https://kdh.org.il/`) — local Haifa burial records often containing full parent names, dates, origin/aliyah year, and **actual headstone photos** missing from GraveZ. **Always inspect the stone photo directly:** DB entries can misstate patronymics, and GraveZ occasionally displays a buggy Gregorian date (`1 Jan 1988`) beside the correct Hebrew date — cross-check with Chevra Kadisha and newspaper obituaries.
- **JDC Archives Names Index & 1944–1949 Aliyah Lists:** `https://names.archives.jdc.org/` & research guide `https://archives.jdc.org/genealogical-resources-on-immigrants-to-eretz-yisrael/` (refugee/DP cards in Italy/Europe and JDC-assisted immigration lists to Eretz Yisrael).
- **Atlit Clandestine Immigration Center / Maapilim Database:** `https://www.maapilim.org.il/` (`https://www.shimur.org/sites/atlit-detention-camp/?lang=en`). Often exposes the **exact ship name, arrival date, and ISA file + page number** — use those exact locators in the ISA web-form request. (Note: quick search applies OR matching on multi-word queries and may re-trigger Cloudflare per navigation.)
- **Municipal Historical Archives:** check each municipality's official historical archive contact before drafting.

## Regional Archive Notes

### Eastern Europe / Ashkenazi
- **Routes to Roots Archive Database** (`https://www.rtrfoundation.org/search.php`) — check town-level survival of Jewish vital, revision, and census books first, before searching blindly.
- **JewishGen** (`jewishgen.org`) — Yizkor Books, Unified Search, JRI-Poland. Always check **Hebrew community sites** too (local Hebrew landsmanshaft and town heritage sites) — English translations of Yizkor books are often incomplete.
- **Ukraine State Archives** (write in **Ukrainian + English summary**):
  - **Mandatory Article 5 ("On Citizens' Appeals") requirement:** Every inquiry to a Ukrainian State Archive MUST include the requester's **full name + patronymic** (*прізвище, ім'я, по батькові*) AND **full residential mailing address** (*місце проживання*) — otherwise the archive will bounce it as non-compliant!
  - Rivne Oblast (**DARO**): `archive_rv@arch.gov.ua` | `rv.archives.gov.ua`
  - Volyn Oblast, Lutsk (**DAVO**): `info@davo.voladm.gov.ua` (CC: `archive_volyn@arch.gov.ua`) | `volyn.archives.gov.ua`
- **Ukraine Online Discovery Portals:**
  - **Archium Inter-Archive Portal:** `https://searcharchives.net.ua/archives/` (cross-archive fonds, inventories, and digitized files)
  - **TsDIAK Kyiv:** `https://archium.cdiak.archives.gov.ua/` | **TsDIAL Lviv:** `https://archium.tsdial.archives.gov.ua/`
  - **Ukrainian Wikisource (`Архів:Архіви`):** `https://uk.wikisource.org/wiki/Архів:Архіви` (open MediaWiki Search API in `namespace 116` indexing archive files by town with Wikimedia Commons PDF links). **API hygiene:** batch up to 50 pages per `titles=` call, pace searches by ≥1.5s, and respect shared `uk.wikisource.org`/`commons.wikimedia.org` HTTP 429 limits. **District-index trap:** confirm whether a surname-index PDF covers *all* town files or just 1 of N districts before treating 0 hits as negative.
  - **Duck Inspector:** `https://inspector.duckarchive.com/` (maps Ukrainian `фонд/опись/дело` call numbers to FamilySearch `DGS` film numbers **and direct open scans** on **Babyn Yar Archive** `babynyar.org/archive/case/...`, Wikimedia Commons, and Google Drive folders even when no DGS film is listed)
  - **Ukrainian Metric-Book Union Catalog:** `https://genealogia.com.ua/`
- **Interwar Poland / Kresy & Holocaust Portals:**
  - **Szukaj w Archiwach:** `https://www.szukajwarchiwach.gov.pl/` | **Biblioteka Kresowa PTG:** `https://kresy.genealodzy.pl/` | **Polona:** `https://polona.pl/` (historical newspapers, directories, maps)
  - **CBJ / Jewish Historical Institute (JHI):** `https://cbj.jhi.pl/` + downloadable PDF finding aids at `https://www.jhi.pl/en/collections/inventories` (PDF inventories often contain personal/town indexes not covered by the web search)
  - **EHRI Portal:** `https://portal.ehri-project.eu/` | **YIVO Archives:** `https://archives.yivo.org/`
  - **Uzbekistan WWII Evacuation Database:** `https://evacuation.archive.uz/` (1941–1945 evacuees; verify against original list)
  - **NARA Passenger Manifest Annotations Guide:** `https://www.archives.gov/research/immigration/passenger-manifest-annotations` (decode naturalization/verification stamps on US manifests)
- **Pre-1917 Russian Empire Jewish Record Classes:**
  - **Crown Rabbi metric books** (*книги казённых раввинов*, bilingual Russian + Hebrew/Yiddish)
  - **Revision Lists** (*ревизские сказки*, 1795–1858 — key for early 19th-century generations)
  - **Urban Family Lists** (*посемейные списки* of *мещане*): remember legal ascription (*место приписки*) may be a nearby larger town rather than actual residence.

### Sephardi / Mizrahi / North African / Yemenite / Middle Eastern / Eretz Yisrael
- Adapt surname/town variants for **Hebrew, Arabic, Judeo-Arabic, Ladino, French, Ottoman Turkish, Italian, and English** (including phonetic spellings and clan/tribal/place-based surnames such as `Al-...`, `Ben-...`, `...i`).
- Key starting portals:
  - **CZA & ISA** (Aliyah certificates, Yemen/Iraq/Morocco/Libya/Iran/Turkey operation lists, Mandate naturalization, `One Million` / `Ezra & Nehemia` / `On Wings of Eagles` files).
  - **JPress** (Arabic/Hebrew/French/Ladino press in Israel, Egypt, Iraq, Morocco, Tunisia, Turkey).
  - **Ben-Zvi Institute / Central Archives for the History of the Jewish People (CAHJP)** & community heritage centers (e.g., Babylonian Jewry, Moroccan, Yemenite, Libyan, Salonika heritage museums).
  - **World Sephardic / North African / Yemenite association lists**, **Hevra Kadisha** (vital for Hebrew patronymics across generations), and **Montefiore Censuses** (19th-century Eretz Yisrael).
  - Check **Yad Vashem** for North African, Greek, Libyan, and Yugoslav Sephardi/Mizrahi branches too.

#### Iranian-Jewish (Persian) Research Notes
- **Late fixed surnames (1920s–1930s):** Mandatory family names (*Shenasnameh*) were introduced under Reza Shah, so pre-1930 Iranian records rarely rely on fixed surnames. Always search by **given name + patronymic (`ben`/`bat`) + city** (`Tehran` / `Téhéran`, `Shiraz`, `Isfahan`, `Hamadan`, `Kashan` / `Cachan`, `Yazd`, `Sanandaj`) + **occupation/title** (e.g., `Hakim`, `Dayan`, `Melamed`, or communal/religious titles), not surname alone.
- **Iranian Solar Hijri (*Shamsi*) calendar:** Official Iranian dates follow the Solar Hijri calendar (e.g., `1950` ≈ `1328–1329`, `1970` ≈ `1348–1349`). Preserve dates exactly as written and verify the calendar system before converting.
- **Key Iranian-Jewish portals:**
  - **Alliance Israélite Universelle Digital Library** (`https://www.bibliotheque-numerique-aiu.org/`): French school registers, teacher/student lists, and community correspondence for Tehran (1898+), Shiraz, Isfahan, Hamadan, and Kashan (`Cachan`).
  - **JDC Archives Names Index** (`https://names.archives.jdc.org/`): Iran/Tehran transit relief records (including Beheshtiyeh camp) and 1949–1960s emigration lists.
  - **National Library of Israel Ketubot Collection & CAHJP** (`https://www.nli.org.il/en/discover/archives/cahjp`): Digitized illuminated Persian/Iranian ketubot (19th–early 20th c.) plus Iranian Jewish community fonds. When online catalogs search titles only, check attached **PDF finding aids** for town/surname indexes.
  - **Center for Jewish Art** (`https://cja.huji.ac.il/`), **JewishGen JOWBR** (`https://www.jewishgen.org/databases/cemetery/`), **IGRA Collection Directory** (`https://genealogy.org.il/list-of-databases-with-descriptions/`), and **Qatar Digital Library** (`https://www.qdl.qa/en` for British consular/trade/passport records in Persia).
- **Cemetery distinction & coverage:** Tehran's `beheshtezahra.tehran.ir` is the Muslim municipal cemetery; Tehran's Jewish cemetery is **Beheshtieh** (not indexed there). Because West Asia lacks a universal open civil index, always record the exact index, community, place, and year span checked before treating a miss as negative evidence.

## Reusable Gmail Agent Prompt Rules
When generating `research/GEMINI_EMAIL_AGENT_PROMPT.md` for a user's Gmail agent:
1. Instruct the agent to create **Gmail Drafts ONLY** — never auto-send.
2. Require a summary table (`Recipient | CC | Subject | Language | Status = Drafted`).
3. Keep placeholders like `[להשלמה: טלפון לחזרה]` instead of inventing personal details.
4. For web-form-only organizations, explicitly forbid guessing an email address; provide ready-to-paste text + the verified URL.
5. Attach/cite exact archive Item IDs, dates, towns, and ALL spelling variants.

## Evidence Discipline & Stalled-Line Playbook
- **Record-Gap Audit before "not found":** verify book survival and index year coverage before concluding absence. Explicitly distinguish a *documented destroyed book* vs. a *surviving unindexed scan* vs. *blocked access*.
- **5-Avenue Rule before declaring a dead end:** test 5 materially different record creators (not 5 spellings of one query):
  1. Name/script/date variants
  2. Civil/religious registers & neighboring towns (~15 km)
  3. Relatives & **FAN** (Friends, Associates, Neighbors — witnesses, neighbors, siblings)
  4. Indirect community records (shiva notices, historical directories, burial societies, landsmanshaft)
  5. Migration, tracing (`JDC`/`CZA`/`ISA`), compensation (`Wiedergutmachung`/property claims), and probate
- **Source Independence (`independence_group`):** treat an index and its own scan, or multiple trees derived from the same family packet, as ONE evidence chain — never double-count derivatives as independent corroboration. **Yad Vashem duplicate-scan check:** compare the underlying image filename before counting two Item IDs as independent — children listed in Section 14 of a parent's Page of Testimony are indexed as separate Item IDs pointing to the exact same scan.
- **Namesake Separation, Same-Name Sibling Check & Hebrew Sunset Nuance:** never merge candidates on name + age + town alone; keep candidates separate with a for/against evidence table naming the single record that would settle identity. In Ashkenazi families, two contemporaries bearing the **exact same given name** in the same town are almost certainly cousins (or unrelated), not living brothers — check naming rules before proposing sibling links. Account for Hebrew day rollover at sunset (a 1-day Gregorian difference on gravestones is a review cue, not an automatic contradiction).
