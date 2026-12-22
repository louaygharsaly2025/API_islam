# api_islam

[![pub package](https://img.shields.io/pub/v/api_islam.svg)](https://pub.dev/packages/api_islam)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

A modern, fast, and feature-rich **Dart & Flutter SDK** for **API_ISLAM** — The Ultimate Open-Source Islamic Platform API.

---

## 🌟 Features

- 📚 **Kutub as-Sittah Hadith Encyclopedia**: Full authentic collections (Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami` at-Tirmidhi, Sunan an-Nasa'i, Sunan Ibn Majah) and 40 Hadith Nawawi with 34,100+ Hadiths in Arabic and English, chapters, random Hadith, and $O(1)$ fast lookup.
- 🌍 **97 Quran Translations**: Complete Surah and Ayah translations in 97 world languages with structural Quran metadata (30 Juzs, 14 Sajdah verses).
- 📖 **Holy Quran with 9 Qira'at**: Hafs, Warsh, Qaloon, Doori, Soosi, Shouba, Bazzi, Qumbul, and Hafs Smart with King Fahd Complex official fonts.
- 📚 **Quran Tafsir**: Multi-book authentic Tafsir (Ibn Kathir, Al-Saadi, Al-Baghawi, Al-Qurtubi, Al-Tabari, Al-Muyassar) for full Surahs and single Ayahs.
- 🎙️ **Reciters & Audio**: Complete audio streaming servers, reciters metadata with narration types and high-bitrate MP3 links.
- 🎨 **Tajweed Rules**: Colored Tajweed text segment breakdown by rules (Ghunnah, Ikhfa, Idgham, Qalqalah, etc.).
- 🕌 **Prayer Times & Qibla**: Highly accurate prayer timings calculation (12+ global calculation methods) + exact Kaaba compass direction & distance.
- 📅 **Hijri Calendar**: Accurate Gregorian to Islamic Hijri date converter with Islamic holidays.
- 📿 **Azkar & Duas**: Fortress of the Muslim (Hisn al-Muslim) daily morning/evening supplications.
- 🤲 **40 Rabbana Duas**: Quranic supplications with Arabic text, references, and English translations.
- ✨ **99 Names of Allah**: Asma' Allah Al-Husna with transliterations and meanings.
- 🛡️ **Ruqyah Shariah**: Comprehensive Islamic healing verses and authentic supplications.
- 💰 **Zakat Calculator**: Instant Nisab and Zakat calculation on Cash, Gold, Silver, and Trade goods.
- 📻 **Live Islamic Radios**: High-quality global Quran and Islamic radio streams.
- 🖼️ **Mushaf Page Images**: High-resolution Mushaf page images (1–604) with CDN fallback.
- 🌐 **IslamHouse API Hub Integration**: Direct unified access to **IslamHouse API v3** (130+ languages library), **QuranEnc API v1** (70+ languages reviewed Quran translations), and **HadeethEnc API v1** (60+ languages verified Hadiths with explanations).


---

## 📦 Installation

Add `api_islam` to your `pubspec.yaml`:

```yaml
dependencies:
  api_islam: 1.4.0
```

Then run:

```bash
flutter pub get
# or for Dart projects:
dart pub get
```

---

## 🚀 Quick Start

```dart
import 'package:api_islam/api_islam.dart';

void main() async {
  // Initialize SDK
  final api = ApiIslam(baseUrl: 'https://your-api-islam-instance.com');

  // 1. Get Surah Al-Fatihah in Warsh recitation
  final surah = await api.quran.getSurah(1, qiraah: 'warsh');
  print('Surah: ${surah.info.name}');
  for (final ayah in surah.verses) {
    print('${ayah.verseNumber}: ${ayah.text}');
  }

  // 2. Get Prayer Times by Coordinates (e.g. Tunis / Cairo / Dubai)
  final prayerTimes = await api.prayers.getPrayerTimes(
    latitude: 36.8065,
    longitude: 10.1815,
  );
  print('Fajr: ${prayerTimes.fajr}, Maghrib: ${prayerTimes.maghrib}');
  print('Hijri Date: ${prayerTimes.hijri}');

  // 3. Get Qibla Direction
  final qibla = await api.prayers.getQibla(latitude: 36.8065, longitude: 10.1815);
  print('Qibla: ${qibla.directionDegrees}° (${qibla.compassDirection})');

  // 4. Close client when done
  api.close();
}
```

---

## 💡 Code Examples

### 📖 Quran & Recitations (9 Qira'at)
```dart
// List all 9 available Qira'at
final qiraatList = await api.quran.getQiraat();

// Fetch page 1 in Qaloon
final pageVerses = await api.quran.getPage(1, qiraah: 'qaloon');

// Search Quran verses
final results = await api.quran.search('الرحمن', qiraah: 'hafs');
```

### 🎨 Tajweed Breakdown
```dart
final tajweedRules = await api.tajweed.getRules();
final surahTajweed = await api.tajweed.getSurahTajweed(1);

for (final ayah in surahTajweed) {
  for (final segment in ayah.segments) {
    print('${segment.text} -> Color: ${segment.colorHex} (${segment.ruleId})');
  }
}
```

### 📿 Azkar & 99 Names of Allah
```dart
// Morning Azkar
final morningAzkar = await api.azkar.getByCategory('morning');

// 99 Names of Allah
final names = await api.azkar.getNamesOfAllah();

// 40 Rabbana Duas
final rabbana = await api.azkar.getRabbanaDuas();
```

### 💰 Zakat Calculator
```dart
final zakat = await api.tools.calculateZakat(
  cash: 12000.0,
  goldGrams: 50.0,
  silverGrams: 100.0,
  currency: 'USD',
);

print('Is Eligible: ${zakat.isEligible}');
print('Zakat Due: ${zakat.zakatDue} ${zakat.currency}');
```

### 📚 Kutub as-Sittah Hadith Encyclopedia
```dart
// 1. List available Hadith collections (Bukhari, Muslim, Tirmidhi, etc.)
final books = await api.hadith.getBooks();

// 2. Fast O(1) single Hadith lookup (e.g. Sahih al-Bukhari Hadith #1)
final hadith = await api.hadith.getHadith('bukhari', 1);
print('Arabic: ${hadith.arabic}');
print('English: ${hadith.english}');

// 3. Get a random authentic Hadith
final randomHadith = await api.hadith.getRandomHadith(book: 'muslim');

// 4. Search across Hadiths
final searchResults = await api.hadith.search('prayer', book: 'bukhari', lang: 'en');
```

### 🌍 97 Quran Translations
```dart
// List available languages (English, French, Urdu, Indonesian, etc.)
final languages = await api.quran.getTranslationLanguages();

// Get Surah Al-Fatihah translation in French
final frenchSurah = await api.quran.getTranslationSurah('French', 1);

// Get single Ayah translation in English
final englishAyah = await api.quran.getTranslationAyah('English', 1, 1);
```

### 🌐 IslamHouse API Hub (`api.hub`)
```dart
// Hub metadata & attribution notice
final info = await api.hub.getInfo();

// QuranEnc: reviewed translations & footnotes
final quranEncSurah = await api.hub.getQuranEncSurah('english_saheeh', 1);
final quranEncAyah = await api.hub.getQuranEncAyah('english_saheeh', 2, 255);

// HadeethEnc: verified Hadiths, categories & explanations
final categories = await api.hub.getHadeethEncCategories(language: 'en');
final hadeeth = await api.hub.getHadeethEncHadeeth('1234', language: 'en');

// IslamHouse v3: books, articles, fatwas, audio & video
final books = await api.hub.getIslamHouseItems(
  itemType: 'books',
  slang: 'ar',
  lang: 'en',
  limit: 10,
);
```

---

## 🙏 Scientific Integrity & Sources Attribution (الأمانة العلمية والمصادر)

Out of full respect for **academic and scientific integrity** and open-source licensing, this SDK does **not** claim ownership of the underlying Islamic datasets or upstream APIs. All integrated content belongs strictly to its original authors, scholars, and official platforms:

| Component / Dataset | Original Source | Maintainer / Author |
| :--- | :--- | :--- |
| **IslamHouse API Hub** (`api.hub`) | [IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub](https://github.com/IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub) | **IslamHouse API Team** |
| **IslamHouse Library (130+ languages)** | [islamhouse.com](https://islamhouse.com) (`api3.islamhouse.com/v3`) | **IslamHouse** |
| **QuranEnc Translations (70+ languages)** | [quranenc.com](https://quranenc.com) (`quranenc.com/api/v1`) | **QuranEnc (Encyclopedia of the Noble Quran)** |
| **HadeethEnc Hadiths (60+ languages)** | [hadeethenc.com](https://hadeethenc.com) (`hadeethenc.com/api/v1`) | **HadeethEnc (Encyclopedia of Translated Prophetic Hadiths)** |
| **Kutub as-Sittah Hadith & 97 Quran Translations** | [haseebarshad17/quran-hadith-json](https://github.com/haseebarshad17/quran-hadith-json) | **Haseeb Arshad** (`haseebarshad17`) |
| **Holy Quran Text & 9 Qira'at Fonts** | [qurancomplex.gov.sa](https://qurancomplex.gov.sa/) | **King Fahd Glorious Quran Printing Complex (KFGQPC)** |
| **Al-Shazly Warsh Mushaf Dataset (v2.0.0)** | Al-Shazly Warsh (Algeria Edition) | **Al-Shazly Warsh Mushaf Dataset** authors |
| **Additional Quran Translations** | [tanzil.net](http://tanzil.net) | **Tanzil Project** |

> **Content Integrity Terms (IslamHouse API Hub):**
> - Applications consuming content from IslamHouse, QuranEnc, or HadeethEnc must display original texts **unchanged** with clear **source attribution**.
> - Do **not** present AI-generated summaries, translations, or explanations as the official source text.
> - See the full attribution registry in [`docs/SOURCES_AND_ATTRIBUTIONS.md`](https://github.com/louaygharsaly2025/API_islam/blob/main/docs/SOURCES_AND_ATTRIBUTIONS.md).


---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
