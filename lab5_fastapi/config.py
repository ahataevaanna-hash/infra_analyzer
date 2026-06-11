import os
from dotenv import load_dotenv

load_dotenv()  # ищет .env в той же папке

class AppConfig:
    """Статическая конфигурация (меняется только при перезапуске)"""
    def __init__(self):
        self.app_name = os.getenv("APP_NAME", "Laboratory FastAPI App")
        self.app_version = os.getenv("APP_VERSION", "1.0.0")
        self.app_description = os.getenv("APP_DESCRIPTION", "Учебное приложение для управления конфигурацией")
        self.app_authors = os.getenv("APP_AUTHORS", "Иванов И.И., Петров П.П.").split(", ")

    def get_config(self):
        return {
            "app_name": self.app_name,
            "app_version": self.app_version,
            "app_description": self.app_description,
            "app_authors": self.app_authors,
        }