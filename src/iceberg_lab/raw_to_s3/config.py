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
    
class S3Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="S3_",
        extra="ignore"
    )

    endpoint_url: str
    access_key_id: str
    secret_access_key: str
    region_name: str
    bucket_name: str
    prefix: str