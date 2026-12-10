from pydantic_settings import BaseSettings, SettingsConfigDict

class NbpConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="NBP_",
        extra="ignore"
    )

    api_url: str
    table_type: str
    table_date: str
    table_format: str
    