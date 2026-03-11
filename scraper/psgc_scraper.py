"""
PSGC API Scraper
================
Fetches all data from the PSA PSGC API and stores it mirroring the
endpoint URL structure, so a local server can re-serve it identically.

Output layout:
  data/
    {version}/
      regions.json
      provinces.json
      municipalities.json
      barangays.json
      income_classification.json
      urban_rural.json
      city_class.json

Usage:
  pip install requests python-dotenv
  Set TOKEN in a .env file or as an environment variable.
  python psgc_scraper.py [--version Q4_2025] [--resume]
"""

import os
import json
import time
import logging
import argparse
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_URL = "https://classification.psa.gov.ph/psgc"
TOKEN = os.environ.get("PSGC_TOKEN", "")

# All known versions, newest first.
ALL_VERSIONS = [
    "Q4_2025", "Q3_2025", "July_2025",
    "Q2_2025", "Q1_2025",
    "Q4_2024", "Q3_2024", "Q2_2024", "April_2024",
    "Q4_2023", "Q1_2023", "Q2_2021",
]

# Levels to fetch for every version.
LEVELS = [
    "regions",
    "provinces",
    "municipalities",
    "barangays",
    "income_classification",
    "urban_rural",
    "city_class",
]

# Pagination: request this many records per page.
PAGE_SIZE = 200

# Seconds to wait between requests (be polite to the server).
REQUEST_DELAY = 0.5

# Retry settings.
MAX_RETRIES = 5
RETRY_BACKOFF = 2  # seconds; doubles on each retry

DATA_DIR = Path(__file__).parent.parent / "data"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(Path(__file__).parent / "scraper.log", encoding="utf-8"),
    ],
)
log = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------

def _get(url: str, params: dict) -> dict:
    """GET with retries and exponential back-off."""
    delay = RETRY_BACKOFF
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(url, params=params, timeout=30)
            if resp.status_code == 200:
                return resp.json()
            if resp.status_code == 429:
                # Rate limited — wait and retry.
                wait = int(resp.headers.get("Retry-After", delay))
                log.warning("Rate-limited. Waiting %ds …", wait)
                time.sleep(wait)
                continue
            if resp.status_code in (500, 502, 503, 504):
                log.warning("Server error %d (attempt %d/%d). Retrying in %ds …",
                            resp.status_code, attempt, MAX_RETRIES, delay)
                time.sleep(delay)
                delay *= 2
                continue
            # Non-retryable client error.
            resp.raise_for_status()
        except requests.exceptions.ConnectionError as exc:
            log.warning("Connection error (attempt %d/%d): %s", attempt, MAX_RETRIES, exc)
            time.sleep(delay)
            delay *= 2
    raise RuntimeError(f"Failed to fetch {url} after {MAX_RETRIES} attempts.")


# ---------------------------------------------------------------------------
# Core fetching logic
# ---------------------------------------------------------------------------

def fetch_all_pages(version: str, level: str) -> dict:
    """
    Fetch every page for a given (version, level) and merge them into a
    single response that mirrors the API shape:

      {
        "count": <total>,
        "next": null,
        "previous": null,
        "results": {
          "psgc_data": [ ... all records ... ]
        }
      }

    For "regions" the API does not paginate and returns the records directly
    under "psgc_data" at the root level — we normalise that here too.
    """
    url = f"{BASE_URL}/{version}/{level}"
    params = {"token": TOKEN, "page": 1, "page_size": PAGE_SIZE}

    log.info("  Fetching %s / %s …", version, level)
    first = _get(url, params)
    time.sleep(REQUEST_DELAY)

    # --- Normalise the two different response shapes ---
    # Shape A (regions): { "psgc_data": [...] }
    if "psgc_data" in first:
        records = first["psgc_data"]
        return {
            "count": len(records),
            "next": None,
            "previous": None,
            "results": {"psgc_data": records},
        }

    # Shape B (paginated): { "count": N, "next": ..., "results": { "psgc_data": [...] } }
    total = first.get("count", 0)
    records = first.get("results", {}).get("psgc_data", [])
    log.info("    Total records: %d", total)

    # Fetch remaining pages.
    page = 2
    while first.get("next"):
        params["page"] = page
        data = _get(url, params)
        time.sleep(REQUEST_DELAY)
        chunk = data.get("results", {}).get("psgc_data", [])
        if not chunk:
            break
        records.extend(chunk)
        first = data  # carry forward so we can check "next" again
        log.info("    … page %d fetched (%d records so far)", page, len(records))
        page += 1

    return {
        "count": total,
        "next": None,
        "previous": None,
        "results": {"psgc_data": records},
    }


# ---------------------------------------------------------------------------
# Storage
# ---------------------------------------------------------------------------

def save(version: str, level: str, payload: dict) -> Path:
    """Write payload as pretty-printed JSON, mirroring the endpoint path."""
    out_dir = DATA_DIR / version
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{level}.json"
    out_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("    Saved → %s  (%d records)", out_file.relative_to(DATA_DIR.parent), payload["count"])
    return out_file


def already_done(version: str, level: str) -> bool:
    """Return True if the output file already exists (for --resume support)."""
    return (DATA_DIR / version / f"{level}.json").exists()


# ---------------------------------------------------------------------------
# Manifest
# ---------------------------------------------------------------------------

def write_manifest(versions_done: list[str]) -> None:
    """Write a manifest.json for quick inspection."""
    manifest = {}
    for version in versions_done:
        manifest[version] = {}
        for level in LEVELS:
            p = DATA_DIR / version / f"{level}.json"
            if p.exists():
                data = json.loads(p.read_text(encoding="utf-8"))
                manifest[version][level] = data.get("count", 0)
    out = DATA_DIR / "manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("Manifest written → %s", out)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Scrape and store all PSGC API data.")
    parser.add_argument(
        "--version", nargs="+", default=ALL_VERSIONS,
        help="One or more versions to fetch (default: all).",
    )
    parser.add_argument(
        "--level", nargs="+", default=LEVELS,
        help="One or more levels to fetch (default: all).",
    )
    parser.add_argument(
        "--resume", action="store_true",
        help="Skip (version, level) pairs that have already been saved.",
    )
    args = parser.parse_args()

    if not TOKEN:
        parser.error(
            "PSGC_TOKEN is not set. "
            "Add it to a .env file or export it as an environment variable."
        )

    for version in args.version:
        log.info("=== Version: %s ===", version)
        for level in args.level:
            if args.resume and already_done(version, level):
                log.info("  Skipping %s / %s (already saved).", version, level)
                continue
            try:
                payload = fetch_all_pages(version, level)
                save(version, level, payload)
            except Exception as exc:
                log.error("  ERROR fetching %s / %s: %s", version, level, exc)

    write_manifest(args.version)
    log.info("Done.")


if __name__ == "__main__":
    main()
