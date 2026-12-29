<div align="center">
  <img src="icon.png" alt="Maktabatullah Lughat Search Engine Logo" width="150"/>
  <h1>📖 Maktabatullah Lughat Advance Search Engine | 📖 مکتبۃ اللہ لغت ایڈوانس سرچ انجن</h1>
  <p>
    <strong>An advanced offline-first trilingual search engine for Arabic, Urdu, and English Lughat (dictionaries &amp; classical lexicons) with regular expression, root-based search, diacritic folding, synonym expansion, and PDF book indexing.</strong>
    <br/>
    <strong>ایک جدید آف لائن فرسٹ سہ لسانی سرچ انجن برائے عربی، اردو اور انگریزی لغات، جس میں ریگولر ایکسپریشن، تلاشِ جذر، اعراب نظرانداز، مترادفات کی توسیع، اور مستند کتبِ لغت کے صفحہ وار حوالہ جات موجود ہیں۔</strong>
  </p>
</div>

---

## 📜 Table of Contents | 📜 فہرست مضامین

* [✨ Features & Modules | ✨ خصوصیات اور ماڈیولز](#-features--modules--خصوصیات-اور-ماڈیولز)
* [🧭 Application Modules Walkthrough | 🧭 ایپلی کیشن کے تمام ماڈیولز کی تفصیل](#-application-modules-walkthrough--ایپلی-کیشن-کے-تمام-ماڈیولز-کی-تفصیل)
* [🖼️ Legacy Screenshots | 🖼️ پرانے ورژن کے اسکرین شاٹس](#️-legacy-screenshots--پرانے-ورژن-کے-اسکرین-شاٹس)
* [🛠️ Technologies Used | 🛠️ استعمال شدہ ٹیکنالوجیز](#️-technologies-used--استعمال-شدہ-ٹیکنالوجیز)
* [🚀 Getting Started | 🚀 آغاز کیسے کریں](#-getting-started--آغاز-کیسے-کریں)
* [📊 Data Files & Usage | 📊 ڈیٹا فائلیں اور استعمال](#-data-files--usage--ڈیٹا-فائلیں-اور-استعمال)
  * [Words/Records Count | الفاظ/ریکارڈز کی تعداد](#wordsrecords-count--الفاظریکارڈز-کی-تعداد)
  * [Classical Lughat PDF Index | کتبِ لغت پی ڈی ایف انڈیکس](#classical-lughat-pdf-index--کتبِ-لغت-پی-ڈی-ایف-انڈیکس)
* [⚙️ Search Options & Match Modes Explained | ⚙️ تلاش کے اختیارات اور انداز کی وضاحت](#️-search-options--match-modes-explained--تلاش-کے-اختیارات-اور-انداز-کی-وضاحت)
* [🔤 Search Operators & Keyboard Shortcuts | 🔤 تلاش کے آپریٹرز اور کی بورڈ شارٹ کٹس](#-search-operators--keyboard-shortcuts--تلاش-کے-آپریٹرز-اور-کی-بورڈ-شارٹ-کٹس)
* [💾 Offline Caching, Import & Backup | 💾 آف لائن کیش، درآمد اور بیک اپ](#-offline-caching-import--backup--آف-لائن-کیش-درآمد-اور-بیک-اپ)
* [📄 Additional Documentation | 📄 اضافی دستاویزات](#-additional-documentation--اضافی-دستاویزات)
* [🤝 Contributing | 🤝 اشتراک](#-contributing--اشتراک)
* [©️ License | ©️ لائسنس](#️-license--لائسنس)

---

## ✨ Features & Modules | ✨ خصوصیات اور ماڈیولز

* **🌍 World Languages — 26 On-Demand Translation Packs | 🌍 دنیا کی ۲۶ زبانیں**: A lazy-loaded multilingual layer built from `data_multilingual.db` — French, Spanish, German, Russian, Chinese, Japanese, Korean, Portuguese, Italian, Turkish, Persian, Hindi, Bengali, Indonesian, Malay, Dutch, Polish, Vietnamese, Thai, Greek, Hebrew, Swedish, Ukrainian, Romanian, Arabic→English and Urdu→English (`1,713,378` clean entries). Each pack downloads only when selected, caches in `IndexedDB` forever, and searches bidirectionally (e.g. Français→English/Urdu/Arabic **and** English→Français) with per-language pronunciation voices. | ہر زبان کا پیک صرف منتخب کرنے پر ڈاؤن لوڈ ہوتا ہے، پھر ہمیشہ آف لائن دستیاب رہتا ہے۔
* **🔍 Advanced Regex & Custom Lughat Search | 🔍 جدید ریگولر ایکسپریشن اور لغت سرچ**: Utilize complex patterns and Urdu/Arabic shorthand operators (`۔`, `،`, `؎`, `'`, `٭`, `؟`, `ٓ`, `؛`, `&`, `/`, `|`, `""`) for precise searches across `343,660` entries. | `343,660` اندراجات میں درست تلاش کے لیے پیچیدہ پیٹرن اور اردو/عربی علامات استعمال کریں۔
* **📚 Trilingual Lughat Support | 📚 سہ لسانی لغات کی معاونت**: Search across Arabic–Urdu (`201,051`), English–Urdu (`116,331`), and Classical Lughat PDF Index (`26,278`) entries seamlessly. | عربی-اردو، انگریزی-اردو اور مستند کتبِ لغت کے انڈیکس میں بیک وقت تلاش کریں۔
* **🌱 Arabic Root (Jazr) Finder | 🌱 تلاشِ جذر / ثلاثی مادہ**: Find derived Arabic forms (nouns, verbs, participles) by entering 2–4 root letters (e.g., `کتب` or `ک ت ب`). | اصل حروفِ مادہ درج کر کے تمام مشتق الفاظ تلاش کریں۔
* **🔤 Alphabetical Dictionary Browser | 🔤 حروفِ تہجی براؤزر**: Browse dictionary entries alphabetically across Arabic/Urdu (`ا–ی`) and English (`A–Z`). | عربی، اردو اور انگریزی حروفِ تہجی کے لحاظ سے الفاظ دیکھیں۔
* **💾 Offline First with File Fallback | 💾 آف لائن فرسٹ اور فائل لوڈر**: Caches `data.AM` in `IndexedDB` via `localforage` after initial load, and includes a manual `.AM`/`.CSV` file picker fallback if opened locally without a web server (`file://`). | پہلی لوڈنگ کے بعد بغیر انٹرنیٹ کام کرتا ہے اور مقامی فائل لوڈ کرنے کی سہولت بھی موجود ہے۔
* **💡 Smart Search Options | 💡 ذہین تلاش کے اختیارات**:
  * **Ignore Diacritics & Letter Variants (`اعراب نظرانداز`)**: Normalizes Arabic diacritics (`َ ِ ُ ً ٍ ٌ ْ ّ ٓ ٰ ؒ`) and orthographic variants (`آ أ إ ٱ`→`ا`, `ؤ`→`و`, `ك`→`ک`, `ى ي ے`→`ی`, `ہ ھ ة ۃ ه`→`ہ`) while preserving exact diacritics inside highlighted results.
  * **Synonyms Expansion (`مترادف الفاظ`)**: Expands standalone words cleanly via `lughat_synonyms.js` using word-boundary protection (plus custom user-defined synonym groups).
  * **English Search & EN→UR Query Bridge (`انگریزی سرچ`)**: Searches English entries directly or translates English words to Urdu equivalents via an instant `O(1)` lookup map built from `eng_ur_db.js` (`9,974` pairs).
  * **Ignore Word Order (`ترتیب نظرانداز`)**: Linear-time lookahead matching (`(?=.*w1)(?=.*w2)`) for multi-word queries regardless of order.
  * **Instant Live Search (`فوری تلاش`)**: Optional debounced real-time search as you type.
* **🎯 Match Modes & Relevance Sorting | 🎯 تلاش کے انداز اور موزونیت کی ترتیب**:
  * Match Anywhere (Smart Regex), Headword Only (`صرف لفظ/عنوان`), Starts With (`شروع سے`), Whole Word (`مکمل لفظ`), Root (`جذر / مادہ`), and Literal Text (`سادہ متن`).
  * Sort by Relevance (Headword matches prioritized), Alphabetical (`Intl.Collator`), or Database Order.
* **🔄 Secondary Result Filter | 🔄 نتائج کو مزید فلٹر کریں**: Filter all matched results in real time with dual-color highlighting (`#txtR`), without losing formatting or pagination.
* **⌨️ Virtual Arabic/Urdu & Operator Pad | ⌨️ ورچوئل حروف و علامات پیڈ**: One-click insertion of special Arabic/Urdu characters (`آ أ إ ؤ ئ ة ى گ چ پ ژ ڈ ڑ ں ے`) and search operators.
* **📜 Search History | 📜 تلاش کی تاریخ**: Recent query chips (up to 14 items) with one-click re-run, individual deletion, and Clear All support.
* **🔖 Bookmarks, Study Notes, Custom Dictionary & Flashcards | 🔖 محفوظ الفاظ، ذاتی نوٹس، ذاتی لغت اور فلیش کارڈز**:
  * Bookmark any entry, attach personal study notes, add custom dictionary entries (`ذاتی لفظ`), listen to pronunciation (`speechSynthesis`), and study via interactive flip-card Flashcards.
* **📖 Word Detail Inspector | 📖 لفظ کی تفصیل ونڈو**: Shows clean typography, diacritic-stripped form, letter-by-letter breakdown, personal note editor, and clickable related dictionary entries.
* **📤 Export & Print | 📤 برآمد اور پرنٹ**: Export search results to **CSV** (UTF-8 BOM) or **TXT**, copy entries in one click, or print using clean print stylesheets.
* **🎨 Flat Minimalist Industry-Standard UI | 🎨 سادہ، جدید اور پیشہ ورانہ انٹرفیس**:
  * Light & Dark theme toggle, Nastaleeq / Naskh script toggle, adjustable entry font size (`A-` / `A+`), responsive mobile-first layout, and chunked pagination (50 per page + cross-browser infinite scroll).

---

## 🧭 Application Modules Walkthrough | 🧭 ایپلی کیشن کے تمام ماڈیولز کی تفصیل

| Tab / Module | Urdu Name | Purpose & Capabilities |
|---|---|---|
| **Search Workbench** | **تلاش** | Scope tabs (`تمام لغات`, `عربی و اردو لغات`, `انگریزی اردو لغت`, `کتب حوالہ جات PDF`, `ذاتی لغت`, `🌍 دنیا کی زبانیں`), search & filter bars, match mode selector, options strip, virtual pad, history chips, result toolbar (sort/CSV/TXT/Print), word discovery cards, and paginated results. |
| **Alphabetical Index** | **حروفِ تہجی** | Browse all headwords alphabetically across Arabic/Urdu (`ا–ی`) and English (`A–Z`) with instant counts and pagination. |
| **Roots & Synonyms** | **جذر و مترادفات** | Two-column workspace: (1) Arabic Trilateral/Quadrilateral Root Explorer (`تلاشِ جذر`) with sample chips; (2) Synonym Dictionary browser (`مترادفات کا ذخیرہ`) with filter, click-to-search, and custom synonym group creator. |
| **Lughat Books Library** | **کتبِ لغت** | Directory of the 8 classical Lughat PDF books with entry counts, direct book-filtered browsing, PDF opening, and configurable PDF base folder path. |
| **Saved & Flashcards** | **ذخیرہ و مشق** | Manage bookmarked entries and personal notes, filter saved words, add custom entries (`+ ذاتی لفظ`), export bookmarks as JSON, and study using interactive flip-card Flashcards (from Saved or Random entries). |
| **Settings & Data** | **ترتیبات و ڈیٹا** | Database statistics (`Total`, `AR/UR`, `EN & PDF`), `IndexedDB` cache status, reload `data.AM`, manual `.AM`/`.CSV` file import, **🌍 multilingual pack manager (26 languages: load / update / remove, manual `.am` import fallback)**, full JSON Backup & Restore, and Clear Search History. |
| **Interactive Guide** | **رہنمائی** | Bilingual operator reference table with clickable one-click `Try Now` examples. |

---

## 🖼️ Legacy Screenshots | 🖼️ پرانے ورژن کے اسکرین شاٹس

> [!NOTE]
> The `main` branch contains the redesigned flat minimalist UI without the legacy v1 screenshots. All original v1 screenshots (`pic (1).png` – `pic (12).png`) and the original v1 code are preserved on the `v1-legacy-screenshots` branch.
> پرانے ورژن کے تمام اسکرین شاٹس اور پرانا کوڈ `v1-legacy-screenshots` برانچ میں محفوظ ہیں۔

---

## 🛠️ Technologies Used | 🛠️ استعمال شدہ ٹیکنالوجیز

* **HTML5 & Semantic Markup | HTML5**: Accessible RTL/LTR layout with `dir="auto"` per entry.
* **Modern Flat CSS3 | جدید CSS3**: CSS custom properties for Light/Dark themes, Nastaleeq/Naskh font switching, responsive grids, and `@media print` rules (zero external CSS framework dependency for true offline use).
* **Vanilla JavaScript (ES6+) | جاوا اسکرپٹ**: Pre-indexed in-memory search engine across `343,660` entries, character-offset diacritic-preserving highlighter, `Intl.Collator` sorting, Web Speech API (`speechSynthesis`), and Blob file exports.
* **localForage (`localforage.js`) | لوکل فوریج**: Offline `IndexedDB` persistence for `data.AM`.
* **Modular Data Files**: `data.AM`, `data.csv`, `eng_ur_db.js`, and `lughat_synonyms.js`.

---

## 🚀 Getting Started | 🚀 آغاز کیسے کریں

1. **Clone or download this repository. | اس ریپوزٹری کو کلون یا ڈاؤن لوڈ کریں۔**
2. **Navigate to the project directory. | پروجیکٹ ڈائریکٹری میں جائیں۔**
3. **Serve via local web server (e.g. `http://localhost/Lughat/`) or open `index.html` in a modern browser. | لوکل سرور کے ذریعے کھولیں یا جدید براؤزر میں `index.html` کھولیں۔**
   * *Note for `file://` users*: If your browser blocks `XHR` for `data.AM` on `file://`, simply click **"مقامی data.AM فائل منتخب کریں"** on the loader card once—it will cache the data offline in `IndexedDB` for all future visits.
4. **Optional PDFs**: Place the 8 Lughat PDF files (listed in `the pdfs needed for this app.png`) in the app folder or set a custom PDF folder path under **کتبِ لغت (Lughat Books)**.
5. **Start searching! | تلاش شروع کریں!**

---

## 📊 Data Files & Usage | 📊 ڈیٹا فائلیں اور استعمال

The application uses `data.AM` (and optionally `data.csv` via import) to store dictionary entries.

* **Format | فارمیٹ**:
  * Each record is separated by `\n` (or `--1--` for custom `.AM` files).
  * Text entries use `:-`, `:۔`, `ترجمہ:`, or ` ۔ ` to separate headword from definition.
  * PDF index entries use `<a href='BOOK.pdf#page=N'>WORD</a>`.
* **Supporting Scripts**:
  * `lughat_synonyms.js`: Clean bidirectional synonym groups (`window.LUGHAT_SYNONYMS`).
  * `eng_ur_db.js`: `9,974` English-to-Urdu search query mappings parsed once into an `O(1)` `Map`.
  * `localforage.js`: Offline storage engine.
  * `lang/manifest.json` + `lang/{code}.am`: 26 versioned multilingual packs (`1,713,378` entries) generated by `tools/build_lang_packs.py` from `data_multilingual.db` — lazy-loaded and cached per language in `IndexedDB`.

### Words/Records Count | الفاظ/ریکارڈز کی تعداد

* **Total Entries | کل اندراجات**: **`2,057,038`** (core `343,660` + multilingual packs `1,713,378`)
  * **Arabic & Urdu Text Lughat | عربی و اردو لغات**: **`201,051`**
  * **English–Urdu Dictionary | انگریزی اردو لغت**: **`116,331`**
  * **Classical Lughat PDF Index | کتبِ لغت حوالہ جات**: **`26,278`**
  * **English→Urdu Query Dictionary (`eng_ur_db.js`)**: **`9,974` pairs**
  * **World-Language Packs (`lang/*.am`)**: **`1,713,378`** entries across **26 languages** (on-demand, offline-cached)

### Classical Lughat PDF Index | کتبِ لغت پی ڈی ایف انڈیکس

| PDF Filename | Urdu Title | English Title | Indexed Entries |
|---|---|---|---|
| `QAMOS_UL_WAHEED.pdf` | القاموس الوحید | Al-Qamos ul Waheed | `10,319` |
| `MISBAH_UL_LUGHAT.pdf` | مصباح اللغات | Misbah ul Lughat | `8,617` |
| `AL_MUNJID.pdf` | المنجد | Al-Munjid | `2,853` |
| `QAMOS_UL_JADEED.pdf` | القاموس الجدید | Al-Qamos ul Jadeed | `2,286` |
| `MUFRADAAT_UL_QURAAN_2.pdf` | مفردات القرآن (جلد ۲) | Mufradaat ul Quran Vol 2 | `847` |
| `MUFRADAAT_UL_QURAAN_1.pdf` | مفردات القرآن (جلد ۱) | Mufradaat ul Quran Vol 1 | `798` |
| `FEROZ_UL_LUGHAAT.pdf` | فیروز اللغات | Feroz ul Lughat | `521` |
| `LUGHAAT_UL_QURAN_VOL_1.pdf` | لغات القرآن (جلد ۱) | Lughat ul Quran Vol 1 | `37` |

---

## ⚙️ Search Options & Match Modes Explained | ⚙️ تلاش کے اختیارات اور انداز کی وضاحت

### Search Options (`اختیارات`)

* **اعراب نظرانداز (Ignore Diacritics — `id="ch"`)**: Checked by default. Strips Arabic/Urdu diacritics and normalizes `آ أ إ ٱ`→`ا`, `ؤ`→`و`, `ك`→`ک`, `ى ي ے`→`ی`, `ہ ھ ة ۃ ه`→`ہ`. Matching preserves original diacritics in highlighted cards.
* **مترادف الفاظ (Synonyms — `id="dpsrch"`)**: Checked by default. Expands whole Arabic/Urdu words using `lughat_synonyms.js` and user-added custom synonym groups with word-boundary protection.
* **انگریزی سرچ (English Search — `id="engsrch"`)**: When ON, searches English text directly in `data.AM` (and suggests Urdu equivalents if found in `eng_ur_db.js`). When OFF, translates known English words to Urdu via `eng_ur_db.js` first; unknown English words still search directly instead of being dropped.
* **ترتیب نظرانداز (Ignore Word Order — `id="od"`)**: Matches all space-separated words in any order using linear regex lookaheads.
* **فوری تلاش (Live Instant Search — `id="instantSearch"`)**: Searches automatically 220ms after typing stops.

### Match Modes

| Mode | Urdu Label | Behavior |
|---|---|---|
| `anywhere` | کہیں بھی (Regex / عام) | Matches pattern anywhere in headword or meaning. |
| `headword` | صرف لفظ / عنوان | Matches only the headword (before `:-` / `:۔`). |
| `starts` | لفظ کے شروع سے | Matches entries whose headword starts with the pattern. |
| `exact` | مکمل لفظ (Whole Word) | Matches whole word bounded by punctuation/whitespace. |
| `root` | جذر / مادہ (Root) | Matches words containing the entered letters in sequence (`ک ت ب` → `کَاتِب`, `مَکْتُوب`). |
| `literal` | سادہ متن (Literal) | Escapes all regex special characters for exact substring search. |

---

## 🔤 Search Operators & Keyboard Shortcuts | 🔤 تلاش کے آپریٹرز اور کی بورڈ شارٹ کٹس

### Search Operators | تلاش کے آپریٹرز

| Operator | Function | استعمال | Example |
|---|---|---|---|
| `&` | AND (intersection across clauses) | دونوں الفاظ لازمی موجود ہوں | `کتاب&علم` |
| `/` or `\|` | OR (alternation) | ان میں سے کوئی ایک لفظ | `شمس/قمر` |
| `۔` | Multi-char wildcard (`.*`) | درمیان میں کوئی بھی حروف | `رحم۔ن` |
| `X۔Y` | Quantified wildcard (`.{X,Y}`) | مخصوص تعداد کے حروف | `ع1۔3م` |
| `،` | One or more chars (`.+`) | کم از کم ایک حرف | `عل،م` |
| `؎` | Single char wildcard (`.`) | صرف ایک کوئی بھی حرف | `قل؎` |
| `'` | Optional char (`.?`) | اختیاری حرف | `زکو'ۃ` |
| `٭` | Starts with anchor (`^`) | لفظ کے بالکل شروع سے | `٭الکتاب` |
| `؟` | 0 to 2 chars (`.{0,2}`) | صفر سے دو حروف | `علم؟` |
| `ٓ` | Fuzzy letter spacing | حروف کے درمیان اختیاری فاصلہ | `کتبٓ` |
| `؛` | Optional word suffix | اختیاری لفظ | `الکتاب؛` |
| `a:b` | Character class (`[ab]`) | دو حروف میں سے کوئی ایک | `ک:قلب` |
| `""` | Exact phrase | عین مطابق جملہ | `"علم النحو"` |
| `!` | Force English search | انگریزی تلاش خودکار فعال | `!knowledge` |

### Keyboard Shortcuts | کی بورڈ شارٹ کٹس

* **`/`** or **`Ctrl + K`** (`Cmd + K`): Focus main search input from anywhere.
* **`Enter`**: Execute search immediately.
* **`Esc`**: Close open Detail or Custom Entry modal.

---

## 💾 Offline Caching, Import & Backup | 💾 آف لائن کیش، درآمد اور بیک اپ

* **IndexedDB Cache**: Managed automatically via `localforage` (`Lughata` key). Inspect size, reload `data.AM`, or clear cache in **ترتیبات و ڈیٹا (Settings & Data)**.
* **Local File Import**: Load custom `.AM`, `.txt`, or `.csv` (`Book_Name,Page,Word`) dictionary files directly from disk.
* **JSON Full Backup & Restore**: Export and restore bookmarks, study notes, custom dictionary entries, custom synonym groups, search history, and PDF base path as a single `.json` file.
* **Results Export**: Export any search result set to **CSV** (Excel-ready UTF-8 with BOM), **TXT**, or **Print**.

---

## 📄 Additional Documentation | 📄 اضافی دستاویزات

* **[CLIENT-README.md](file:///C:/phpserver/www/Lughat/CLIENT-README.md)**: Complete, pure-Urdu, non-technical end-user handbook with step-by-step workflows, examples, glossary, checklists, and full FAQ.
* **[FEATURES-REPORT.md](file:///C:/phpserver/www/Lughat/FEATURES-REPORT.md)**: Comprehensive structured feature and module capability report.

---

## 🤝 Contributing | 🤝 اشتراک

Contributions are welcome! | تعاون کا خیرمقدم ہے:
1. Fork the repository | ریپوزٹری فورک کریں
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes | تبدیلیاں کمٹ کریں
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request | پل ریکویسٹ جمع کریں

---

## ©️ License | ©️ لائسنس

This project is open for personal, educational, and scholarly use under the MIT License.

---

<div align="center">
  <strong>Created by: Yasin Ullah – Bannu Software Solutions</strong><br/>
  🌐 Website: <a href="https://www.yasinbss.com">https://www.yasinbss.com</a> · 📱 WhatsApp: 0336-1593533
</div>


---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
