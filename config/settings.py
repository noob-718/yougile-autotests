"""Настройки проекта: данные читаются из файла .env."""
import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL: str = "https://ru.yougile.com/api-v2"
UI_URL: str = "https://ru.yougile.com"

LOGIN: str = os.getenv("YOUGILE_LOGIN", "")
PASSWORD: str = os.getenv("YOUGILE_PASSWORD", "")
COMPANY_ID: str = os.getenv("YOUGILE_COMPANY_ID", "")

TIMEOUT: int = 30
