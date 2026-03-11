# PSGC Scraper & Local Mirror

Two scripts that together let you **download** all PSGC data once and **serve** it locally through an API that is 100 % compatible with the live PSA endpoint.

## File layout

```
scraper/
  psgc_scraper.py      # downloads everything into data/
  psgc_server.py       # serves data/ through a compatible REST API
  requirements.txt
  .env.example         # copy to .env and add your token

data/                  # created by the scraper
  manifest.json
  Q4_2025/
    regions.json
    provinces.json
    municipalities.json
    barangays.json
    income_classification.json
    urban_rural.json
    city_class.json
  Q3_2025/
    ...
```

---

## Quick start

```bash
cd scraper
pip install -r requirements.txt
cp .env.example .env          # then edit .env and add your token

# Download everything (all 12 versions × 7 levels)
python psgc_scraper.py

# Download only one version
python psgc_scraper.py --version Q4_2025

# Resume an interrupted download (skips already-saved files)
python psgc_scraper.py --resume

# Serve locally
python psgc_server.py
```

---

## How the scraper works

| Concern | Approach |
|---|---|
| **Pagination** | Iterates pages with `page_size=200` until `next` is `null` |
| **Response shapes** | Normalises both the regions shape (`{psgc_data:[…]}`) and the paginated shape (`{count, results:{psgc_data:[…]}}`) |
| **Retries** | Up to 5 retries with exponential back-off; handles 429/5xx |
| **Rate limiting** | 0.5 s delay between every request |
| **Resuming** | `--resume` skips files that already exist on disk |
| **Token security** | Read from `PSGC_TOKEN` env var / `.env` file — never hard-coded |

---

## How the local server works

The server reads from `data/` and re-exposes the **exact same JSON shapes** as the live API.

### Endpoints

| Endpoint | Description |
|---|---|
| `GET /` | List available (downloaded) versions |
| `GET /{version}/{level}` | Same as the live API |
| `GET /{version}/all` | All levels merged |

### Supported query parameters

`reg`, `prv`, `mun`, `bgy`, `page`, `page_size`, `token` (accepted, not validated locally)

### Example calls

```
http://localhost:8000/Q4_2025/regions
http://localhost:8000/Q4_2025/provinces?reg=6
http://localhost:8000/Q4_2025/municipalities?prv=30
http://localhost:8000/Q4_2025/barangays?prv=30&mun=37
http://localhost:8000/Q4_2025/barangays?prv=310&mun=0
```

Swap `http://localhost:8000` for `https://classification.psa.gov.ph/psgc` and the responses are identical.

---

## Stored JSON shape

Every file on disk uses the paginated wrapper shape regardless of level, so loading is uniform:

```json
{
  "count": 1634,
  "next": null,
  "previous": null,
  "results": {
    "psgc_data": [ ...all records... ]
  }
}
```

---

## Security notes

- Your token is **never** stored in the data files or logged.
- The `.env` file is listed in `.gitignore` — add it if it isn't already.
- The local server accepts any (or no) `token` query parameter; it is ignored.
