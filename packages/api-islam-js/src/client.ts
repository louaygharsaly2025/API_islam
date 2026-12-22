import { ApiIslamConfig } from './config';
import { QuranService } from './services/quran';
import { HadithService } from './services/hadith';
import { TajweedService } from './services/tajweed';
import { PrayersService } from './services/prayers';
import { AzkarService } from './services/azkar';
import { MediaService } from './services/media';
import { ToolsService } from './services/tools';
import { TafsirService } from './services/tafsir';
import { WarshMushafService } from './services/warshMushaf';
import { IslamicHubService } from './services/islamicHub';

/**
 * The Main API_ISLAM Client.
 */
export class ApiIslam {
  readonly config: ApiIslamConfig;
  readonly quran: QuranService;
  readonly hadith: HadithService;
  readonly tajweed: TajweedService;
  readonly prayers: PrayersService;
  readonly azkar: AzkarService;
  readonly media: MediaService;
  readonly tools: ToolsService;
  readonly tafsir: TafsirService;
  readonly warshMushaf: WarshMushafService;
  readonly hub: IslamicHubService;

  constructor(config: ApiIslamConfig = {}) {
    this.config = {
      baseUrl: config.baseUrl || 'http://localhost:8000',
      timeoutMs: config.timeoutMs || 15000,
      headers: config.headers || {},
    };

    this.quran = new QuranService(this.config);
    this.hadith = new HadithService(this.config);
    this.tajweed = new TajweedService(this.config);
    this.prayers = new PrayersService(this.config);
    this.azkar = new AzkarService(this.config);
    this.media = new MediaService(this.config);
    this.tools = new ToolsService(this.config);
    this.tafsir = new TafsirService(this.config);
    this.warshMushaf = new WarshMushafService(this.config);
    this.hub = new IslamicHubService(this.config);
  }
}

