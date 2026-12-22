# Changelog

All notable changes to this project will be documented in this file.

## 1.4.0

- Added `IslamicHubService` (`api.hub`) integrating **IslamHouse API Hub** (`IslamHouse API v3` · `QuranEnc API v1` · `HadeethEnc API v1`):
  - Hub metadata & attribution: `getInfo()`.
  - QuranEnc: `getQuranEncTranslations()`, `getQuranEncSurah()`, `getQuranEncAyah()`.
  - HadeethEnc: `getHadeethEncLanguages()`, `getHadeethEncCategories()`, `getHadeethEncRootCategories()`, `getHadeethEncHadeeths()`, `getHadeethEncHadeeth()`.
  - IslamHouse v3: `getIslamHouseItems()`, `getIslamHouseItem()`, `getIslamHouseCategories()`.
- Updated `README.md` with full **Scientific Integrity & Sources Attribution** table and content integrity terms for IslamHouse, QuranEnc, HadeethEnc, KFGQPC, Haseeb Arshad, Al-Shazly Warsh Mushaf Dataset, and Tanzil Project.

## 1.3.0

- Added `WarshMushafService` (`api.warshMushaf`) for **Al-Shazly Warsh Mushaf Dataset (v2.0.0)**:
  - `getInfo()`, `getPages(offset, limit)`, `getPage(pageNumber)`, `getPageAyahs(pageNumber)` (606 pages: 0–605).
  - `getSurahs()`, `getSurah(surahNumber, includeAyahs)`, `getAyah(surahNumber, ayahNumber)`, `getThumun(pageNumber)`.
  - Preserves full academic attribution to Al-Shazly Warsh Mushaf Dataset — v2.0.0 Release.

## 1.2.1

- Updated documentation and README with Tafsir and Reciters audio streaming examples.
- Synchronized latest model definitions and dependencies.

## 1.2.0

- Added `TafsirService` (`api.tafsir`):
  - Full Quran Tafsir & Exegesis support with methods: `getBooks()`, `getSurahTafsir(tafsirId, surahNumber)`, `getAyahTafsir(tafsirId, surahNumber, ayahNumber)`.
- Added `getReciters()` and `getJuz()` to `QuranService` (`api.quran`):
  - Top Quran reciters streaming links (Al-Afasy, Al-Husary, Abdul Basit, Minshawi, Hudhaify, Yassin Al-Jazairi).
  - Direct 30 Juz retrieval.
- Fixed field mapping and null safety in `Ayah.fromJson` and `SurahInfo.fromJson`:
  - Added support for KFGQPC standardized keys (`aya_text`, `aya_no`, `sora`, `jozz`, `name_ar`, `start_page`, `end_page`).
- Fixed Qiraat endpoint resolution:
  - Supports both `/api/v1/quran/editions` and `/api/v1/quran/qiraat`.

- Enhanced API documentation comments across all public models and client methods for 100% pub.dev score.
- Fixed dangling library doc comments.
- Updated README.md installation instructions and added detailed code examples for Kutub as-Sittah Hadith and 97 Quran Translations.

## 1.1.0


- Added `HadithService` (`api.hadith`):
  - Full support for Kutub as-Sittah (Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami` at-Tirmidhi, Sunan an-Nasa'i, Sunan Ibn Majah) and 40 Hadith Nawawi (34,100+ Hadiths in Arabic and English).
  - Methods: `getBooks()`, `getBook(id)`, `getChapters(bookId)`, `getChapter(bookId, no)`, `getHadith(bookId, no)` ($O(1)$ fast lookup), `getRandomHadith()`, `search()`.
- Added Multilingual Quran Translations to `QuranService` (`api.quran`):
  - 97 language editions with full Surah and Ayah translations.
  - Structural metadata via `getMetadata()` (Surahs, 30 Juzs, 14 Sajdah verses).
  - Methods: `getMetadata()`, `getTranslationLanguages()`, `getTranslationSurah(lang, id)`, `getTranslationAyah(lang, surahId, ayahId)`.

## 1.0.1


- Updated official GitHub repository URLs to `louaygharsaly2025/API_islam`.

## 1.0.0

- Initial release of `api_islam` SDK for Dart and Flutter.
- Quran Service:
  - 114 Surahs metadata and verses.
  - 9 authentic Qira'at (Hafs, Warsh, Qaloon, Doori, Soosi, Shouba, Bazzi, Qumbul, Hafs Smart).
  - Ayah search across all Qira'at.
  - Page-by-page rendering support with Mushaf page images and King Fahd Complex fonts.
- Tajweed Rules Service:
  - Colored Tajweed rules categorization (Ghunnah, Ikhfa, Idgham, Qalqalah, Madd, Iqlab, etc.).
  - Surah and Ayah level Tajweed breakdown.
- Prayers & Hijri Service:
  - Accurate prayer times calculation (Fajr, Sunrise, Dhuhr, Asr, Maghrib, Isha, Imsak, Midnight).
  - Supports 12+ international calculation methods (MWL, ISNA, Egypt, Makkah, Karachi, Tehran, etc.).
  - Automatic Qibla direction calculation (bearing, compass direction, distance to Kaaba in km).
  - Hijri calendar conversion and monthly prayer schedules.
- Azkar & Duas:
  - Morning, Evening, Sleep, Post-prayer, and daily fortress of the Muslim supplications.
  - 40 Rabbana Duas from the Holy Quran with translations.
  - Comprehensive Ruqyah Shariah verses and supplications.
- 99 Names of Allah (Asma' Allah Al-Husna) with Arabic text, transliteration, and English meanings.
- Islamic Tools:
  - Zakat Calculator (Cash, Gold, Silver, Trade goods).
  - Live Islamic Radios streaming from around the world.
