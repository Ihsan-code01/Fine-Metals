
# import libraries
import json
from datetime import date, timedelta
from pathlib import Path
import requests

# import config
from src.config import (
    API_KEY,
    BASE_DIR,
    BASE_URL,
    CURRENCY,
    UNIT,
)

# function
def _call_api(endpoint, **params):
    """Mengirim request ke Metals.Dev API."""
    if not API_KEY:
        raise RuntimeError("API_KEY belum diisi di file .env")
    url = f"{BASE_URL}/{endpoint}"

    request_params = {
        "api_key": API_KEY,
        **params,
    }

    try:
        response = requests.get(
            url,
            params=request_params,
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Request API gagal: {error}") from error
    except ValueError as error:
        raise RuntimeError("Respons API bukan JSON yang valid.") from error

    if data.get("status") != "success":
        raise RuntimeError(
            f"API error {data.get('error_code')}: "
            f"{data.get('error_message')}"
        )

    return data

def fetch_timeseries(start_date, end_date):
    """Mengambil data historis."""
    return _call_api(
        "timeseries",
        start_date=start_date,
        end_date=end_date,
        currency=CURRENCY,
        unit=UNIT,
    )

def fetch_latest():
    """Mengambil harga logam terbaru."""
    return _call_api(
        "latest",
        currency=CURRENCY,
        unit=UNIT,
    )


def save_json(data, filename):
    """Menyimpan respons API ke folder data/raw."""
    output_dir = BASE_DIR / "data" / "raw"
    output_dir.mkdir(parents=True, exist_ok=True)

    path = output_dir / filename
    path.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8",
    )

    print(f"Berhasil disimpan: {path}")


if __name__ == "__main__":
    # Mengambil data historis sejak 1 Januari 2026
    start = date(2026, 12, 1)
    end = date.today() - timedelta(days=1)

    print("Mengambil data historis...")
    historical_data = fetch_timeseries(
        start.isoformat(),
        end.isoformat(),
    )

    save_json(
        historical_data,
        "history_2026_01_01.json",
    )

    print("\nMengambil harga terbaru...")
    latest_data = fetch_latest()

    save_json(
        latest_data,
        "sample_latest.json",
    )

    print("\nProses extract selesai.")
