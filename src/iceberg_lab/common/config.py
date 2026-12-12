from pydantic_settings import BaseSettings, SettingsConfigDict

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
    iceberg_table_name: str
    iceberg_rest_endpoint_url: str