from pydantic import BaseSettings

class Settings(BaseSettings):
    BOT_TOKEN: str
    WEBHOOK_URL: str = ""
    ADMIN_IDS: str = ""
    DB_URL: str = "sqlite+aiosqlite:///./bot.db"

    PAYME_MERCHANT_ID: str = ""
    PAYME_SECRET_KEY: str = ""
    CLICK_MERCHANT_ID: str = ""
    CLICK_SECRET_KEY: str = ""

    DEFAULT_LANG: str = "ru"

settings = Settings()
