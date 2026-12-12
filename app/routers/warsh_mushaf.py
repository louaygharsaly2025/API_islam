"""
Al-Shazly Warsh Mushaf Dataset (v2.0.0) Router for API_ISLAM.
Dedicated module for Algeria Edition Warsh Mushaf page layouts, ayah masks,
SVG/pixel polygons, thumun markers, headers, basmalas, and surah-ayah mappings.
"""
import json
import os
from functools import lru_cache
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, HTTPException, Query

router = APIRouter(
    prefix="/api/v1/warsh-mushaf",
    tags=["Al-Shazly Warsh Mushaf (Dataset v2.0.0)"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WARSH_DATA_DIR = os.path.join(BASE_DIR, "data", "warsh_mushaf")
PAGES_DIR = os.path.join(WARSH_DATA_DIR, "pages")
MASKS_FILE = os.path.join(WARSH_DATA_DIR, "mushaf_ayah_masks.json")
MAPPING_FILE = os.path.join(WARSH_DATA_DIR, "surah_ayah_mapping.json")

MIN_PAGE = 0
MAX_PAGE = 605


def _load_json(filepath: str) -> Any:
    if not os.path.exists(filepath):
        raise HTTPException(
            status_code=503,
            detail=f"Warsh Mushaf dataset file not found: {os.path.basename(filepath)}",
        )
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


@lru_cache(maxsize=1)
def _get_surah_mapping() -> Dict[str, Any]:
    return _load_json(MAPPING_FILE)


@lru_cache(maxsize=1)
def _get_masks_metadata() -> Dict[str, Any]:
    """Load top-level metadata & stats from mushaf_ayah_masks.json once."""
    data = _load_json(MASKS_FILE)
    return {
        "version": data.get("version"),
        "mushaf": data.get("mushaf"),
        "total_pages": data.get("total_pages"),
        "stats": data.get("stats", {}),
    }


def _validate_page(page_number: int) -> None:
    if page_number < MIN_PAGE or page_number > MAX_PAGE:
        raise HTTPException(
            status_code=400,
            detail=f"Page number must be between {MIN_PAGE} and {MAX_PAGE}",
        )


@router.get("/info", summary="Get Al-Shazly Warsh Mushaf Dataset metadata & attribution")
def get_warsh_mushaf_info():
    masks_meta = _get_masks_metadata()
    mapping = _get_surah_mapping()
    return {
        "status": "success",
        "dataset": {
            "name": "Al-Shazly Warsh Mushaf Dataset — v2.0.0 Release",
            "edition": masks_meta.get("mushaf"),
            "masks_version": masks_meta.get("version"),
            "mapping_version": mapping.get("version"),
            "total_pages": masks_meta.get("total_pages", 606),
            "page_range": {"min": MIN_PAGE, "max": MAX_PAGE},
            "total_surahs": mapping.get("total_surahs", 114),
            "total_ayahs": mapping.get("total_ayahs", 6236),
            "stats": masks_meta.get("stats", {}),
        },
        "attribution": {
            "source": "Al-Shazly Warsh Mushaf Dataset — v2.0.0 Release",
            "edition": "Al-Shazly Warsh (Algeria Edition)",
            "readme_path": "data/warsh_mushaf/README.md",
            "notice": "Preserved with full academic and scientific attribution in data/warsh_mushaf/README.md and docs/SOURCES_AND_ATTRIBUTIONS.md.",
        },
    }


@router.get("/pages", summary="List Warsh Mushaf pages summary with pagination")
def list_warsh_pages(
    offset: int = Query(0, ge=0, le=MAX_PAGE, description="Start page index (0-605)"),
    limit: int = Query(20, ge=1, le=100, description="Number of pages to return"),
):
    end = min(offset + limit, MAX_PAGE + 1)
    summaries: List[Dict[str, Any]] = []
    for p in range(offset, end):
        page_path = os.path.join(PAGES_DIR, f"{p:03d}.json")
        if not os.path.exists(page_path):
            continue
        with open(page_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        summaries.append(
            {
                "page_number": d.get("page_number", p),
                "dimensions": d.get("dimensions"),
                "lines_count": d.get("lines_count"),
                "ayahs_count": d.get("ayahs_count"),
                "headers_count": d.get("headers_count"),
                "basmalas_count": d.get("basmalas_count"),
                "thumun_count": d.get("thumun_count"),
                "markers_count": d.get("markers_count"),
            }
        )
    return {
        "status": "success",
        "total_pages": MAX_PAGE + 1,
        "offset": offset,
        "limit": limit,
        "count": len(summaries),
        "data": summaries,
    }


@router.get("/page/{page_number}", summary="Get full mask, layout, headers, basmalas, and ayahs for a Warsh Mushaf page (0-605)")
def get_warsh_page(page_number: int):
    _validate_page(page_number)
    page_path = os.path.join(PAGES_DIR, f"{page_number:03d}.json")
    page_data = _load_json(page_path)
    return {
        "status": "success",
        "page_number": page_number,
        "prev_page": page_number - 1 if page_number > MIN_PAGE else None,
        "next_page": page_number + 1 if page_number < MAX_PAGE else None,
        "data": page_data,
    }


@router.get("/page/{page_number}/ayahs", summary="Get only ayah masks and coordinates for a Warsh Mushaf page (0-605)")
def get_warsh_page_ayahs(page_number: int):
    _validate_page(page_number)
    page_path = os.path.join(PAGES_DIR, f"{page_number:03d}.json")
    page_data = _load_json(page_path)
    return {
        "status": "success",
        "page_number": page_number,
        "dimensions": page_data.get("dimensions"),
        "ayahs_count": page_data.get("ayahs_count", len(page_data.get("ayahs", []))),
        "thumun_count": page_data.get("thumun_count", 0),
        "thumun_markers": page_data.get("thumun_markers", []),
        "data": page_data.get("ayahs", []),
    }


@router.get("/surahs", summary="List all 114 Surahs in Al-Shazly Warsh Mushaf with page ranges")
def list_warsh_surahs():
    mapping = _get_surah_mapping()
    surahs = [
        {
            "number": s.get("number"),
            "name_ar": s.get("name_ar"),
            "name_en": s.get("name_en"),
            "canonical_ayah_count": s.get("canonical_ayah_count"),
            "detected_ayah_count": s.get("detected_ayah_count"),
            "pages": s.get("pages", []),
        }
        for s in mapping.get("surahs", [])
    ]
    return {
        "status": "success",
        "mushaf": mapping.get("mushaf"),
        "count": len(surahs),
        "data": surahs,
    }


@router.get("/surah/{surah_number}", summary="Get Warsh Mushaf page & ayah mask mapping for a specific Surah (1-114)")
def get_warsh_surah(
    surah_number: int,
    include_ayahs: bool = Query(True, description="Include detailed ayah masks and SVG paths"),
):
    if surah_number < 1 or surah_number > 114:
        raise HTTPException(status_code=400, detail="Surah number must be between 1 and 114")

    mapping = _get_surah_mapping()
    surah = next((s for s in mapping.get("surahs", []) if s.get("number") == surah_number), None)
    if not surah:
        raise HTTPException(status_code=404, detail=f"Surah {surah_number} not found")

    result = dict(surah)
    if not include_ayahs:
        result.pop("ayahs", None)

    return {
        "status": "success",
        "mushaf": mapping.get("mushaf"),
        "data": result,
    }


@router.get("/ayah/{surah_number}/{ayah_number}", summary="Get exact Warsh Mushaf page, polygon, SVG path, and marker for a specific Ayah")
def get_warsh_ayah(surah_number: int, ayah_number: int):
    if surah_number < 1 or surah_number > 114:
        raise HTTPException(status_code=400, detail="Surah number must be between 1 and 114")

    mapping = _get_surah_mapping()
    surah = next((s for s in mapping.get("surahs", []) if s.get("number") == surah_number), None)
    if not surah:
        raise HTTPException(status_code=404, detail=f"Surah {surah_number} not found")

    ayah = next((a for a in surah.get("ayahs", []) if a.get("ayah_number") == ayah_number), None)
    if not ayah:
        raise HTTPException(
            status_code=404,
            detail=f"Ayah {ayah_number} not found in Surah {surah_number}",
        )

    return {
        "status": "success",
        "mushaf": mapping.get("mushaf"),
        "surah": {
            "number": surah.get("number"),
            "name_ar": surah.get("name_ar"),
            "name_en": surah.get("name_en"),
        },
        "data": ayah,
    }


@router.get("/thumun", summary="List all Thumun (ثمان الحزب) markers detected across the Warsh Mushaf")
def list_warsh_thumun(
    page_number: Optional[int] = Query(None, ge=MIN_PAGE, le=MAX_PAGE, description="Optional filter by page (0-605)")
):
    if page_number is not None:
        page_data = _load_json(os.path.join(PAGES_DIR, f"{page_number:03d}.json"))
        markers = page_data.get("thumun_markers", [])
        return {
            "status": "success",
            "page_number": page_number,
            "count": len(markers),
            "data": markers,
        }

    results: List[Dict[str, Any]] = []
    for p in range(MIN_PAGE, MAX_PAGE + 1):
        page_path = os.path.join(PAGES_DIR, f"{p:03d}.json")
        if not os.path.exists(page_path):
            continue
        with open(page_path, "r", encoding="utf-8") as f:
            d = json.load(f)
        if d.get("thumun_count", 0) > 0:
            results.append(
                {
                    "page_number": d.get("page_number", p),
                    "thumun_count": d.get("thumun_count"),
                    "thumun_markers": d.get("thumun_markers", []),
                }
            )
    return {
        "status": "success",
        "pages_with_thumun": len(results),
        "data": results,
    }
