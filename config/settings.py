import os
from pathlib import Path
from dotenv import load_dotenv


# Projenin ana klasörünü bul
BASE_DIR = Path(__file__).resolve().parent.parent

# .env dosyasını yükle
load_dotenv(BASE_DIR / ".env")


# Uygulama adresleri
BASE_URL = os.getenv("BASE_URL", "")
API_BASE_URL = os.getenv("API_BASE_URL", "")


# Playwright ayarları
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

DEFAULT_TIMEOUT = int(
    os.getenv("DEFAULT_TIMEOUT", "5000")
)


# Test kullanıcısı
TEST_USER_USERNAME = os.getenv("TEST_USER_USERNAME", "")
TEST_USER_PASSWORD = os.getenv("TEST_USER_PASSWORD", "")