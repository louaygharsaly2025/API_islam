"""
IslamHouse API Hub Router for API_ISLAM.

Integrates the three official, supervised platforms documented in:
https://github.com/IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub

1. IslamHouse API v3  (https://api3.islamhouse.com/v3)
2. QuranEnc API v1    (https://quranenc.com/api/v1)
3. HadeethEnc API v1  (https://hadeethenc.com/api/v1)

Scientific Integrity & Attribution Notice:
All content served through this router originates from the official platforms
above. Applications consuming these endpoints must display original texts
unchanged with proper source attribution and must not present AI-generated
summaries as the official source text.
"""
import os
from typing import Any, Dict, Optional

import httpx
from fastapi import APIRouter, HTTPException, Query

router = APIRouter(
    prefix="/api/v1/hub",
    tags=["IslamHouse API Hub (IslamHouse · QuranEnc · HadeethEnc)"],
)

ISLAMHOUSE_BASE_URL = "https://api3.islamhouse.com/v3"
ISLAMHOUSE_API_KEY = os.getenv("ISLAMHOUSE_API_KEY", "paV29H2gm56kvLP")
QURANENC_BASE_URL = "https://quranenc.com/api/v1"
HADEETHENC_BASE_URL = "https://hadeethenc.com/api/v1"

HUB_GITHUB_URL = (
    "https://github.com/IslamHouse-API/"
    "multilingual-quran-hadith-islamic-content-database-api-hub"
)

ALLOWED_ITEM_TYPES = {
    "showall",
    "books",
    "articles",
    "audios",
    "videos",
    "fatwa",
    "khotab",
    "poster",
    "cards",
}

HTTP_TIMEOUT = 15.0

HUB_ATTRIBUTION: Dict[str, Any] = {
    "hub": "IslamHouse-API/multilingual-quran-hadith-islamic-content-database-api-hub",
    "repository": HUB_GITHUB_URL,
    "platforms": {
        "islamhouse": "https://islamhouse.com",
        "quranenc": "https://quranenc.com",
        "hadeethenc": "https://hadeethenc.com",
    },
    "notice": (
        "Original texts must be displayed unchanged with proper source "
        "attribution. Do not present AI-generated summaries or explanations "
        "as the official source text."
    ),
}


async def _fetch_json(
    url: str,
    params: Optional[Dict[str, Any]] = None,
    source_name: str = "IslamHouse API Hub",
) -> Any:
    """Perform an async GET request to an upstream hub API and return JSON."""
    try:
        async with httpx.AsyncClient(timeout=HTTP_TIMEOUT) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=exc.response.status_code,
            detail=f"{source_name} returned HTTP {exc.response.status_code}",
        ) from exc
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to reach {source_name}: {exc}",
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Invalid JSON response from {source_name}",
        ) from exc


@router.get("/info", summary="Get IslamHouse API Hub metadata, platforms & attribution")
def get_hub_info():
    """Return metadata, supported platforms, and academic attribution terms."""
    return {
        "status": "success",
        "hub": {
            "name": "Multilingual Quran, Hadith & Islamic Content Database API Hub",
            "repository": HUB_GITHUB_URL,
            "platforms": [
                {
                    "id": "islamhouse",
                    "name": "IslamHouse API v3",
                    "base_url": ISLAMHOUSE_BASE_URL,
                    "website": "https://islamhouse.com",
                    "languages": "130+",
                    "coverage": "Books, articles, fatwas, audio/video lectures, authors & categories",
                },
                {
                    "id": "quranenc",
                    "name": "QuranEnc API v1",
                    "base_url": QURANENC_BASE_URL,
                    "website": "https://quranenc.com",
                    "languages": "70+",
                    "coverage": "Reviewed Quran translations, tafsir & footnotes",
                },
                {
                    "id": "hadeethenc",
                    "name": "HadeethEnc API v1",
                    "base_url": HADEETHENC_BASE_URL,
                    "website": "https://hadeethenc.com",
                    "languages": "60+",
                    "coverage": "Verified Prophetic hadiths, simplified explanations & categories",
                },
            ],
        },
        "attribution": HUB_ATTRIBUTION,
    }


# ---------------------------------------------------------------------------
# QuranEnc API v1 (https://quranenc.com/api/v1)
# ---------------------------------------------------------------------------


@router.get(
    "/quranenc/translations",
    summary="List available QuranEnc translations (optionally filtered by language)",
)
async def quranenc_list_translations(
    language: Optional[str] = Query(
        None, description="Optional ISO language code filter (e.g. 'en', 'fr', 'es')"
    ),
    localization: str = Query(
        "en", description="Localization language for titles and descriptions"
    ),
):
    if language:
        url = f"{QURANENC_BASE_URL}/translations/list/{language}"
    else:
        url = f"{QURANENC_BASE_URL}/translations/list"
    data = await _fetch_json(url, params={"localization": localization}, source_name="QuranEnc API")
    return {
        "status": "success",
        "source": "quranenc.com",
        "attribution": HUB_ATTRIBUTION["platforms"]["quranenc"],
        "data": data,
    }


@router.get(
    "/quranenc/surah/{translation_key}/{surah_number}",
    summary="Get a full Surah translation from QuranEnc",
)
async def quranenc_get_surah(translation_key: str, surah_number: int):
    if surah_number < 1 or surah_number > 114:
        raise HTTPException(status_code=400, detail="Surah number must be between 1 and 114")
    url = f"{QURANENC_BASE_URL}/translation/sura/{translation_key}/{surah_number}"
    data = await _fetch_json(url, source_name="QuranEnc API")
    return {
        "status": "success",
        "source": "quranenc.com",
        "translation_key": translation_key,
        "surah_number": surah_number,
        "attribution": HUB_ATTRIBUTION["platforms"]["quranenc"],
        "data": data,
    }


@router.get(
    "/quranenc/ayah/{translation_key}/{surah_number}/{ayah_number}",
    summary="Get a single Ayah translation & footnotes from QuranEnc",
)
async def quranenc_get_ayah(translation_key: str, surah_number: int, ayah_number: int):
    if surah_number < 1 or surah_number > 114:
        raise HTTPException(status_code=400, detail="Surah number must be between 1 and 114")
    if ayah_number < 1:
        raise HTTPException(status_code=400, detail="Ayah number must be >= 1")
    url = f"{QURANENC_BASE_URL}/translation/aya/{translation_key}/{surah_number}/{ayah_number}"
    data = await _fetch_json(url, source_name="QuranEnc API")
    return {
        "status": "success",
        "source": "quranenc.com",
        "translation_key": translation_key,
        "surah_number": surah_number,
        "ayah_number": ayah_number,
        "attribution": HUB_ATTRIBUTION["platforms"]["quranenc"],
        "data": data,
    }


# ---------------------------------------------------------------------------
# HadeethEnc API v1 (https://hadeethenc.com/api/v1)
# ---------------------------------------------------------------------------


@router.get(
    "/hadeethenc/languages",
    summary="List all supported HadeethEnc languages",
)
async def hadeethenc_list_languages():
    url = f"{HADEETHENC_BASE_URL}/languages"
    data = await _fetch_json(url, source_name="HadeethEnc API")
    return {
        "status": "success",
        "source": "hadeethenc.com",
        "attribution": HUB_ATTRIBUTION["platforms"]["hadeethenc"],
        "data": data,
    }


@router.get(
    "/hadeethenc/categories",
    summary="List all HadeethEnc categories for a language",
)
async def hadeethenc_list_categories(
    language: str = Query("ar", description="ISO language code (e.g. 'ar', 'en', 'fr')"),
):
    url = f"{HADEETHENC_BASE_URL}/categories/list/"
    data = await _fetch_json(url, params={"language": language}, source_name="HadeethEnc API")
    return {
        "status": "success",
        "source": "hadeethenc.com",
        "language": language,
        "attribution": HUB_ATTRIBUTION["platforms"]["hadeethenc"],
        "data": data,
    }


@router.get(
    "/hadeethenc/categories/roots",
    summary="List root (parent) HadeethEnc categories for a language",
)
async def hadeethenc_list_root_categories(
    language: str = Query("ar", description="ISO language code (e.g. 'ar', 'en', 'fr')"),
):
    url = f"{HADEETHENC_BASE_URL}/categories/roots/"
    data = await _fetch_json(url, params={"language": language}, source_name="HadeethEnc API")
    return {
        "status": "success",
        "source": "hadeethenc.com",
        "language": language,
        "attribution": HUB_ATTRIBUTION["platforms"]["hadeethenc"],
        "data": data,
    }


@router.get(
    "/hadeethenc/hadeeths",
    summary="List Hadiths inside a HadeethEnc category with pagination",
)
async def hadeethenc_list_hadeeths(
    category_id: str = Query(..., description="HadeethEnc category ID"),
    language: str = Query("ar", description="ISO language code (e.g. 'ar', 'en', 'fr')"),
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(20, ge=1, le=100, description="Items per page"),
):
    url = f"{HADEETHENC_BASE_URL}/hadeeths/list/"
    params = {
        "language": language,
        "category_id": category_id,
        "page": page,
        "per_page": per_page,
    }
    data = await _fetch_json(url, params=params, source_name="HadeethEnc API")
    return {
        "status": "success",
        "source": "hadeethenc.com",
        "language": language,
        "category_id": category_id,
        "attribution": HUB_ATTRIBUTION["platforms"]["hadeethenc"],
        "data": data,
    }


@router.get(
    "/hadeethenc/hadeeth/{hadeeth_id}",
    summary="Get a single verified Hadith with explanation and grading from HadeethEnc",
)
async def hadeethenc_get_hadeeth(
    hadeeth_id: str,
    language: str = Query("ar", description="ISO language code (e.g. 'ar', 'en', 'fr')"),
):
    url = f"{HADEETHENC_BASE_URL}/hadeeths/one/"
    data = await _fetch_json(
        url,
        params={"language": language, "id": hadeeth_id},
        source_name="HadeethEnc API",
    )
    return {
        "status": "success",
        "source": "hadeethenc.com",
        "language": language,
        "hadeeth_id": hadeeth_id,
        "attribution": HUB_ATTRIBUTION["platforms"]["hadeethenc"],
        "data": data,
    }


# ---------------------------------------------------------------------------
# IslamHouse API v3 (https://api3.islamhouse.com/v3)
# ---------------------------------------------------------------------------


@router.get(
    "/islamhouse/items",
    summary="List multilingual Islamic library items from IslamHouse API v3",
)
async def islamhouse_list_items(
    item_type: str = Query(
        "showall",
        description="Content type: showall, books, articles, audios, videos, fatwa, khotab, poster, cards",
    ),
    slang: str = Query("ar", description="Source/original language ISO code (or 'showall')"),
    lang: str = Query("ar", description="Interface/localization language ISO code"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(20, ge=1, le=50, description="Items per page (1-50)"),
):
    normalized_type = item_type.lower().strip()
    if normalized_type not in ALLOWED_ITEM_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid item_type '{item_type}'. Allowed values: {sorted(ALLOWED_ITEM_TYPES)}",
        )
    url = (
        f"{ISLAMHOUSE_BASE_URL}/{ISLAMHOUSE_API_KEY}/main/"
        f"{normalized_type}/{slang}/{lang}/{page}/{limit}/json"
    )
    data = await _fetch_json(url, source_name="IslamHouse API v3")
    return {
        "status": "success",
        "source": "islamhouse.com",
        "item_type": normalized_type,
        "slang": slang,
        "lang": lang,
        "attribution": HUB_ATTRIBUTION["platforms"]["islamhouse"],
        "data": data,
    }


@router.get(
    "/islamhouse/item/{item_id}",
    summary="Get full details and attachments for a single IslamHouse item",
)
async def islamhouse_get_item(
    item_id: int,
    lang: str = Query("ar", description="Interface/localization language ISO code"),
):
    url = f"{ISLAMHOUSE_BASE_URL}/{ISLAMHOUSE_API_KEY}/main/get-item/{item_id}/{lang}/json"
    data = await _fetch_json(url, source_name="IslamHouse API v3")
    return {
        "status": "success",
        "source": "islamhouse.com",
        "item_id": item_id,
        "lang": lang,
        "attribution": HUB_ATTRIBUTION["platforms"]["islamhouse"],
        "data": data,
    }


@router.get(
    "/islamhouse/categories",
    summary="Get IslamHouse category tree for a language",
)
async def islamhouse_list_categories(
    lang: str = Query("ar", description="Interface/localization language ISO code"),
):
    url = f"{ISLAMHOUSE_BASE_URL}/{ISLAMHOUSE_API_KEY}/categories/showall/category/{lang}/json"
    data = await _fetch_json(url, source_name="IslamHouse API v3")
    return {
        "status": "success",
        "source": "islamhouse.com",
        "lang": lang,
        "attribution": HUB_ATTRIBUTION["platforms"]["islamhouse"],
        "data": data,
    }
