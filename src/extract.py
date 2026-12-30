# libraries
import json
from datetime import date, timedelta
import requests

from src.config import API_KEY, BASE_DIR, BASE_URL

# function
def _call_api(endpoint, **params):
    """cek API response"""
    if not API_KEY:
        raise RuntimeError("API_KEY belum ada di file .env")
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        params={"api_key": API_KEY, **params},
        timeout=30,
    )
    data = response.json()

    if data.get("status") != "success":
        raise RuntimeError(
            f"API error {data.get('error_code')}: {data.get('error_message')}"
        )
    return data

def fetch_timeseries(start_date, end_date):
    """ambil data timeseries"""
    return _call_api("timeseries", start_date=start_date, end_date=end_date)

def fetch_latest():
    """ambil data lastest"""
    return _call_api("latest", currency="USD", unit="toz")

def save_json(data, filename):
    """simpan data"""
    path = BASE_DIR / "data" / filename
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"Tersimpan: {path}")


if __name__ == "__main__":
    start = date(2026,1,1)
    end = date.today() - timedelta(days=1)
    save_json(fetch_timeseries(start.isoformat(), end.isoformat()), "timeseries.json")
    save_json(fetch_latest(), "latest.json")