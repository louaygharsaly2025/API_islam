import 'dart:convert';
import 'package:http/http.dart' as http;
import '../config.dart';
import '../exceptions.dart';

/// Service for the integrated IslamHouse API Hub endpoints:
/// - **IslamHouse API v3** (https://islamhouse.com) — 130+ languages library
/// - **QuranEnc API v1** (https://quranenc.com) — 70+ languages Quran translations
/// - **HadeethEnc API v1** (https://hadeethenc.com) — 60+ languages verified Hadiths
///
/// Attribution:
/// https://github.com/IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub
class IslamicHubService {
  final ApiIslamConfig config;
  final http.Client client;

  IslamicHubService({required this.config, required this.client});

  Uri _buildUri(String path, [Map<String, dynamic>? queryParams]) {
    final cleanBase = config.baseUrl.endsWith('/')
        ? config.baseUrl.substring(0, config.baseUrl.length - 1)
        : config.baseUrl;
    final url = '$cleanBase$path';
    final filteredParams = queryParams?.map((k, v) => MapEntry(k, v.toString()));
    return Uri.parse(url).replace(
      queryParameters:
          (filteredParams == null || filteredParams.isEmpty) ? null : filteredParams,
    );
  }

  Future<Map<String, dynamic>> _get(
    String path, [
    Map<String, dynamic>? params,
  ]) async {
    try {
      final uri = _buildUri(path, params);
      final res = await client
          .get(uri, headers: config.headers)
          .timeout(config.timeout);
      if (res.statusCode >= 200 && res.statusCode < 300) {
        return jsonDecode(utf8.decode(res.bodyBytes)) as Map<String, dynamic>;
      } else if (res.statusCode == 404) {
        throw NotFoundException('IslamHouse Hub resource not found at $path');
      } else {
        throw ApiException(
          'IslamHouse Hub request failed [${res.statusCode}]: ${res.body}',
          statusCode: res.statusCode,
        );
      }
    } catch (e) {
      if (e is ApiException) rethrow;
      throw NetworkException('Network error during IslamHouse Hub request: $e');
    }
  }

  /// Get hub metadata, integrated platforms, and academic attribution terms.
  Future<Map<String, dynamic>> getInfo() async {
    return _get('/api/v1/hub/info');
  }

  // ---------------------------------------------------------------------------
  // QuranEnc API v1
  // ---------------------------------------------------------------------------

  /// List available QuranEnc translations (optionally filtered by ISO [language]).
  Future<Map<String, dynamic>> getQuranEncTranslations({
    String? language,
    String localization = 'en',
  }) async {
    final params = <String, dynamic>{'localization': localization};
    if (language != null && language.isNotEmpty) {
      params['language'] = language;
    }
    return _get('/api/v1/hub/quranenc/translations', params);
  }

  /// Get a full Surah translation from QuranEnc.
  Future<Map<String, dynamic>> getQuranEncSurah(
    String translationKey,
    int surahNumber,
  ) async {
    return _get('/api/v1/hub/quranenc/surah/$translationKey/$surahNumber');
  }

  /// Get a single Ayah translation and footnotes from QuranEnc.
  Future<Map<String, dynamic>> getQuranEncAyah(
    String translationKey,
    int surahNumber,
    int ayahNumber,
  ) async {
    return _get(
      '/api/v1/hub/quranenc/ayah/$translationKey/$surahNumber/$ayahNumber',
    );
  }

  // ---------------------------------------------------------------------------
  // HadeethEnc API v1
  // ---------------------------------------------------------------------------

  /// List all supported HadeethEnc languages.
  Future<Map<String, dynamic>> getHadeethEncLanguages() async {
    return _get('/api/v1/hub/hadeethenc/languages');
  }

  /// List all HadeethEnc categories for a [language].
  Future<Map<String, dynamic>> getHadeethEncCategories({
    String language = 'ar',
  }) async {
    return _get('/api/v1/hub/hadeethenc/categories', {'language': language});
  }

  /// List root HadeethEnc categories for a [language].
  Future<Map<String, dynamic>> getHadeethEncRootCategories({
    String language = 'ar',
  }) async {
    return _get(
      '/api/v1/hub/hadeethenc/categories/roots',
      {'language': language},
    );
  }

  /// List Hadiths inside a HadeethEnc category with pagination.
  Future<Map<String, dynamic>> getHadeethEncHadeeths({
    required String categoryId,
    String language = 'ar',
    int page = 1,
    int perPage = 20,
  }) async {
    return _get('/api/v1/hub/hadeethenc/hadeeths', {
      'category_id': categoryId,
      'language': language,
      'page': page,
      'per_page': perPage,
    });
  }

  /// Get a single verified Hadith with explanation and grading from HadeethEnc.
  Future<Map<String, dynamic>> getHadeethEncHadeeth(
    String hadeethId, {
    String language = 'ar',
  }) async {
    return _get(
      '/api/v1/hub/hadeethenc/hadeeth/$hadeethId',
      {'language': language},
    );
  }

  // ---------------------------------------------------------------------------
  // IslamHouse API v3
  // ---------------------------------------------------------------------------

  /// List multilingual Islamic library items from IslamHouse API v3.
  Future<Map<String, dynamic>> getIslamHouseItems({
    String itemType = 'showall',
    String slang = 'ar',
    String lang = 'ar',
    int page = 1,
    int limit = 20,
  }) async {
    return _get('/api/v1/hub/islamhouse/items', {
      'item_type': itemType,
      'slang': slang,
      'lang': lang,
      'page': page,
      'limit': limit,
    });
  }

  /// Get full details and attachments for a single IslamHouse item.
  Future<Map<String, dynamic>> getIslamHouseItem(
    int itemId, {
    String lang = 'ar',
  }) async {
    return _get('/api/v1/hub/islamhouse/item/$itemId', {'lang': lang});
  }

  /// Get IslamHouse category tree for a [lang].
  Future<Map<String, dynamic>> getIslamHouseCategories({
    String lang = 'ar',
  }) async {
    return _get('/api/v1/hub/islamhouse/categories', {'lang': lang});
  }
}
