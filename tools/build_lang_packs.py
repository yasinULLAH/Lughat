#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Maktabatullah Lughat — Multilingual Pack Builder
=================================================
Converts data_multilingual.db (SQLite) into optimized, lazy-loaded
per-language dictionary packs for the offline PWA.

Sources in the DB:
  - entries.category = 'rev'    : X -> [EN]/[UR]/[AR]  (25 languages)
  - entries.category = 'en_all' : English -> tagged translations (union of MUSE pairs)
  - entries.category = 'ur_rev' : Urdu -> [EN] (reverse of the EN-UR dictionary)
  - data_am_lughat_translated.csv : curated AI translations of Arabic headwords into 12 languages

Output:
  lang/{code}.am      - plain UTF-8 .AM pack (headword :- [TAG] meaning | ...)
  lang/manifest.json  - versioned metadata (counts, sizes, names, voice codes)

Quality pipeline (per entry):
  1. junk-headword filter (symbols, no letters, too short for non-CJK)
  2. echo-drop (definition only repeats the headword)
  3. whitespace normalization
  4. case-insensitive deduplication with body merging
  5. deterministic sort (code-point order)
"""

import csv
import hashlib
import json
import os
import re
import sqlite3
import sys
import time

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "data_multilingual.db")
CSV_PATH = os.path.join(ROOT, "data_am_lughat_translated.csv")
OUT_DIR = os.path.join(ROOT, "lang")

# ----------------------------------------------------------------------------
# Language metadata (code -> native name, Urdu name, BCP-47 voice)
# ----------------------------------------------------------------------------
LANGS = {
    "ur": {"native": "اردو → انگریزی", "ur": "اردو ← انگریزی", "en": "Urdu → English", "voice": "ur-PK"},
    "ar": {"native": "العربية", "ur": "عربی", "en": "Arabic", "voice": "ar-SA"},
    "fr": {"native": "Français", "ur": "فرانسیسی", "en": "French", "voice": "fr-FR"},
    "es": {"native": "Español", "ur": "ہسپانوی", "en": "Spanish", "voice": "es-ES"},
    "de": {"native": "Deutsch", "ur": "جرمن", "en": "German", "voice": "de-DE"},
    "ru": {"native": "Русский", "ur": "روسی", "en": "Russian", "voice": "ru-RU"},
    "zh": {"native": "中文", "ur": "چینی", "en": "Chinese", "voice": "zh-CN"},
    "ja": {"native": "日本語", "ur": "جاپانی", "en": "Japanese", "voice": "ja-JP"},
    "ko": {"native": "한국어", "ur": "کوریائی", "en": "Korean", "voice": "ko-KR"},
    "pt": {"native": "Português", "ur": "پرتگالی", "en": "Portuguese", "voice": "pt-PT"},
    "it": {"native": "Italiano", "ur": "اطالوی", "en": "Italian", "voice": "it-IT"},
    "id": {"native": "Bahasa Indonesia", "ur": "انڈونیشیائی", "en": "Indonesian", "voice": "id-ID"},
    "bn": {"native": "বাংলা", "ur": "بنگالی", "en": "Bengali", "voice": "bn-BD"},
    "nl": {"native": "Nederlands", "ur": "ڈچ", "en": "Dutch", "voice": "nl-NL"},
    "pl": {"native": "Polski", "ur": "پولش", "en": "Polish", "voice": "pl-PL"},
    "vi": {"native": "Tiếng Việt", "ur": "ویتنامی", "en": "Vietnamese", "voice": "vi-VN"},
    "th": {"native": "ไทย", "ur": "تھائی", "en": "Thai", "voice": "th-TH"},
    "el": {"native": "Ελληνικά", "ur": "یونانی", "en": "Greek", "voice": "el-GR"},
    "he": {"native": "עברית", "ur": "عبرانی", "en": "Hebrew", "voice": "he-IL"},
    "sv": {"native": "Svenska", "ur": "سویڈش", "en": "Swedish", "voice": "sv-SE"},
    "uk": {"native": "Українська", "ur": "یوکرینی", "en": "Ukrainian", "voice": "uk-UA"},
    "ro": {"native": "Română", "ur": "رومانیائی", "en": "Romanian", "voice": "ro-RO"},
    "ms": {"native": "Bahasa Melayu", "ur": "ملیائی", "en": "Malay", "voice": "ms-MY"},
    "tr": {"native": "Türkçe", "ur": "ترک", "en": "Turkish", "voice": "tr-TR"},
    "fa": {"native": "فارسی", "ur": "فارسی", "en": "Persian", "voice": "fa-IR"},
    "hi": {"native": "हिन्दी", "ur": "ہندی", "en": "Hindi", "voice": "hi-IN"},
}

# Languages covered by the curated AI-translated CSV
CSV_LANGS = ["es", "fr", "de", "zh", "hi", "pt", "ru", "ja", "ko", "it", "tr", "nl"]

HARD_JUNK = set('#$%^~|<>\\={}[]@&*`"\t\r\n')
TAG_SPLIT_RE = re.compile(r"\s*\|\s*")
TAG_RE = re.compile(r"^\[([A-Z]{2})\]\s*(.*)$")
REPEAT_RUN_RE = re.compile(r"^(.)\1{2,}$")


def cjkish(s):
    for c in s:
        o = ord(c)
        if 0x4E00 <= o <= 0x9FFF or 0x3040 <= o <= 0x30FF or 0xAC00 <= o <= 0xD7AF or 0x0E00 <= o <= 0x0E7F:
            return True
    return False


def clean_word(s):
    s = s.strip()
    s = re.sub(r"^[\s,;:۔]+|[\s,;:۔]+$", "", s)
    return re.sub(r"\s+", " ", s)


def is_junk_headword(s, pack_code=""):
    if not s:
        return True
    if any(c in HARD_JUNK for c in s):
        return True
    if not any(c.isalpha() for c in s):
        return True  # pure digits / punctuation
    if REPEAT_RUN_RE.match(s.lower()):
        return True  # aaa, zzz, ...
    if not cjkish(s) and len(s) < 2:
        return True
    # Latin-script packs: drop very short ASCII strings (fastText noise like "ab", "xy");
    # short tokens are legit only in non-Latin scripts (CJK/Thai/Hebrew/Arabic words).
    latin_pack = pack_code not in ("zh", "ja", "ko", "th", "he", "ar", "fa", "hi", "bn", "ur")
    if latin_pack and s.isascii() and len(s) < 3 and "'" not in s and "-" not in s:
        return True
    return False


def clean_definition(headword, s):
    """Normalize, strip per-tag echoes (value identical to headword), drop junk
    single-letter ASCII values, rebuild."""
    s = re.sub(r"\s+", " ", s).strip()
    parts = []
    for part in TAG_SPLIT_RE.split(s):
        part = part.strip()
        if not part:
            continue
        m = TAG_RE.match(part)
        if not m:
            continue
        val = m.group(2).strip()
        if not val:
            continue
        if val.lower() == headword.lower():
            continue  # echo tag ([XX] same word) adds nothing
        if len(val) == 1 and val.isascii() and val.isalpha():
            continue  # stray single-letter values like "[TR] h"
        parts.append("[{}] {}".format(m.group(1), val))
    return " | ".join(parts)


def parse_versioned_version():
    """Reuse version.json's version so PWA cache and pack versions move together."""
    try:
        with open(os.path.join(ROOT, "version.json"), encoding="utf-8") as f:
            return int(json.load(f)["version"])
    except Exception:
        return int(time.time())


def main():
    if not os.path.exists(DB_PATH):
        print("ERROR: data_multilingual.db not found next to this script's project root.")
        sys.exit(1)

    version = parse_versioned_version()
    built_at = time.strftime("%Y-%m-%d %H:%M:%S")
    os.makedirs(OUT_DIR, exist_ok=True)

    # ------------------------------------------------------------------ load DB
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    print("Loading 'rev' entries (25 languages) ...")
    rev = {}  # lang -> {headword: body}
    for lang, hw, df in cur.execute(
        "SELECT source_lang, headword, definition FROM entries WHERE category='rev'"
    ):
        bucket = rev.setdefault(lang, {})
        bucket[hw] = bucket.get(hw, None)  # keep first; merged later
        bucket[hw] = df if bucket.get(hw) is None else bucket[hw] + " | " + df

    print("Loading 'en_all' entries (English -> all languages) ...")
    en_all = []  # (english, [(lang, translation), ...])
    for hw, df in cur.execute("SELECT headword, definition FROM entries WHERE category='en_all'"):
        pairs = []
        for part in TAG_SPLIT_RE.split(df):
            m = TAG_RE.match(part.strip())
            if m:
                pairs.append((m.group(1).lower(), m.group(2).strip()))
        if pairs:
            en_all.append((hw, pairs))

    print("Loading 'ur_rev' entries (Urdu -> English) ...")
    ur_rev = {}
    for hw, df in cur.execute("SELECT headword, definition FROM entries WHERE category='ur_rev'"):
        ur_rev[hw] = df if hw not in ur_rev else ur_rev[hw] + " | " + df
    con.close()

    # -------------------------------------------------- load curated AI CSV
    csv_by_lang = {}  # lang -> list of (arabic_headword, urdu_meaning, translation)
    if os.path.exists(CSV_PATH):
        colmap = {
            "Spanish": "es", "French": "fr", "German": "de", "Chinese (Simplified)": "zh",
            "Hindi": "hi", "Portuguese": "pt", "Russian": "ru", "Japanese": "ja",
            "Korean": "ko", "Italian": "it", "Turkish": "tr", "Dutch": "nl",
        }
        with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
            rdr = csv.reader(f)
            header = next(rdr)
            idx = {name: i for i, name in enumerate(header)}
            for row in rdr:
                if len(row) < 4:
                    continue
                hw = clean_word(row[idx["Headword"]])
                meaning = clean_word(row[idx["Meaning"]])
                if not hw or is_junk_headword(hw):
                    continue
                for col, code in colmap.items():
                    i = idx.get(col)
                    if i is None or i >= len(row):
                        continue
                    val = clean_word(row[i])
                    if val:
                        csv_by_lang.setdefault(code, []).append((hw, meaning, val))
        print("Curated CSV translations loaded for {} languages.".format(len(csv_by_lang)))

    # ------------------------------------------------------------------ packs
    # pack entries: headword -> merged body, plus direction stats
    packs = {}
    stats = {}  # code -> {"rev": n, "fwd": n, "csv": n, "junk": n}

    def add_entry(pack_code, headword, body, direction):
        hw = clean_word(headword)
        st = stats.setdefault(pack_code, {"rev": 0, "fwd": 0, "csv": 0, "dropped": 0})
        if not hw or is_junk_headword(hw, pack_code):
            st["dropped"] += 1
            return False
        body = clean_definition(hw, body)
        if not body:
            st["dropped"] += 1
            return False
        bucket = packs.setdefault(pack_code, {})
        old = bucket.get(hw)
        if old is None:
            bucket[hw] = body
        elif body not in old:
            bucket[hw] = old + " | " + body
        else:
            return False
        st[direction] += 1
        return True

    # 1) rev: X -> EN/UR/AR
    for lang, bucket in rev.items():
        for hw, df in bucket.items():
            add_entry(lang, hw, df, "rev")

    # 2) en_all -> per-language EN -> X
    for english, pairs in en_all:
        for lang, val in pairs:
            if lang in LANGS:
                add_entry(lang, english, "[{}] {}".format(lang.upper(), val), "fwd")

    # 3) ur_rev: Urdu -> English (ur pack)
    for hw, df in ur_rev.items():
        add_entry("ur", hw, df, "rev")

    # 4) curated CSV: Arabic -> X (+ Urdu meaning preserved)
    for lang, rows in csv_by_lang.items():
        for hw, meaning, val in rows:
            body = ("[UR] {} | ".format(meaning) if meaning else "") + "[{}] {}".format(lang.upper(), val)
            add_entry(lang, hw, body, "csv")

    # ------------------------------------------------------------------ write
    manifest = {
        "version": version,
        "built_at": built_at,
        "generator": "tools/build_lang_packs.py",
        "source": "data_multilingual.db + data_am_lughat_translated.csv",
        "format": "am-lines",
        "packs": [],
    }

    total_entries = 0
    total_bytes = 0
    for code in sorted(packs):
        entries = packs[code]
        lines = []
        for hw in sorted(entries):
            lines.append(hw + " :- " + entries[hw])
        blob = "\n".join(lines) + "\n"
        data = blob.encode("utf-8")
        out_path = os.path.join(OUT_DIR, code + ".am")
        with open(out_path, "wb") as f:
            f.write(data)
        meta = LANGS.get(code, {"native": code, "ur": code, "en": code, "voice": "en-US"})
        st = stats.get(code, {})
        manifest["packs"].append({
            "code": code,
            "native": meta["native"],
            "ur": meta["ur"],
            "en": meta["en"],
            "voice": meta["voice"],
            "count": len(entries),
            "bytes": len(data),
            "sha1": hashlib.sha1(data).hexdigest()[:12],
            "file": "lang/" + code + ".am",
            "directions": st,
        })
        total_entries += len(entries)
        total_bytes += len(data)
        print("  pack {:<3} {:>9,} entries  {:>8.1f} MB".format(code, len(entries), len(data) / 1048576))

    with open(os.path.join(OUT_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print("-" * 60)
    print("Packs: {} | Entries: {:,} | Total: {:.1f} MB".format(
        len(packs), total_entries, total_bytes / 1048576))
    print("Manifest ->", os.path.join(OUT_DIR, "manifest.json"))


if __name__ == "__main__":
    main()
