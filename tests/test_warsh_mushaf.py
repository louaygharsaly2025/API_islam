"""
Unit & Integration Tests for Al-Shazly Warsh Mushaf Dataset (v2.0.0) Router.
"""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_warsh_mushaf_info():
    response = client.get("/api/v1/warsh-mushaf/info")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    assert body["dataset"]["masks_version"] == "2.0.0"
    assert body["dataset"]["total_pages"] == 606
    assert body["dataset"]["total_surahs"] == 114
    assert body["dataset"]["total_ayahs"] == 6236
    assert body["attribution"]["readme_path"] == "data/warsh_mushaf/README.md"


def test_warsh_mushaf_pages_list():
    response = client.get("/api/v1/warsh-mushaf/pages?offset=0&limit=5")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    assert body["total_pages"] == 606
    assert body["count"] == 5
    assert body["data"][0]["page_number"] == 0
    assert body["data"][4]["page_number"] == 4


def test_warsh_mushaf_page_zero_and_last():
    for page_num in (0, 1, 605):
        response = client.get(f"/api/v1/warsh-mushaf/page/{page_num}")
        assert response.status_code == 200
        body = response.json()
        assert body["page_number"] == page_num
        assert "ayahs" in body["data"]
        assert len(body["data"]["ayahs"]) > 0


def test_warsh_mushaf_page_invalid():
    response = client.get("/api/v1/warsh-mushaf/page/606")
    assert response.status_code == 400


def test_warsh_mushaf_page_ayahs():
    response = client.get("/api/v1/warsh-mushaf/page/0/ayahs")
    assert response.status_code == 200
    body = response.json()
    assert body["page_number"] == 0
    assert body["ayahs_count"] == 7
    assert len(body["data"]) == 7
    assert "svg_path" in body["data"][0]


def test_warsh_mushaf_surahs_and_single_surah():
    res_list = client.get("/api/v1/warsh-mushaf/surahs")
    assert res_list.status_code == 200
    assert res_list.json()["count"] == 114

    res_surah = client.get("/api/v1/warsh-mushaf/surah/1?include_ayahs=false")
    assert res_surah.status_code == 200
    data = res_surah.json()["data"]
    assert data["number"] == 1
    assert data["canonical_ayah_count"] == 7
    assert "ayahs" not in data


def test_warsh_mushaf_ayah():
    response = client.get("/api/v1/warsh-mushaf/ayah/1/1")
    assert response.status_code == 200
    body = response.json()
    assert body["surah"]["number"] == 1
    assert body["data"]["ayah_number"] == 1
    assert body["data"]["page_number"] == 0
    assert "normalized_svg_path" in body["data"]


def test_warsh_mushaf_thumun():
    response = client.get("/api/v1/warsh-mushaf/thumun")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"
    assert body["pages_with_thumun"] > 0
