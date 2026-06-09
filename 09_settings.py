'''pip install pydantic_settings
- Pydantic Settings is a library that provides a way to manage application settings and configuration using'''

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    API_KEY: str
    DB_USERNAME: str
    DB_PASSWORD: str
    DB_HOST: str

settings = Settings()

print("API_KEY:", settings.API_KEY)
print("DB_USERNAME:", settings.DB_USERNAME)
print("DB_PASSWORD:", settings.DB_PASSWORD)
print("DB_HOST:", settings.DB_HOST)
