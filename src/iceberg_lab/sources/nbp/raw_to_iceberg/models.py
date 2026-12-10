from pydantic import BaseModel, Field
import datetime
from decimal import Decimal

class NBPExchangeRates(BaseModel):
    date: datetime.date
    table_no: str
    currency_code: str
    currency_name: str
    mid: Decimal = Field(max_digits=20, decimal_places=10)
    source_file: str
    ingested_at: datetime.datetime