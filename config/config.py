import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Конфигурация проекта из переменных окружения"""
    # URLs
    BASE_URL = os.getenv("BASE_URL") #https://www.saucedemo.com/
    ABOUT_URL = os.getenv("ABOUT_URL")

    # Timeouts
    DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "30000"))

    # Browser settings
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
