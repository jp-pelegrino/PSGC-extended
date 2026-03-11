"""
PSGC Local API Server
=====================
Serves the scraped JSON files through endpoints that are 100% compatible
with the live PSA PSGC API, so existing code needs no changes.

Endpoints mirrored:
  GET /{version}/{level}
  GET /{version}/{level}?reg=&prv=&mun=&bgy=&page=&page_size=

Usage:
  pip install fastapi uvicorn
  python psgc_server.py
  open http://localhost:8000/Q4_2025/regions
"""

from __future__ import annotations

import json
from pathlib import Path
from functools import lru_cache
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

DATA_DIR = Path(__file__).parent.parent / "data"

LEVELS = {
    "regions", "provinces", "municipalities", "barangays",
    "income_classification", "urban_rural", "city_class", "all",
}

app = FastAPI(
    title="PSGC Local Mirror",
    description="Offline mirror of https://classification.psa.gov.ph/psgc/",
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# Data loading (cached per version+level so we only read each file once)
# ---------------------------------------------------------------------------

@lru_cache(maxsize=256)
def _load(version: str, level: str) -> list[dict]:
    """Load records for (version, level) from disk. Result is cached."""
    if level == "all":
        # Merge all levels into one flat list.
        records: list[dict] = []
        for lvl in ("regions", "provinces", "municipalities", "barangays"):
            records.extend(_load(version, lvl))
        return records

    p = DATA_DIR / version / f"{level}.json"
    if not p.exists():
        raise FileNotFoundError(f"No data for {version}/{level}")
    data = json.loads(p.read_text(encoding="utf-8"))
    # Normalise both storage shapes.
    if "results" in data:
        return data["results"].get("psgc_data", [])
    return data.get("psgc_data", [])


# ---------------------------------------------------------------------------
# Filtering & pagination helpers (pure functions — easy to unit-test)
# ---------------------------------------------------------------------------

def _filter(
    records: list[dict],
    reg: Optional[int],
    prv: Optional[int],
    mun: Optional[int],
    bgy: Optional[int],
) -> list[dict]:
    if reg is not None:
        records = [r for r in records if r.get("reg") == reg]
    if prv is not None:
        records = [r for r in records if r.get("prv") == prv]
    if mun is not None:
        records = [r for r in records if r.get("mun") == mun]
    if bgy is not None:
        records = [r for r in records if r.get("bgy") == bgy]
    return records


def _paginate(records: list[dict], page: int, page_size: int) -> tuple[list[dict], int, int]:
    """Return (page_records, total_count, total_pages)."""
    total = len(records)
    start = (page - 1) * page_size
    end = start + page_size
    return records[start:end], total, -(-total // page_size)  # ceiling division


def _build_response(
    records: list[dict],
    total: int,
    page: int,
    total_pages: int,
    version: str,
    level: str,
    base_url: str,
) -> dict:
    """Build a response that exactly mirrors the live API's JSON shape."""
    def _page_url(p: int) -> Optional[str]:
        return f"{base_url}/{version}/{level}?page={p}" if 1 <= p <= total_pages else None

    return {
        "count": total,
        "next": _page_url(page + 1),
        "previous": _page_url(page - 1),
        "results": {"psgc_data": records},
    }


# ---------------------------------------------------------------------------
# Route
# ---------------------------------------------------------------------------

@app.get("/{version}/{level}")
def get_level(
    version: str,
    level: str,
    reg: Optional[int] = Query(None, description="Filter by region code"),
    prv: Optional[int] = Query(None, description="Filter by province code"),
    mun: Optional[int] = Query(None, description="Filter by municipality code"),
    bgy: Optional[int] = Query(None, description="Filter by barangay code"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(50, ge=1, le=1000, description="Records per page"),
    token: Optional[str] = Query(None, description="API token (accepted but not validated)"),
):
    if level not in LEVELS:
        raise HTTPException(status_code=404, detail=f"Unknown level '{level}'.")

    try:
        records = _load(version, level)
    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail=f"Data for version '{version}' / level '{level}' not found. "
                   "Run psgc_scraper.py first.",
        )

    records = _filter(records, reg, prv, mun, bgy)
    page_records, total, total_pages = _paginate(records, page, page_size)

    # For "regions" the live API returns a flat list, not a paginated wrapper.
    if level == "regions" and reg is None and prv is None:
        return JSONResponse({"psgc_data": page_records})

    return _build_response(
        page_records, total, page, total_pages,
        version=version, level=level,
        base_url="http://localhost:8000",
    )


# ---------------------------------------------------------------------------
# Convenience: list available versions
# ---------------------------------------------------------------------------

@app.get("/")
def list_versions():
    versions = sorted(
        [p.name for p in DATA_DIR.iterdir() if p.is_dir() and p.name != "__pycache__"]
    )
    return {"available_versions": versions}


# ---------------------------------------------------------------------------
# Run with:  python psgc_server.py
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("psgc_server:app", host="0.0.0.0", port=8000, reload=True)
