import { ApiIslamConfig, ApiException } from '../config';

/**
 * Service for the integrated IslamHouse API Hub endpoints:
 * - **IslamHouse API v3** (https://islamhouse.com) — 130+ languages library
 * - **QuranEnc API v1** (https://quranenc.com) — 70+ languages Quran translations
 * - **HadeethEnc API v1** (https://hadeethenc.com) — 60+ languages verified Hadiths
 *
 * Attribution:
 * https://github.com/IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub
 */
export class IslamicHubService {
  private baseUrl: string;
  private timeoutMs: number;
  private headers: Record<string, string>;

  constructor(config: ApiIslamConfig = {}) {
    this.baseUrl = (config.baseUrl || 'http://localhost:8000').replace(/\/+$/, '');
    this.timeoutMs = config.timeoutMs || 15000;
    this.headers = {
      Accept: 'application/json',
      'Content-Type': 'application/json',
      ...config.headers,
    };
  }

  private async request<T = any>(
    path: string,
    params?: Record<string, string | number | boolean | undefined>,
  ): Promise<T> {
    const url = new URL(`${this.baseUrl}${path}`);
    if (params) {
      for (const [k, v] of Object.entries(params)) {
        if (v !== undefined) {
          url.searchParams.set(k, String(v));
        }
      }
    }

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), this.timeoutMs);

    try {
      const res = await fetch(url.toString(), {
        headers: this.headers,
        signal: controller.signal,
      });

      if (!res.ok) {
        const errorText = await res.text().catch(() => '');
        throw new ApiException(
          `IslamHouse Hub API failed [${res.status}]: ${errorText}`,
          res.status,
          errorText,
        );
      }

      return (await res.json()) as T;
    } catch (e: any) {
      if (e instanceof ApiException) throw e;
      throw new ApiException(e?.message || 'Network error occurred', undefined, e);
    } finally {
      clearTimeout(timer);
    }
  }

  /** Get hub metadata, integrated platforms, and academic attribution terms. */
  async getInfo(): Promise<any> {
    return this.request('/api/v1/hub/info');
  }

  // ---------------------------------------------------------------------------
  // QuranEnc API v1
  // ---------------------------------------------------------------------------

  /** List available QuranEnc translations (optionally filtered by ISO language code). */
  async getQuranEncTranslations(language?: string, localization = 'en'): Promise<any> {
    return this.request('/api/v1/hub/quranenc/translations', {
      language,
      localization,
    });
  }

  /** Get a full Surah translation from QuranEnc. */
  async getQuranEncSurah(translationKey: string, surahNumber: number): Promise<any> {
    return this.request(`/api/v1/hub/quranenc/surah/${translationKey}/${surahNumber}`);
  }

  /** Get a single Ayah translation and footnotes from QuranEnc. */
  async getQuranEncAyah(
    translationKey: string,
    surahNumber: number,
    ayahNumber: number,
  ): Promise<any> {
    return this.request(
      `/api/v1/hub/quranenc/ayah/${translationKey}/${surahNumber}/${ayahNumber}`,
    );
  }

  // ---------------------------------------------------------------------------
  // HadeethEnc API v1
  // ---------------------------------------------------------------------------

  /** List all supported HadeethEnc languages. */
  async getHadeethEncLanguages(): Promise<any> {
    return this.request('/api/v1/hub/hadeethenc/languages');
  }

  /** List all HadeethEnc categories for a language. */
  async getHadeethEncCategories(language = 'ar'): Promise<any> {
    return this.request('/api/v1/hub/hadeethenc/categories', { language });
  }

  /** List root HadeethEnc categories for a language. */
  async getHadeethEncRootCategories(language = 'ar'): Promise<any> {
    return this.request('/api/v1/hub/hadeethenc/categories/roots', { language });
  }

  /** List Hadiths inside a HadeethEnc category with pagination. */
  async getHadeethEncHadeeths(options: {
    categoryId: string;
    language?: string;
    page?: number;
    perPage?: number;
  }): Promise<any> {
    return this.request('/api/v1/hub/hadeethenc/hadeeths', {
      category_id: options.categoryId,
      language: options.language ?? 'ar',
      page: options.page ?? 1,
      per_page: options.perPage ?? 20,
    });
  }

  /** Get a single verified Hadith with explanation and grading from HadeethEnc. */
  async getHadeethEncHadeeth(hadeethId: string, language = 'ar'): Promise<any> {
    return this.request(`/api/v1/hub/hadeethenc/hadeeth/${hadeethId}`, { language });
  }

  // ---------------------------------------------------------------------------
  // IslamHouse API v3
  // ---------------------------------------------------------------------------

  /** List multilingual Islamic library items from IslamHouse API v3. */
  async getIslamHouseItems(options?: {
    itemType?: string;
    slang?: string;
    lang?: string;
    page?: number;
    limit?: number;
  }): Promise<any> {
    return this.request('/api/v1/hub/islamhouse/items', {
      item_type: options?.itemType ?? 'showall',
      slang: options?.slang ?? 'ar',
      lang: options?.lang ?? 'ar',
      page: options?.page ?? 1,
      limit: options?.limit ?? 20,
    });
  }

  /** Get full details and attachments for a single IslamHouse item. */
  async getIslamHouseItem(itemId: number, lang = 'ar'): Promise<any> {
    return this.request(`/api/v1/hub/islamhouse/item/${itemId}`, { lang });
  }

  /** Get IslamHouse category tree for a language. */
  async getIslamHouseCategories(lang = 'ar'): Promise<any> {
    return this.request('/api/v1/hub/islamhouse/categories', { lang });
  }
}
