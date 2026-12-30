import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.metals.dev/v1"
DB_PATH = BASE_DIR / "data" / "metals.db"