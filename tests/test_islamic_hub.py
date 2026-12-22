"""
Unit & Integration Tests for IslamHouse API Hub Router
(IslamHouse API v3 · QuranEnc API v1 · HadeethEnc API v1).
"""
from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_hub_info_and_attribution():
    response = client.get("/api/v1/hub/info")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    platforms = {p["id"] for p in body["hub"]["platforms"]}
    assert platforms == {"islamhouse", "quranenc", "hadeethenc"}
    assert "IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub" in body["attribution"]["hub"]
    assert "unchanged" in body["attribution"]["notice"]


def test_quranenc_surah_validation():
    assert client.get("/api/v1/hub/quranenc/surah/english_saheeh/0").status_code == 400
    assert client.get("/api/v1/hub/quranenc/surah/english_saheeh/115").status_code == 400


def test_quranenc_ayah_validation():
    assert client.get("/api/v1/hub/quranenc/ayah/english_saheeh/0/1").status_code == 400
    assert client.get("/api/v1/hub/quranenc/ayah/english_saheeh/2/0").status_code == 400


def test_islamhouse_item_type_validation():
    response = client.get("/api/v1/hub/islamhouse/items?item_type=invalid_type")
    assert response.status_code == 400


def test_quranenc_translations_mocked():
    fake_payload = {"translations": [{"key": "english_saheeh", "language_iso_code": "en"}]}
    with patch("app.routers.islamic_hub._fetch_json", new=AsyncMock(return_value=fake_payload)):
        response = client.get("/api/v1/hub/quranenc/translations?language=en")
    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "quranenc.com"
    assert body["attribution"] == "https://quranenc.com"
    assert body["data"] == fake_payload


def test_quranenc_ayah_mocked():
    fake_payload = {"sura": 2, "aya": 255, "translation": "Allah...", "footnotes": ""}
    with patch("app.routers.islamic_hub._fetch_json", new=AsyncMock(return_value=fake_payload)):
        response = client.get("/api/v1/hub/quranenc/ayah/english_saheeh/2/255")
    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "quranenc.com"
    assert body["surah_number"] == 2
    assert body["ayah_number"] == 255
    assert body["data"] == fake_payload


def test_hadeethenc_languages_and_hadeeth_mocked():
    fake_langs = [{"code": "ar", "native": "العربية"}]
    with patch("app.routers.islamic_hub._fetch_json", new=AsyncMock(return_value=fake_langs)):
        res = client.get("/api/v1/hub/hadeethenc/languages")
    assert res.status_code == 200
    assert res.json()["source"] == "hadeethenc.com"

    fake_hadith = {"id": "123", "title": "Hadith Title", "hadeeth": "..."}
    with patch("app.routers.islamic_hub._fetch_json", new=AsyncMock(return_value=fake_hadith)):
        res2 = client.get("/api/v1/hub/hadeethenc/hadeeth/123?language=en")
    assert res2.status_code == 200
    assert res2.json()["attribution"] == "https://hadeethenc.com"
    assert res2.json()["data"] == fake_hadith


def test_islamhouse_items_mocked():
    fake_items = {"data": [{"id": 1, "title": "Sample Book"}]}
    with patch("app.routers.islamic_hub._fetch_json", new=AsyncMock(return_value=fake_items)):
        res = client.get("/api/v1/hub/islamhouse/items?item_type=books&slang=ar&lang=ar&page=1&limit=5")
    assert res.status_code == 200
    body = res.json()
    assert body["source"] == "islamhouse.com"
    assert body["item_type"] == "books"
    assert body["attribution"] == "https://islamhouse.com"
    assert body["data"] == fake_items
