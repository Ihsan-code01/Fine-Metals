
import os
from pathlib import Path
from dotenv import load_dotenv

# Direktori utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent

# Membaca API Key dari .env
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")

# Konfigurasi API
BASE_URL = "https://api.metals.dev/v1"
CURRENCY = "USD"
UNIT = "toz"

# Lokasi database
DB_PATH = BASE_DIR / "data" / "metals.db"