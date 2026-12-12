import 'dart:convert';
import 'package:http/http.dart' as http;
import '../config.dart';
import '../exceptions.dart';

/// Service for Al-Shazly Warsh Mushaf Dataset (v2.0.0) endpoints:
/// 606 pages (0-605), ayah masks, SVG/pixel polygons, thumun markers, and surah-ayah mapping.
class WarshMushafService {
  final ApiIslamConfig config;
  final http.Client client;

  WarshMushafService({required this.config, required this.client});

  Uri _buildUri(String path, [Map<String, dynamic>? queryParams]) {
    final cleanBase = config.baseUrl.endsWith('/')
        ? config.baseUrl.substring(0, config.baseUrl.length - 1)
        : config.baseUrl;
    final url = '$cleanBase$path';
    final filteredParams = queryParams?.map((k, v) => MapEntry(k, v.toString()));
    return Uri.parse(url).replace(queryParameters: filteredParams);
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
        throw NotFoundException('Warsh Mushaf resource not found at $path');
      } else {
        throw ApiException(
          'Warsh Mushaf request failed [${res.statusCode}]: ${res.body}',
          statusCode: res.statusCode,
        );
      }
    } catch (e) {
      if (e is ApiException) rethrow;
      throw NetworkException('Network error during Warsh Mushaf request: $e');
    }
  }

  /// Get Al-Shazly Warsh Mushaf dataset metadata, stats, and attribution.
  Future<Map<String, dynamic>> getInfo() async {
    return _get('/api/v1/warsh-mushaf/info');
  }

  /// List Warsh Mushaf pages summary with pagination (`offset` 0-605, `limit` 1-100).
  Future<Map<String, dynamic>> getPages({int offset = 0, int limit = 20}) async {
    return _get('/api/v1/warsh-mushaf/pages', {
      'offset': offset,
      'limit': limit,
    });
  }

  /// Get full layout, headers, basmalas, thumun markers, and ayah masks for a page (0-605).
  Future<Map<String, dynamic>> getPage(int pageNumber) async {
    return _get('/api/v1/warsh-mushaf/page/$pageNumber');
  }

  /// Get only ayah masks and SVG/pixel coordinates for a page (0-605).
  Future<Map<String, dynamic>> getPageAyahs(int pageNumber) async {
    return _get('/api/v1/warsh-mushaf/page/$pageNumber/ayahs');
  }

  /// List all 114 Surahs with page ranges in Al-Shazly Warsh Mushaf.
  Future<Map<String, dynamic>> getSurahs() async {
    return _get('/api/v1/warsh-mushaf/surahs');
  }

  /// Get Warsh Mushaf mapping and ayah masks for a Surah (1-114).
  Future<Map<String, dynamic>> getSurah(
    int surahNumber, {
    bool includeAyahs = true,
  }) async {
    return _get('/api/v1/warsh-mushaf/surah/$surahNumber', {
      'include_ayahs': includeAyahs,
    });
  }

  /// Get exact Warsh Mushaf page, polygon, SVG path, and marker for a specific Ayah.
  Future<Map<String, dynamic>> getAyah(int surahNumber, int ayahNumber) async {
    return _get('/api/v1/warsh-mushaf/ayah/$surahNumber/$ayahNumber');
  }

  /// List detected Thumun markers across the Mushaf or for a specific [pageNumber].
  Future<Map<String, dynamic>> getThumun({int? pageNumber}) async {
    return _get(
      '/api/v1/warsh-mushaf/thumun',
      pageNumber != null ? {'page_number': pageNumber} : null,
    );
  }
}
