import { ApiIslamConfig, ApiException } from '../config';

/**
 * Service for Al-Shazly Warsh Mushaf Dataset (v2.0.0) endpoints:
 * 606 pages (0-605), ayah masks, SVG/pixel polygons, thumun markers, and surah-ayah mapping.
 */
export class WarshMushafService {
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

  private async request<T = any>(path: string, params?: Record<string, string | number | boolean>): Promise<T> {
    const url = new URL(`${this.baseUrl}${path}`);
    if (params) {
      for (const [k, v] of Object.entries(params)) {
        url.searchParams.set(k, String(v));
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
          `Warsh Mushaf API failed [${res.status}]: ${errorText}`,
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

  /** Get Al-Shazly Warsh Mushaf dataset metadata, stats, and attribution. */
  async getInfo(): Promise<any> {
    return this.request('/api/v1/warsh-mushaf/info');
  }

  /** List Warsh Mushaf pages summary with pagination (offset 0-605, limit 1-100). */
  async getPages(offset = 0, limit = 20): Promise<any> {
    return this.request('/api/v1/warsh-mushaf/pages', { offset, limit });
  }

  /** Get full layout, headers, basmalas, thumun markers, and ayah masks for a page (0-605). */
  async getPage(pageNumber: number): Promise<any> {
    return this.request(`/api/v1/warsh-mushaf/page/${pageNumber}`);
  }

  /** Get only ayah masks and SVG/pixel coordinates for a page (0-605). */
  async getPageAyahs(pageNumber: number): Promise<any> {
    return this.request(`/api/v1/warsh-mushaf/page/${pageNumber}/ayahs`);
  }

  /** List all 114 Surahs with page ranges in Al-Shazly Warsh Mushaf. */
  async getSurahs(): Promise<any> {
    return this.request('/api/v1/warsh-mushaf/surahs');
  }

  /** Get Warsh Mushaf mapping and ayah masks for a Surah (1-114). */
  async getSurah(surahNumber: number, includeAyahs = true): Promise<any> {
    return this.request(`/api/v1/warsh-mushaf/surah/${surahNumber}`, {
      include_ayahs: includeAyahs,
    });
  }

  /** Get exact Warsh Mushaf page, polygon, SVG path, and marker for a specific Ayah. */
  async getAyah(surahNumber: number, ayahNumber: number): Promise<any> {
    return this.request(`/api/v1/warsh-mushaf/ayah/${surahNumber}/${ayahNumber}`);
  }

  /** List detected Thumun markers across the Mushaf or for a specific pageNumber. */
  async getThumun(pageNumber?: number): Promise<any> {
    return this.request(
      '/api/v1/warsh-mushaf/thumun',
      pageNumber !== undefined ? { page_number: pageNumber } : undefined,
    );
  }
}
