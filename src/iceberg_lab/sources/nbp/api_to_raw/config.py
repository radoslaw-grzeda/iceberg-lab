from pydantic_settings import BaseSettings, SettingsConfigDict
from datetime import date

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
    
    @property
    def resolved_date(self) -> date:
        if self.table_date == "today":
            return date.today()
        return date.fromisoformat(self.table_date)