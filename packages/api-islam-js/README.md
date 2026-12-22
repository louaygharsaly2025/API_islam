# api-islam

[![npm version](https://img.shields.io/npm/v/api-islam.svg)](https://www.npmjs.com/package/api-islam)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

Official, fully-typed **TypeScript & JavaScript SDK** for **API_ISLAM** — The Ultimate Open-Source Islamic Platform API.

Works seamlessly in **Node.js, Browser, Next.js, React, Vue, Svelte, Angular, React Native, and Electron**.

---

## 🌟 Features

- 📚 **Kutub as-Sittah Hadith Encyclopedia**: Full authentic collections (Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami` at-Tirmidhi, Sunan an-Nasa'i, Sunan Ibn Majah) and 40 Hadith Nawawi with 34,100+ Hadiths in Arabic and English, chapters, random Hadith, and $O(1)$ fast lookup.
- 🌍 **97 Quran Translations**: Complete Surah and Ayah translations in 97 world languages with structural Quran metadata (30 Juzs, 14 Sajdah verses).
- 📖 **Holy Quran with 9 Qira'at**: Hafs, Warsh, Qaloon, Doori, Soosi, Shouba, Bazzi, Qumbul, Hafs Smart.
- 📚 **Quran Tafsir**: Multi-book authentic Tafsir (Ibn Kathir, Al-Saadi, Al-Baghawi, Al-Qurtubi, Al-Tabari, Al-Muyassar) for full Surahs and single Ayahs.
- 🎙️ **Reciters & Audio**: Complete audio streaming servers, reciters metadata with narration types and high-bitrate MP3 links.
- 🎨 **Tajweed Colored Rules**: Rules categorization and segment breakdown for recitation.
- 🕌 **Prayer Times & Qibla**: Highly accurate timings calculation and Kaaba compass bearing & distance.
- 📅 **Hijri Calendar**: Accurate Gregorian to Islamic Hijri conversion.
- 📿 **Azkar & Duas**: Daily fortress of the Muslim (Hisn al-Muslim) supplications.
- 🤲 **40 Rabbana Duas**: Quranic supplications with English meanings and references.
- ✨ **99 Names of Allah**: Asma' Allah Al-Husna with transliterations and meanings.
- 🛡️ **Ruqyah Shariah**: Comprehensive Islamic healing verses and supplications.
- 💰 **Zakat Calculator**: Instant Nisab and Zakat calculation on Cash, Gold, Silver, and Trade goods.
- 📻 **Live Islamic Radios**: Global Quran and Islamic radio streams.
- 🖼️ **Mushaf Page Images**: High-resolution Mushaf page images (1–604) with CDN fallback.
- 🌐 **IslamHouse API Hub Integration**: Direct unified access to **IslamHouse API v3** (130+ languages library), **QuranEnc API v1** (70+ languages reviewed Quran translations), and **HadeethEnc API v1** (60+ languages verified Hadiths with explanations).


---

## 📦 Installation

```bash
npm install api-islam
# or
yarn add api-islam
# or
pnpm add api-islam
# or
bun add api-islam
```

---

## 🚀 Quick Start

```typescript
import { ApiIslam } from 'api-islam';

const api = new ApiIslam({
  baseUrl: 'https://your-api-islam-instance.com', // or 'http://localhost:8000'
});

async function run() {
  // 1. Get Surah Al-Fatihah with Warsh recitation
  const surah = await api.quran.getSurah(1, 'warsh');
  console.log(`Surah: ${surah.info.name} (${surah.qiraah})`);
  surah.verses.forEach(v => console.log(`[${v.verse_number}] ${v.text}`));

  // 2. Get Prayer Times for Tunis (36.8065, 10.1815)
  const times = await api.prayers.getPrayerTimes({
    latitude: 36.8065,
    longitude: 10.1815,
  });
  console.log(`Fajr: ${times.timings.Fajr}, Maghrib: ${times.timings.Maghrib}`);

  // 3. Get Qibla Direction
  const qibla = await api.prayers.getQibla(36.8065, 10.1815);
  console.log(`Qibla: ${qibla.direction}° (${qibla.compass_direction})`);

  // 4. Calculate Zakat for $10,000 Cash
  const zakat = await api.tools.calculateZakat({ cash: 10000 });
  console.log(`Zakat Due: ${zakat.zakat_due} ${zakat.currency}`);
}

run();
```

---

## 💡 Code Examples

### 🎨 Tajweed Colored Breakdown
```typescript
const rules = await api.tajweed.getRules();
const surahTajweed = await api.tajweed.getSurahTajweed(1);

surahTajweed.forEach(ayah => {
  ayah.segments.forEach(seg => {
    console.log(`${seg.text} -> Color: ${seg.color} (${seg.rule})`);
  });
});
```

### 📿 Morning & Evening Azkar
```typescript
const morningAzkar = await api.azkar.getByCategory('morning');
const namesOfAllah = await api.azkar.getNamesOfAllah();
const rabbanaDuas = await api.azkar.getRabbanaDuas();
```

### 📻 Islamic Radios & Mushaf Pages
```typescript
// Live Radios
const radios = await api.media.getRadios();

// Mushaf Page Direct Image URL
const imageUrl = api.media.getMushafPageImageUrl(1);
```

### 📚 Kutub as-Sittah Hadith Encyclopedia
```typescript
// 1. List Hadith books
const books = await api.hadith.getBooks();

// 2. Fast O(1) Hadith lookup (e.g. Sahih al-Bukhari Hadith #1)
const hadith = await api.hadith.getHadith('bukhari', 1);
console.log(`Hadith: ${hadith.arabic}`);
console.log(`Translation: ${hadith.english}`);

// 3. Random Hadith
const randomHadith = await api.hadith.getRandomHadith({ book: 'muslim' });

// 4. Search Hadiths
const searchResults = await api.hadith.search('prayer', { book: 'bukhari', lang: 'en' });
```

### 🌍 97 Quran Translations
```typescript
// List available languages
const languages = await api.quran.getTranslationLanguages();

// Get Surah translation
const frenchSurah = await api.quran.getTranslationSurah('French', 1);

// Get single Ayah translation
const englishAyah = await api.quran.getTranslationAyah('English', 1, 1);
```

### 🌐 IslamHouse API Hub (`api.hub`)
```typescript
// Hub metadata & attribution notice
const info = await api.hub.getInfo();

// QuranEnc: reviewed translations & footnotes
const quranEncSurah = await api.hub.getQuranEncSurah('english_saheeh', 1);
const quranEncAyah = await api.hub.getQuranEncAyah('english_saheeh', 2, 255);

// HadeethEnc: verified Hadiths, categories & explanations
const categories = await api.hub.getHadeethEncCategories('en');
const hadeeth = await api.hub.getHadeethEncHadeeth('1234', 'en');

// IslamHouse v3: books, articles, fatwas, audio & video
const books = await api.hub.getIslamHouseItems({
  itemType: 'books',
  slang: 'ar',
  lang: 'en',
  limit: 10,
});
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

MIT License © 2026 Louay Gharsalli
