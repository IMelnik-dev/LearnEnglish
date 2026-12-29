from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    db_password: SecretStr
    db_host: str = "127.0.0.1"
    db_port: int = 55432
    tutor_url: str = ""
    translate_url: str = ""
    translate_api_key: SecretStr = SecretStr("")

    @property
    def database_url(self) -> URL:
        return URL.create(
            "postgresql+asyncpg", username="english", password=self.db_password.get_secret_value(),
            host=self.db_host, port=self.db_port, database="english",
        )
